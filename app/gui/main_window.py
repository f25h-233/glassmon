"""Main floating monitor window: frameless, semi-transparent, always on top."""
import logging

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QScrollArea, QFrame, QMenu, QApplication, QSizePolicy,
)
from PySide6.QtCore import Qt, QTimer, QPoint, QRect
from PySide6.QtGui import (
    QMouseEvent, QWheelEvent, QCloseEvent, QAction,
)

from app.monitors.base import DataStore, SystemSnapshot
from app.gui.styles import (
    QSS_STYLESHEET, BG_DARK, BG_MID, TEXT_PRIMARY, TEXT_SECONDARY, TEXT_DIM,
    COLOR_CPU, COLOR_GPU, COLOR_MEMORY, COLOR_NETWORK, COLOR_DISK,
    COLOR_NET_DOWN, COLOR_NET_UP,
)
from app.gui.widgets import (
    GaugeBar, VramBar, SectionWidget, NetworkProcessRow,
    temp_color, format_bytes_per_sec, _get_mono_font, _get_ui_font,
)
from app.utils.config import ConfigManager, WindowConfig
from app.utils.startup import set_auto_start, is_auto_start_enabled

logger = logging.getLogger(__name__)


class MonitorWindow(QWidget):
    """The main semi-transparent, always-on-top monitoring overlay."""

    def __init__(self, store: DataStore, window_config: WindowConfig) -> None:
        super().__init__()

        self._data_store = store
        self._window_config = window_config
        self._drag_pos: QPoint | None = None

        self._setup_window()
        self._setup_ui()
        self._setup_timer()
        self._setup_context_menu()
        self._load_window_state()

    # ── Window Setup ──────────────────────────────────────────

    def _setup_window(self) -> None:
        """Configure frameless translucent always-on-top window."""
        self.setObjectName("mainWindow")
        self.setWindowTitle("System Monitor")
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating, False)
        self.setMinimumSize(260, 300)
        self.resize(self._window_config.width, 520)

        # Apply stylesheet
        self.setStyleSheet(QSS_STYLESHEET)

        # Set initial opacity
        self.setWindowOpacity(self._window_config.opacity)

    def _setup_context_menu(self) -> None:
        """Build right-click context menu."""
        self.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.customContextMenuRequested.connect(self._show_context_menu)

    def _show_context_menu(self, pos) -> None:
        menu = QMenu(self)

        # Opacity submenu
        opacity_menu = menu.addMenu("Opacity")
        for pct in [50, 60, 70, 80, 90, 100]:
            action = QAction(f"{pct}%", self)
            action.triggered.connect(lambda checked, v=pct: self._set_opacity(v / 100.0))
            opacity_menu.addAction(action)

        menu.addSeparator()

        # Auto-start toggle
        auto_action = QAction("Start with Windows", self)
        auto_action.setCheckable(True)
        auto_action.setChecked(is_auto_start_enabled())
        auto_action.triggered.connect(self._toggle_auto_start)
        menu.addAction(auto_action)

        menu.addSeparator()

        # Hide to tray
        hide_action = QAction("Hide to Tray", self)
        hide_action.triggered.connect(self.hide)
        menu.addAction(hide_action)

        # Always on top toggle
        top_action = QAction("Always on Top", self)
        top_action.setCheckable(True)
        top_action.setChecked(True)
        top_action.triggered.connect(self._toggle_always_on_top)
        menu.addAction(top_action)

        menu.addSeparator()

        quit_action = QAction("Exit", self)
        quit_action.triggered.connect(self._save_and_quit)
        menu.addAction(quit_action)

        menu.exec(self.mapToGlobal(pos))

    # ── UI Construction ───────────────────────────────────────

    def _setup_ui(self) -> None:
        """Build the complete UI layout."""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ── Title Bar ──
        self._build_title_bar(main_layout)

        # ── Scroll Area ──
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")

        scroll_content = QWidget()
        scroll_content.setStyleSheet(f"background-color: {BG_DARK};")
        self._scroll_layout = QVBoxLayout(scroll_content)
        self._scroll_layout.setContentsMargins(6, 4, 6, 4)
        self._scroll_layout.setSpacing(2)

        # ── CPU Section ──
        self._cpu_section = SectionWidget("CPU", "🔥", COLOR_CPU)
        self._cpu_content = self._build_cpu_content()
        self._cpu_section.set_content(self._cpu_content)
        self._scroll_layout.addWidget(self._cpu_section)

        # ── GPU Section ──
        self._gpu_section = SectionWidget("GPU", "🎮", COLOR_GPU)
        self._gpu_content = self._build_gpu_content()
        self._gpu_section.set_content(self._gpu_content)
        self._scroll_layout.addWidget(self._gpu_section)

        # ── Memory Section ──
        self._mem_section = SectionWidget("Memory", "💾", COLOR_MEMORY)
        self._mem_content = self._build_memory_content()
        self._mem_section.set_content(self._mem_content)
        self._scroll_layout.addWidget(self._mem_section)

        # ── Network Section ──
        self._net_section = SectionWidget("Network", "🌐", COLOR_NETWORK)
        self._net_content = self._build_network_content()
        self._net_section.set_content(self._net_content)
        self._scroll_layout.addWidget(self._net_section)

        # ── Disk Section ──
        self._disk_section = SectionWidget("Disks", "💿", COLOR_DISK)
        self._disk_content = self._build_disk_content()
        self._disk_section.set_content(self._disk_content)
        self._scroll_layout.addWidget(self._disk_section)

        self._scroll_layout.addStretch()
        scroll.setWidget(scroll_content)
        main_layout.addWidget(scroll, 1)

        # ── Toolbar ──
        self._build_toolbar(main_layout)

    def _build_title_bar(self, parent_layout: QVBoxLayout) -> None:
        """Build the draggable title bar."""
        bar = QWidget()
        bar.setObjectName("titleBar")
        bar.setFixedHeight(26)
        bar_layout = QHBoxLayout(bar)
        bar_layout.setContentsMargins(10, 0, 6, 0)
        bar_layout.setSpacing(6)

        icon = QLabel("📊")
        icon.setObjectName("titleIcon")
        bar_layout.addWidget(icon)

        title = QLabel("SYSTEM MONITOR")
        title.setObjectName("titleLabel")
        bar_layout.addWidget(title)

        bar_layout.addStretch()

        # Minimize button
        min_btn = QPushButton("—")
        min_btn.setObjectName("toolbarBtn")
        min_btn.setFixedSize(20, 20)
        min_btn.clicked.connect(self.hide)
        bar_layout.addWidget(min_btn)

        parent_layout.addWidget(bar)

    def _build_toolbar(self, parent_layout: QVBoxLayout) -> None:
        """Build the bottom toolbar."""
        bar = QWidget()
        bar.setObjectName("toolbar")
        bar.setFixedHeight(22)
        bar_layout = QHBoxLayout(bar)
        bar_layout.setContentsMargins(8, 0, 8, 0)
        bar_layout.setSpacing(4)

        version_label = QLabel("v1.0")
        version_label.setObjectName("naLabel")
        bar_layout.addWidget(version_label)

        bar_layout.addStretch()

        parent_layout.addWidget(bar)

    # ── Section Content Builders ──────────────────────────────

    def _build_cpu_content(self) -> QWidget:
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setContentsMargins(8, 2, 8, 4)
        layout.setSpacing(2)

        # Usage gauge
        self._cpu_gauge = GaugeBar(COLOR_CPU, height=14)
        layout.addWidget(self._cpu_gauge)

        # Details row
        detail = QHBoxLayout()
        detail.setSpacing(8)

        self._cpu_temp_label = self._make_label("Temp: --", "metricValue")
        detail.addWidget(self._cpu_temp_label)
        detail.addStretch()

        layout.addLayout(detail)

        # Core breakdown (mini bars)
        self._cpu_cores_widget = QWidget()
        self._cpu_cores_layout = QHBoxLayout(self._cpu_cores_widget)
        self._cpu_cores_layout.setContentsMargins(0, 0, 0, 0)
        self._cpu_cores_layout.setSpacing(1)
        layout.addWidget(self._cpu_cores_widget)

        return w

    def _build_gpu_content(self) -> QWidget:
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setContentsMargins(8, 2, 8, 4)
        layout.setSpacing(2)

        self._gpu_name_label = self._make_label("N/A", "metricLabel")
        layout.addWidget(self._gpu_name_label)

        self._gpu_gauge = GaugeBar(COLOR_GPU, height=12)
        layout.addWidget(self._gpu_gauge)

        detail = QHBoxLayout()
        detail.setSpacing(8)
        self._gpu_temp_label = self._make_label("Temp: --", "metricValue")
        detail.addWidget(self._gpu_temp_label)
        detail.addStretch()
        layout.addLayout(detail)

        self._gpu_vram_bar = VramBar()
        layout.addWidget(self._gpu_vram_bar)

        return w

    def _build_memory_content(self) -> QWidget:
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setContentsMargins(8, 2, 8, 4)
        layout.setSpacing(2)

        self._mem_gauge = GaugeBar(COLOR_MEMORY, height=14)
        layout.addWidget(self._mem_gauge)

        detail = QHBoxLayout()
        self._mem_text = self._make_label("-- / --", "metricValue")
        detail.addWidget(self._mem_text)
        detail.addStretch()
        layout.addLayout(detail)

        return w

    def _build_network_content(self) -> QWidget:
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setContentsMargins(8, 2, 8, 4)
        layout.setSpacing(2)

        # Download / Upload rates
        net_row = QHBoxLayout()
        net_row.setSpacing(12)

        down_label = QLabel("▼")
        down_label.setStyleSheet(f"color: {COLOR_NET_DOWN}; font-size: 10px;")
        net_row.addWidget(down_label)
        self._net_down_label = self._make_label("--", "metricValue")
        net_row.addWidget(self._net_down_label)

        up_label = QLabel("▲")
        up_label.setStyleSheet(f"color: {COLOR_NET_UP}; font-size: 10px;")
        net_row.addWidget(up_label)
        self._net_up_label = self._make_label("--", "metricValue")
        net_row.addWidget(self._net_up_label)

        net_row.addStretch()
        layout.addLayout(net_row)

        # Per-process list container
        self._net_processes_widget = QWidget()
        self._net_processes_layout = QVBoxLayout(self._net_processes_widget)
        self._net_processes_layout.setContentsMargins(0, 2, 0, 0)
        self._net_processes_layout.setSpacing(0)
        layout.addWidget(self._net_processes_widget)

        return w

    def _build_disk_content(self) -> QWidget:
        w = QWidget()
        self._disk_layout = QVBoxLayout(w)
        self._disk_layout.setContentsMargins(8, 2, 8, 4)
        self._disk_layout.setSpacing(2)
        return w

    # ── Helpers ───────────────────────────────────────────────

    @staticmethod
    def _make_label(text: str, style: str) -> QLabel:
        label = QLabel(text)
        label.setObjectName(style)
        return label

    # ── Timer & Refresh ───────────────────────────────────────

    def _setup_timer(self) -> None:
        """QTimer to refresh the display every 1000ms."""
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._refresh_display)
        self._timer.start(1000)

    def _refresh_display(self) -> None:
        """Read latest snapshot from DataStore and update all widgets."""
        try:
            snap = self._data_store.read_snapshot()
            self._refresh_cpu(snap)
            self._refresh_gpu(snap)
            self._refresh_memory(snap)
            self._refresh_network(snap)
            self._refresh_disks(snap)
        except Exception as e:
            logger.debug(f"Display refresh error: {e}")

    def _refresh_cpu(self, snap: SystemSnapshot) -> None:
        cpu = snap.cpu
        self._cpu_gauge.set_value(cpu.usage_percent)

        if cpu.temperature is not None:
            color = temp_color(cpu.temperature)
            self._cpu_temp_label.setText(f"Temp: {cpu.temperature:.0f}°C")
            self._cpu_temp_label.setStyleSheet(f"color: {color}; font-size: 10px; font-weight: bold;")
        else:
            self._cpu_temp_label.setText("Temp: N/A")
            self._cpu_temp_label.setStyleSheet(f"color: {TEXT_DIM}; font-size: 10px;")

        # Per-core mini indicators
        if cpu.per_core:
            # Clear old core widgets
            while self._cpu_cores_layout.count():
                item = self._cpu_cores_layout.takeAt(0)
                if item.widget():
                    item.widget().deleteLater()

            for core_pct in cpu.per_core[:16]:  # Max 16 cores
                dot = QLabel()
                dot.setFixedSize(10, 10)
                # Color gradient from green to red based on usage
                if core_pct < 30:
                    c = COLOR_GPU
                elif core_pct < 70:
                    c = COLOR_MEMORY
                else:
                    c = COLOR_NET_UP  # red
                dot.setStyleSheet(
                    f"background-color: {c}; border-radius: 5px; "
                    f"opacity: {0.4 + core_pct / 100 * 0.6};"
                )
                dot.setToolTip(f"Core: {core_pct:.0f}%")
                self._cpu_cores_layout.addWidget(dot)

    def _refresh_gpu(self, snap: SystemSnapshot) -> None:
        gpu = snap.gpu
        if gpu.available:
            self._gpu_name_label.setText(gpu.name)
            self._gpu_gauge.set_value(gpu.usage_percent)

            if gpu.temperature is not None:
                color = temp_color(gpu.temperature)
                self._gpu_temp_label.setText(f"Temp: {gpu.temperature:.0f}°C")
                self._gpu_temp_label.setStyleSheet(f"color: {color}; font-size: 10px; font-weight: bold;")
            else:
                self._gpu_temp_label.setText("Temp: N/A")

            self._gpu_vram_bar.set_values(gpu.vram_used_mb, gpu.vram_total_mb)
            self._gpu_vram_bar.setVisible(True)
        else:
            self._gpu_name_label.setText("GPU: N/A")
            self._gpu_gauge.set_value(0)
            self._gpu_temp_label.setText("Temp: N/A")
            self._gpu_vram_bar.setVisible(False)

    def _refresh_memory(self, snap: SystemSnapshot) -> None:
        mem = snap.memory
        self._mem_gauge.set_value(mem.usage_percent)
        self._mem_text.setText(f"{mem.used_gb:.1f}G / {mem.total_gb:.1f}G")

    def _refresh_network(self, snap: SystemSnapshot) -> None:
        net = snap.network
        self._net_down_label.setText(format_bytes_per_sec(net.total_down_bps))
        self._net_up_label.setText(format_bytes_per_sec(net.total_up_bps))

        # Per-process list
        # Clear old process rows
        while self._net_processes_layout.count():
            item = self._net_processes_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        if net.processes:
            for proc in net.processes[:5]:
                row = NetworkProcessRow(proc.name, proc.connections)
                self._net_processes_layout.addWidget(row)
        else:
            empty = QLabel("  No active connections")
            empty.setObjectName("naLabel")
            self._net_processes_layout.addWidget(empty)

    def _refresh_disks(self, snap: SystemSnapshot) -> None:
        # Rebuild disk section content
        # Clear old disk widgets except the first one (content container)
        while self._disk_layout.count():
            item = self._disk_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        for disk in snap.disks:
            disk_row = QHBoxLayout()
            disk_row.setSpacing(6)

            # Drive label
            drive_label = QLabel(f"{disk.device}")
            drive_label.setObjectName("metricValue")
            drive_label.setFixedWidth(30)
            disk_row.addWidget(drive_label)

            # Usage bar
            gauge = GaugeBar(COLOR_DISK, height=10)
            gauge.set_value(disk.usage_percent)
            disk_row.addWidget(gauge, 1)

            # Temp
            if disk.temperature is not None:
                temp_label = QLabel(f"{disk.temperature:.0f}°C")
                color = temp_color(disk.temperature)
                temp_label.setStyleSheet(f"color: {color}; font-size: 10px; font-weight: bold;")
            else:
                temp_label = QLabel("")
            temp_label.setObjectName("metricValue")
            temp_label.setFixedWidth(36)
            disk_row.addWidget(temp_label)

            self._disk_layout.addLayout(disk_row)

    # ── Window State ──────────────────────────────────────────

    def _load_window_state(self) -> None:
        """Restore saved window position."""
        cfg = self._window_config
        if cfg.position_x is not None and cfg.position_y is not None:
            # Validate that position is within screen bounds
            screen = QApplication.primaryScreen()
            if screen:
                geo = screen.availableGeometry()
                x = max(geo.left(), min(cfg.position_x, geo.right() - self.width()))
                y = max(geo.top(), min(cfg.position_y, geo.bottom() - self.height()))
                self.move(x, y)
        else:
            # Default: top-right corner
            screen = QApplication.primaryScreen()
            if screen:
                geo = screen.availableGeometry()
                x = geo.right() - self.width() - 20
                y = geo.top() + 40
                self.move(x, y)

    def _save_window_state(self) -> None:
        """Persist window position to config."""
        cfg = ConfigManager().get()
        cfg.window.position_x = self.x()
        cfg.window.position_y = self.y()
        cfg.window.opacity = self.windowOpacity()
        ConfigManager().save()

    # ── Interactivity ─────────────────────────────────────────

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            # Only allow drag from title bar area (top 30px)
            if event.position().y() < 30:
                self._drag_pos = event.globalPosition().toPoint()

    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        if self._drag_pos is not None and event.buttons() & Qt.MouseButton.LeftButton:
            delta = event.globalPosition().toPoint() - self._drag_pos
            self.move(self.pos() + delta)
            self._drag_pos = event.globalPosition().toPoint()

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        self._drag_pos = None

    def wheelEvent(self, event: QWheelEvent) -> None:
        """Scroll to adjust window opacity."""
        delta = event.angleDelta().y()
        current = self.windowOpacity()
        if delta > 0:
            new_opacity = min(1.0, current + 0.05)
        else:
            new_opacity = max(0.3, current - 0.05)
        self.setWindowOpacity(new_opacity)

    def _set_opacity(self, opacity: float) -> None:
        self.setWindowOpacity(opacity)

    def _toggle_auto_start(self, enabled: bool) -> None:
        set_auto_start(enabled)

    def _toggle_always_on_top(self, enabled: bool) -> None:
        if enabled:
            self.setWindowFlags(self.windowFlags() | Qt.WindowType.WindowStaysOnTopHint)
        else:
            self.setWindowFlags(self.windowFlags() & ~Qt.WindowType.WindowStaysOnTopHint)
        self.show()  # Need to re-show after changing flags

    # ── Lifecycle ─────────────────────────────────────────────

    def closeEvent(self, event: QCloseEvent) -> None:
        """Save state on close."""
        self._save_window_state()
        event.accept()

    def _save_and_quit(self) -> None:
        """Save state then quit."""
        self._save_window_state()
        QApplication.quit()

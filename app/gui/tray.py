"""System tray icon and menu manager."""
import logging

from PySide6.QtWidgets import QSystemTrayIcon, QMenu, QApplication
from PySide6.QtGui import QIcon, QAction, QPixmap, QPainter, QColor, QFont
from PySide6.QtCore import QTimer

from app.gui.themes import active_theme
from app.utils.startup import set_auto_start, is_auto_start_enabled

logger = logging.getLogger(__name__)


def _create_tray_icon() -> QIcon:
    """Generate a simple colored-square icon for the system tray."""
    colors = active_theme().colors
    font_ui = active_theme().font_ui

    pixmap = QPixmap(32, 32)
    pixmap.fill(QColor(0, 0, 0, 0))  # transparent

    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)

    # Draw a rounded dark square
    painter.setBrush(QColor(colors.bg_dark))
    painter.setPen(QColor(colors.border_strong))
    painter.drawRoundedRect(2, 2, 28, 28, 6, 6)

    # Draw "M" text
    painter.setPen(QColor(colors.cpu))
    font = QFont(font_ui, 14, QFont.Weight.Bold)
    painter.setFont(font)
    painter.drawText(pixmap.rect(), 0x84, "M")  # AlignCenter

    painter.end()
    return QIcon(pixmap)


class TrayManager:
    """Manages the system tray icon and its context menu."""

    def __init__(self, main_window) -> None:
        self._window = main_window
        self._icon = _create_tray_icon()
        self._tray = QSystemTrayIcon(self._icon)
        self._tray.setToolTip("System Monitor")
        self._build_menu()

        # Double-click shows/hides window
        self._tray.activated.connect(self._on_activated)
        self._tray.show()

        # Update tooltip periodically
        self._tooltip_timer = QTimer()
        self._tooltip_timer.timeout.connect(self._update_tooltip)
        self._tooltip_timer.start(3000)

    def _build_menu(self) -> None:
        menu = QMenu()

        show_action = QAction("Show / Hide", menu)
        show_action.triggered.connect(self._toggle_window)
        menu.addAction(show_action)

        menu.addSeparator()

        self._auto_start_action = QAction("Start with Windows", menu)
        self._auto_start_action.setCheckable(True)
        self._auto_start_action.setChecked(is_auto_start_enabled())
        self._auto_start_action.triggered.connect(self._toggle_auto_start)
        menu.addAction(self._auto_start_action)

        menu.addSeparator()

        quit_action = QAction("Exit", menu)
        quit_action.triggered.connect(self._quit_app)
        menu.addAction(quit_action)

        self._tray.setContextMenu(menu)

    def _toggle_window(self) -> None:
        if self._window.isVisible():
            self._window.hide()
        else:
            self._window.show()
            self._window.raise_()
            self._window.activateWindow()

    def _toggle_auto_start(self, enabled: bool) -> None:
        success = set_auto_start(enabled)
        if not success:
            self._auto_start_action.setChecked(not enabled)

    def _quit_app(self) -> None:
        self._window._save_and_quit()
        QApplication.quit()

    def _on_activated(self, reason) -> None:
        if reason == QSystemTrayIcon.ActivationReason.DoubleClick:
            self._toggle_window()

    def _update_tooltip(self) -> None:
        """Refresh tray tooltip with current stats summary."""
        try:
            snap = self._window._data_store.read_snapshot()
            parts = []
            if snap.cpu.usage_percent > 0:
                parts.append(f"CPU {snap.cpu.usage_percent:.0f}%")
            if snap.gpu.available:
                parts.append(f"GPU {snap.gpu.usage_percent:.0f}%")
            if snap.memory.total_gb > 0:
                parts.append(f"MEM {snap.memory.usage_percent:.0f}%")
            if snap.network.total_down_bps > 0 or snap.network.total_up_bps > 0:
                parts.append(f"NET ↓{snap.network.total_down_bps/1024:.0f}K ↑{snap.network.total_up_bps/1024:.0f}K")

            summary = " | ".join(parts) if parts else "System Monitor"
            self._tray.setToolTip(f"System Monitor\n{summary}")
        except Exception:
            pass

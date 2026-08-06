"""Custom gauge and display widgets for the monitor."""

from PySide6.QtWidgets import QWidget, QLabel, QHBoxLayout, QVBoxLayout
from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import (
    QPainter, QColor, QPen, QBrush, QLinearGradient, QPainterPath,
    QFont, QFontDatabase,
)

from app.gui.styles import (
    COLOR_CPU, COLOR_GPU, COLOR_MEMORY, COLOR_NETWORK, COLOR_DISK,
    COLOR_NET_DOWN, COLOR_NET_UP, COLOR_TEMP_LOW, COLOR_TEMP_MID, COLOR_TEMP_HIGH,
    BG_MID, BG_LIGHT, BG_DARK, TEXT_PRIMARY, TEXT_SECONDARY, TEXT_DIM,
)


def _get_mono_font(size: int = 10, bold: bool = False) -> QFont:
    """Get a monospace font with fallbacks."""
    font = QFont("Consolas", size)
    font.setStyleHint(QFont.StyleHint.Monospace)
    if bold:
        font.setBold(True)
    return font


def _get_ui_font(size: int = 10, bold: bool = False) -> QFont:
    """Get a UI font with CJK support."""
    font = QFont("Microsoft YaHei", size)
    font.setStyleHint(QFont.StyleHint.SansSerif)
    if bold:
        font.setBold(True)
    return font


def temp_color(celsius: float | None) -> str:
    """Return a color string for a temperature value."""
    if celsius is None:
        return TEXT_DIM
    if celsius < 50:
        return COLOR_TEMP_LOW
    if celsius < 75:
        return COLOR_TEMP_MID
    return COLOR_TEMP_HIGH


def format_bytes_per_sec(bps: float) -> str:
    """Format bytes per second to human-readable string."""
    if bps < 1024:
        return f"{bps:.0f} B/s"
    elif bps < 1024 * 1024:
        return f"{bps / 1024:.1f} KB/s"
    elif bps < 1024 * 1024 * 1024:
        return f"{bps / (1024 * 1024):.2f} MB/s"
    else:
        return f"{bps / (1024 ** 3):.2f} GB/s"


class GaugeBar(QWidget):
    """A minimal horizontal gauge bar with percentage overlay."""

    def __init__(self, color: str = COLOR_CPU, height: int = 12, parent=None) -> None:
        super().__init__(parent)
        self._value: float = 0.0  # 0-100
        self._color = QColor(color)
        self._bg_color = QColor(BG_LIGHT)
        self._h = height
        self.setFixedHeight(height + 4)
        self.setMinimumWidth(60)

    def set_value(self, value: float) -> None:
        """Set gauge value (0-100)."""
        self._value = max(0.0, min(100.0, value))
        self.update()

    def set_color(self, color: str) -> None:
        self._color = QColor(color)
        self.update()

    def paintEvent(self, event) -> None:
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)

        w = self.width()
        h = self._h
        y = (self.height() - h) / 2
        r = h / 2

        # Background track
        track_path = QPainterPath()
        track_path.addRoundedRect(QRectF(0, y, w, h), r, r)
        p.fillPath(track_path, self._bg_color)

        # Fill bar
        fill_w = max(0, (w - 4) * self._value / 100.0)
        if fill_w > 0:
            gradient = QLinearGradient(0, 0, w, 0)
            gradient.setColorAt(0, self._color)
            gradient.setColorAt(1, self._color.lighter(130))
            fill_path = QPainterPath()
            if fill_w > r * 2:
                fill_path.addRoundedRect(QRectF(2, y + 2, fill_w, h - 4), r - 2, r - 2)
            else:
                fill_path.addRoundedRect(QRectF(2, y + 2, fill_w, h - 4), 2, 2)
            p.fillPath(fill_path, gradient)

        # Percentage text
        p.setFont(_get_mono_font(9))
        p.setPen(QColor(TEXT_PRIMARY))
        p.drawText(QRectF(0, 0, w, self.height()), Qt.AlignmentFlag.AlignCenter,
                   f"{self._value:.0f}%")

        p.end()


class VramBar(QWidget):
    """Gauge bar for VRAM showing used/total."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self._used_mb: float = 0.0
        self._total_mb: float = 0.0
        self.setFixedHeight(16)
        self.setMinimumWidth(60)

    def set_values(self, used_mb: float, total_mb: float) -> None:
        self._used_mb = used_mb
        self._total_mb = total_mb
        self.update()

    def paintEvent(self, event) -> None:
        if self._total_mb <= 0:
            return

        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)

        w = self.width()
        h = 12
        y = (self.height() - h) / 2
        r = h / 2
        pct = min(100.0, self._used_mb / self._total_mb * 100)

        # Background
        track_path = QPainterPath()
        track_path.addRoundedRect(QRectF(0, y, w, h), r, r)
        p.fillPath(track_path, QColor(BG_LIGHT))

        # Fill
        fill_w = max(0, (w - 4) * pct / 100.0)
        if fill_w > 0:
            color = QColor(COLOR_GPU)
            gradient = QLinearGradient(0, 0, w, 0)
            gradient.setColorAt(0, color)
            gradient.setColorAt(1, color.lighter(130))
            fill_path = QPainterPath()
            fill_path.addRoundedRect(QRectF(2, y + 2, fill_w, h - 4), r - 2, r - 2)
            p.fillPath(fill_path, gradient)

        # Text: "3.0G / 12.0G"
        p.setFont(_get_mono_font(8))
        p.setPen(QColor(TEXT_PRIMARY))
        used_str = f"{self._used_mb / 1024:.1f}G" if self._used_mb >= 1024 else f"{self._used_mb:.0f}M"
        total_str = f"{self._total_mb / 1024:.1f}G" if self._total_mb >= 1024 else f"{self._total_mb:.0f}M"
        p.drawText(QRectF(0, 0, w, self.height()), Qt.AlignmentFlag.AlignCenter,
                   f"{used_str} / {total_str}")

        p.end()


class SectionWidget(QWidget):
    """Collapsible section with header and content area."""

    def __init__(self, title: str, icon: str, accent_color: str, parent=None) -> None:
        super().__init__(parent)
        self._title = title
        self._icon = icon
        self._accent = accent_color
        self._collapsed = False
        self._content: QWidget | None = None

        self._layout = QVBoxLayout(self)
        self._layout.setContentsMargins(0, 0, 0, 0)
        self._layout.setSpacing(1)

        # Header
        self._header = QWidget()
        self._header.setObjectName("sectionHeader")
        self._header.setCursor(Qt.CursorShape.PointingHandCursor)
        header_layout = QHBoxLayout(self._header)
        header_layout.setContentsMargins(8, 2, 8, 2)
        header_layout.setSpacing(4)

        self._icon_label = QLabel(icon)
        self._icon_label.setFixedWidth(18)
        self._icon_label.setStyleSheet(f"color: {accent_color}; font-size: 12px;")

        self._title_label = QLabel(title)
        self._title_label.setObjectName("sectionHeader")
        header_layout.addWidget(self._icon_label)
        header_layout.addWidget(self._title_label)
        header_layout.addStretch()

        self._layout.addWidget(self._header)

    def set_content(self, widget: QWidget) -> None:
        """Set the content widget shown below the header."""
        self._content = widget
        self._layout.addWidget(widget)

    def set_collapsed(self, collapsed: bool) -> None:
        if self._content:
            self._content.setVisible(not collapsed)
        self._collapsed = collapsed

    def is_collapsed(self) -> bool:
        return self._collapsed

    def mousePressEvent(self, event) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self.set_collapsed(not self._collapsed)

    def set_color(self, color: str) -> None:
        self._accent = color
        self._icon_label.setStyleSheet(f"color: {color}; font-size: 12px;")


class NetworkProcessRow(QWidget):
    """Single row showing a process's network activity."""

    def __init__(self, name: str, connections: int, parent=None) -> None:
        super().__init__(parent)
        self.setFixedHeight(18)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 0, 8, 0)
        layout.setSpacing(6)

        name_label = QLabel(name)
        name_label.setObjectName("metricValueSmall")
        name_label.setMaximumWidth(120)
        layout.addWidget(name_label)

        layout.addStretch()

        conn_label = QLabel(f"{connections} conns")
        conn_label.setObjectName("metricValueSmall")
        layout.addWidget(conn_label)

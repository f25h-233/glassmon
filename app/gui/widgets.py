"""Custom gauge and display widgets for the monitor."""

from PySide6.QtWidgets import QWidget, QLabel, QHBoxLayout, QVBoxLayout
from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import (
    QPainter, QColor, QLinearGradient, QPainterPath, QFont,
)

from app.gui.themes import active_theme


def _get_mono_font(size: int = 10, bold: bool = False) -> QFont:
    """Get a monospace font with fallbacks."""
    font = QFont(active_theme().font_mono, size)
    font.setStyleHint(QFont.StyleHint.Monospace)
    if bold:
        font.setBold(True)
    return font


def _get_ui_font(size: int = 10, bold: bool = False) -> QFont:
    """Get a UI font with CJK support."""
    font = QFont(active_theme().font_ui, size)
    font.setStyleHint(QFont.StyleHint.SansSerif)
    if bold:
        font.setBold(True)
    return font


def temp_color(celsius: float | None) -> str:
    """Return a color string for a temperature value."""
    colors = active_theme().colors
    if celsius is None:
        return colors.text_dim
    if celsius < 50:
        return colors.temp_low
    if celsius < 75:
        return colors.temp_mid
    return colors.temp_high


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


def _paint_bar(p: QPainter, w: int, h: int, value: float,
               color: QColor, text: str) -> None:
    """Paint one gauge bar in the active theme's chosen shape.

    Shared by GaugeBar and VramBar so every theme's art direction
    applies uniformly. Shapes: pill / rect / segmented / glow / none.
    """
    theme = active_theme()
    colors = theme.colors
    parts = theme.parts
    shape = parts.gauge_shape
    y = (p.device().height() - h) / 2
    r = h / 2

    if shape == "none":
        p.setFont(_get_mono_font(11, bold=True))
        p.setPen(QColor(colors.text_primary))
        p.drawText(QRectF(0, 0, w, p.device().height()),
                   Qt.AlignmentFlag.AlignCenter, text)
        return

    # Background track
    if parts.gauge_track:
        track_path = QPainterPath()
        track_path.addRoundedRect(QRectF(0, y, w, h), r, r)
        p.fillPath(track_path, QColor(colors.bg_light))

    fill_w = max(0.0, (w - 4) * value / 100.0)
    if fill_w > 0:
        if shape == "segmented":
            n = 10
            gap = 2
            seg_w = (w - 4 - (n - 1) * gap) / n
            filled = round(n * value / 100.0)
            for i in range(n):
                seg = QRectF(2 + i * (seg_w + gap), y + 1, seg_w, h - 2)
                if i < filled:
                    p.fillRect(seg, color)
                elif parts.gauge_track:
                    p.fillRect(seg, QColor(colors.bg_light))
                else:
                    p.fillRect(seg, QColor(colors.border))
        elif shape == "rect":
            fill = QRectF(2, y + 1, fill_w, h - 2)
            p.fillRect(fill, color)
            # crisp top highlight edge
            hi = QColor(color.lighter(160))
            p.fillRect(QRectF(2, y + 1, fill_w, 2), hi)
        elif shape == "glow":
            slim_h = max(3, h * 0.45)
            slim_y = (p.device().height() - slim_h) / 2
            halo_a = QColor(color)
            halo_a.setAlpha(45)
            halo_b = QColor(color)
            halo_b.setAlpha(22)
            p.fillRect(QRectF(2, slim_y - 5, fill_w, slim_h + 10), halo_b)
            p.fillRect(QRectF(2, slim_y - 2, fill_w, slim_h + 4), halo_a)
            p.fillRect(QRectF(2, slim_y, fill_w, slim_h), color)
        else:  # pill — the classic rounded gradient capsule
            gradient = QLinearGradient(0, 0, w, 0)
            gradient.setColorAt(0, color)
            gradient.setColorAt(1, color.lighter(130))
            fill_path = QPainterPath()
            if fill_w > r * 2:
                fill_path.addRoundedRect(QRectF(2, y + 2, fill_w, h - 4), r - 2, r - 2)
            else:
                fill_path.addRoundedRect(QRectF(2, y + 2, fill_w, h - 4), 2, 2)
            p.fillPath(fill_path, gradient)

    # Value text
    if parts.gauge_text != "none":
        p.setFont(_get_mono_font(9))
        p.setPen(QColor(colors.text_primary))
        rect = QRectF(0, 0, w, p.device().height())
        if parts.gauge_text == "right":
            p.drawText(rect, Qt.AlignmentFlag.AlignRight
                       | Qt.AlignmentFlag.AlignVCenter, text + "  ")
        else:
            p.drawText(rect, Qt.AlignmentFlag.AlignCenter, text)


class GaugeBar(QWidget):
    """A minimal horizontal gauge bar with percentage overlay."""

    def __init__(self, color: str = "#00BCD4", height: int = 12, parent=None) -> None:
        super().__init__(parent)
        self._value: float = 0.0  # 0-100
        self._color = QColor(color)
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
        _paint_bar(p, self.width(), self._h, self._value,
                   self._color, f"{self._value:.0f}%")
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

        pct = min(100.0, self._used_mb / self._total_mb * 100)
        used_str = f"{self._used_mb / 1024:.1f}G" if self._used_mb >= 1024 else f"{self._used_mb:.0f}M"
        total_str = f"{self._total_mb / 1024:.1f}G" if self._total_mb >= 1024 else f"{self._total_mb:.0f}M"

        _paint_bar(p, self.width(), 12, pct, QColor(active_theme().colors.gpu),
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

    def set_icon(self, icon: str) -> None:
        """Swap the leading glyph (theme-driven art direction)."""
        self._icon_label.setText(icon)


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

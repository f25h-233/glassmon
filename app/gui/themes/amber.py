"""Amber theme — 1980s amber CRT, square, oversized phosphor type.

Design language: everything glows amber on near-black, including the
frames and the scrollbar. Big Lucida Console numerals, zero radius,
block arrows as section glyphs. The toolbar and title bar melt into
the canvas — only the phosphor matters.
"""

from app.gui.themes.base import Theme, ThemeColors, ThemeParts

_COLORS = ThemeColors(
    cpu="#FFB300",       # Amber
    gpu="#FFC266",       # Light amber
    memory="#FF8F00",    # Deep amber
    network="#FFD180",   # Sand
    net_down="#FFB74D",  # Honey
    net_up="#FF5722",    # Overheat
    disk="#FFA726",      # Orange
    temp_low="#FFB300",  # Amber (cool)
    temp_mid="#FF9100",  # Orange (warm)
    temp_high="#FF5722", # Red (hot)
    bg_dark="#0D0802",
    bg_mid="#140D04",
    bg_light="#1A1206",
    bg_hover="#221808",
    border="#FF9E1F",
    border_strong="#B87A10",
    border_soft="#8A5C0C",
    text_primary="#FFB300",
    text_secondary="#B87E1F",
    text_dim="#7A5514",
)

_FONT_UI = "SimHei"
_FONT_MONO = "Lucida Console"


def _build_qss(c: ThemeColors, font_ui: str, font_mono: str) -> str:
    return f"""
QWidget#mainWindow {{
    background-color: {c.bg_dark};
    border: 2px solid {c.border};
    border-radius: 0px;
}}

QWidget#titleBar {{
    background-color: {c.bg_dark};
    border-bottom: 1px solid {c.border};
    padding: 4px 8px;
}}

QLabel#titleLabel {{
    color: {c.border};
    font-size: 13px;
    font-weight: bold;
    font-family: "{font_mono}", "Lucida Console", monospace;
}}

QLabel#titleIcon {{
    font-size: 13px;
    color: {c.border};
}}

QLabel#sectionHeader {{
    color: {c.text_primary};
    font-size: 12px;
    font-weight: bold;
    font-family: "{font_mono}", "Lucida Console", monospace;
    border-left: 3px solid {c.border};
    padding: 1px 0px 1px 5px;
}}

QLabel#metricLabel {{
    color: {c.text_secondary};
    font-size: 11px;
    font-family: "{font_mono}", "Lucida Console", monospace;
    padding: 0px 2px;
}}

QLabel#metricValue {{
    color: {c.text_primary};
    font-size: 12px;
    font-weight: bold;
    font-family: "{font_mono}", "Lucida Console", monospace;
    padding: 0px 2px;
}}

QLabel#metricValueSmall {{
    color: {c.text_secondary};
    font-size: 10px;
    font-family: "{font_mono}", "Lucida Console", monospace;
    padding: 0px 2px;
}}

QLabel#naLabel {{
    color: {c.text_dim};
    font-size: 11px;
    font-style: italic;
    font-family: "{font_mono}", "Lucida Console", monospace;
}}

QWidget#toolbar {{
    background-color: {c.bg_dark};
    border-top: 1px dashed {c.border_strong};
    padding: 2px 6px;
}}

QPushButton#toolbarBtn {{
    background: transparent;
    color: {c.text_secondary};
    border: 1px solid {c.border_strong};
    border-radius: 0px;
    padding: 1px 6px;
    font-size: 10px;
    font-family: "{font_mono}", "Lucida Console", monospace;
}}

QPushButton#toolbarBtn:hover {{
    background-color: {c.bg_hover};
    color: {c.text_primary};
    border-color: {c.border};
}}

QScrollArea {{ background: transparent; border: none; }}

QScrollBar:vertical {{
    background: {c.bg_dark};
    width: 8px;
    border-radius: 0px;
    border-left: 1px solid {c.border_strong};
    margin: 0;
}}

QScrollBar::handle:vertical {{
    background: {c.border};
    border-radius: 0px;
    min-height: 20px;
}}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0px; }}

QMenu {{
    background-color: {c.bg_dark};
    color: {c.text_primary};
    border: 1px solid {c.border};
    border-radius: 0px;
    padding: 4px;
    font-size: 11px;
    font-family: "{font_mono}", "Lucida Console", monospace;
}}

QMenu::item {{
    padding: 5px 24px 5px 12px;
    border-radius: 0px;
}}

QMenu::item:selected {{
    background-color: {c.border};
    color: {c.bg_dark};
}}

QMenu::separator {{
    height: 1px;
    background: {c.border_strong};
    margin: 4px 8px;
}}

QToolTip {{
    background-color: {c.bg_dark};
    color: {c.text_primary};
    border: 1px solid {c.border};
    border-radius: 0px;
    padding: 4px 8px;
    font-size: 10px;
    font-family: "{font_mono}", "Lucida Console", monospace;
}}
"""


AMBER_THEME = Theme(
    name="amber",
    display_name="Amber (琥珀CRT)",
    colors=_COLORS,
    font_ui=_FONT_UI,
    font_mono=_FONT_MONO,
    qss=_build_qss(_COLORS, _FONT_UI, _FONT_MONO),
    parts=ThemeParts(
        gauge_shape="rect",
        title_icon="●",
        section_icons=("▶", "▲", "●", "▼", "■"),
    ),
)

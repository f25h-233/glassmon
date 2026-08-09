"""Forest theme — deep moss, blocky segmented gauges, earthy calm.

Design language: flat dark green canvas, chunky 10-block segmented
bars, warm leaf and bark accents, soft rounded corners. A desk made
of green wood.
"""

from app.gui.themes.base import Theme, ThemeColors, ThemeParts

_COLORS = ThemeColors(
    cpu="#66BB6A",       # Leaf
    gpu="#9CCC65",       # Lime
    memory="#D4E157",    # Moss
    network="#AED581",   # Fern
    net_down="#4FC3F7",  # Brook
    net_up="#FF8A65",    # Berry
    disk="#FFB74D",      # Birch
    temp_low="#A5D6A7",  # Green (cool)
    temp_mid="#FFD54F",  # Amber (warm)
    temp_high="#E57373", # Red (hot)
    bg_dark="#0F1F14",
    bg_mid="#162A1C",
    bg_light="#1E3526",
    bg_hover="#274331",
    border="#2C4A33",
    border_strong="#3A5E43",
    border_soft="#4C7357",
    text_primary="#E8F5E9",
    text_secondary="#9DBBA3",
    text_dim="#6E8F76",
)

_FONT_UI = "Microsoft YaHei"
_FONT_MONO = "Consolas"


def _build_qss(c: ThemeColors, font_ui: str, font_mono: str) -> str:
    return f"""
QWidget#mainWindow {{
    background-color: {c.bg_dark};
    border: 1px solid {c.border};
    border-radius: 8px;
}}

QWidget#titleBar {{
    background-color: {c.bg_mid};
    border-top-left-radius: 8px;
    border-top-right-radius: 8px;
    border-bottom: 2px solid {c.border};
    padding: 4px 8px;
}}

QLabel#titleLabel {{
    color: {c.text_primary};
    font-size: 11px;
    font-weight: bold;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}

QLabel#titleIcon {{ font-size: 14px; }}

QLabel#sectionHeader {{
    color: {c.text_secondary};
    font-size: 11px;
    font-weight: bold;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
    padding: 2px 0px;
}}

QLabel#metricLabel {{
    color: {c.text_secondary};
    font-size: 10px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
    padding: 0px 2px;
}}

QLabel#metricValue {{
    color: {c.text_primary};
    font-size: 10px;
    font-weight: bold;
    font-family: "{font_mono}", "Cascadia Code", monospace;
    padding: 0px 2px;
}}

QLabel#metricValueSmall {{
    color: {c.text_secondary};
    font-size: 9px;
    font-family: "{font_mono}", "Cascadia Code", monospace;
    padding: 0px 2px;
}}

QLabel#naLabel {{
    color: {c.text_dim};
    font-size: 10px;
    font-style: italic;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}

QWidget#toolbar {{
    background-color: {c.bg_mid};
    border-bottom-left-radius: 8px;
    border-bottom-right-radius: 8px;
    border-top: 1px solid {c.border};
    padding: 2px 6px;
}}

QPushButton#toolbarBtn {{
    background: transparent;
    color: {c.text_secondary};
    border: none;
    border-radius: 3px;
    padding: 2px 6px;
    font-size: 10px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}

QPushButton#toolbarBtn:hover {{
    background-color: {c.bg_hover};
    color: {c.text_primary};
}}

QScrollArea {{ background: transparent; border: none; }}

QScrollBar:vertical {{
    background: {c.bg_mid};
    width: 6px;
    border-radius: 3px;
    margin: 0;
}}

QScrollBar::handle:vertical {{
    background: {c.border_strong};
    border-radius: 3px;
    min-height: 20px;
}}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0px; }}

QMenu {{
    background-color: {c.bg_mid};
    color: {c.text_primary};
    border: 1px solid {c.border_strong};
    border-radius: 6px;
    padding: 4px;
    font-size: 11px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}

QMenu::item {{
    padding: 6px 24px 6px 12px;
    border-radius: 3px;
}}

QMenu::item:selected {{ background-color: {c.bg_hover}; }}

QMenu::separator {{
    height: 1px;
    background: {c.border_strong};
    margin: 4px 8px;
}}

QToolTip {{
    background-color: {c.bg_mid};
    color: {c.text_primary};
    border: 1px solid {c.border_soft};
    border-radius: 4px;
    padding: 4px 8px;
    font-size: 10px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}
"""


FOREST_THEME = Theme(
    name="forest",
    display_name="Forest (森林)",
    colors=_COLORS,
    font_ui=_FONT_UI,
    font_mono=_FONT_MONO,
    qss=_build_qss(_COLORS, _FONT_UI, _FONT_MONO),
    parts=ThemeParts(gauge_shape="segmented"),
)

"""Sakura theme — cherry blossom pink, kai-serif headlines, spring light.

Design language: a hanami afternoon. Near-white petals with a blush
gradient, kai-serif (KaiTi) headlines, cherry and wisteria accents,
generous 16px radius, soft pill gauges. Light, gentle, Japanese.
"""

from app.gui.themes.base import Theme, ThemeColors, ThemeParts

_COLORS = ThemeColors(
    cpu="#F06292",       # Cherry
    gpu="#9CCC65",       # New leaf
    memory="#FFB74D",    # Apricot
    network="#B39DDB",   # Wisteria
    net_down="#64B5F6",  # Sky
    net_up="#EF6C7E",    # Azalea
    disk="#FFA77F",      # Peach
    temp_low="#9CCC65",  # Leaf (cool)
    temp_mid="#FFB74D",  # Apricot (warm)
    temp_high="#EF5350", # Camellia (hot)
    bg_dark="#FFF9FB",
    bg_mid="#FFFDFE",
    bg_light="#FBE8EE",
    bg_hover="#F7DCE5",
    border="#F0CCD8",
    border_strong="#E3B2C4",
    border_soft="#D09AAD",
    text_primary="#5A3A4A",
    text_secondary="#93697E",
    text_dim="#B08FA0",
)

_FONT_UI = "Microsoft YaHei"
_FONT_MONO = "Consolas"


def _build_qss(c: ThemeColors, font_ui: str, font_mono: str) -> str:
    return f"""
QWidget#mainWindow {{
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                      stop:0 #FFFCFE, stop:1 #FDF0F6);
    border: 1px solid {c.border};
    border-radius: 16px;
}}

QWidget#titleBar {{
    background-color: {c.bg_mid};
    border-top-left-radius: 16px;
    border-top-right-radius: 16px;
    border-bottom: 1px solid {c.border};
    padding: 5px 10px;
}}

QLabel#titleLabel {{
    color: {c.text_primary};
    font-size: 12px;
    font-weight: bold;
    font-family: "KaiTi", "{font_ui}", serif;
}}

QLabel#titleIcon {{ font-size: 15px; }}

QLabel#sectionHeader {{
    color: {c.text_secondary};
    font-size: 12px;
    font-weight: bold;
    font-family: "KaiTi", "{font_ui}", serif;
    padding: 3px 0px;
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
    border-bottom-left-radius: 16px;
    border-bottom-right-radius: 16px;
    border-top: 1px solid {c.border};
    padding: 3px 8px;
}}

QPushButton#toolbarBtn {{
    background: transparent;
    color: {c.text_secondary};
    border: none;
    border-radius: 7px;
    padding: 2px 8px;
    font-size: 10px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}

QPushButton#toolbarBtn:hover {{
    background-color: {c.bg_hover};
    color: {c.cpu};
}}

QScrollArea {{ background: transparent; border: none; }}

QScrollBar:vertical {{
    background: {c.bg_mid};
    width: 5px;
    border-radius: 2px;
    margin: 0;
}}

QScrollBar::handle:vertical {{
    background: {c.border_strong};
    border-radius: 2px;
    min-height: 20px;
}}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0px; }}

QMenu {{
    background-color: {c.bg_mid};
    color: {c.text_primary};
    border: 1px solid {c.border_strong};
    border-radius: 12px;
    padding: 4px;
    font-size: 11px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}

QMenu::item {{
    padding: 6px 24px 6px 12px;
    border-radius: 7px;
}}

QMenu::item:selected {{
    background-color: {c.bg_hover};
    color: {c.cpu};
}}

QMenu::separator {{
    height: 1px;
    background: {c.border};
    margin: 4px 8px;
}}

QToolTip {{
    background-color: {c.bg_mid};
    color: {c.text_primary};
    border: 1px solid {c.border_strong};
    border-radius: 8px;
    padding: 4px 8px;
    font-size: 10px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}
"""


SAKURA_THEME = Theme(
    name="sakura",
    display_name="Sakura (樱花)",
    colors=_COLORS,
    font_ui=_FONT_UI,
    font_mono=_FONT_MONO,
    qss=_build_qss(_COLORS, _FONT_UI, _FONT_MONO),
)

"""Candy theme — macaron pastels, pill radius, dessert moods.

Design language: a patisserie window. 18px pill radius, strawberry
and lavender pastel gradient, soft berry text, classic gradient
capsule gauges in dessert colors. Round everything — even the menu.
"""

from app.gui.themes.base import Theme, ThemeColors, ThemeParts

_COLORS = ThemeColors(
    cpu="#FF8FB2",       # Strawberry
    gpu="#7BD6B0",       # Mint
    memory="#FFD36E",    # Lemon
    network="#B49CF0",   # Lavender
    net_down="#7BC8F0",  # Blueberry
    net_up="#E87BA0",    # Raspberry
    disk="#FFB37E",      # Peach
    temp_low="#7BD6B0",  # Mint (cool)
    temp_mid="#FFD36E",  # Lemon (warm)
    temp_high="#F27D9C", # Berry (hot)
    bg_dark="#FFF0F5",
    bg_mid="#FFF7FA",
    bg_light="#F6DFE8",
    bg_hover="#F0D2DE",
    border="#E8C9D6",
    border_strong="#DBB0C2",
    border_soft="#C89AB0",
    text_primary="#5C3A4A",
    text_secondary="#93697E",
    text_dim="#B08FA0",
)

_FONT_UI = "Microsoft YaHei"
_FONT_MONO = "Consolas"


def _build_qss(c: ThemeColors, font_ui: str, font_mono: str) -> str:
    return f"""
QWidget#mainWindow {{
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                      stop:0 #FFF4F8, stop:1 #F9EBF6);
    border: 1px solid {c.border};
    border-radius: 18px;
}}

QWidget#titleBar {{
    background-color: {c.bg_mid};
    border-top-left-radius: 18px;
    border-top-right-radius: 18px;
    border-bottom: 1px solid {c.border};
    padding: 5px 10px;
}}

QLabel#titleLabel {{
    color: {c.text_primary};
    font-size: 12px;
    font-weight: bold;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}

QLabel#titleIcon {{ font-size: 15px; }}

QLabel#sectionHeader {{
    color: {c.text_secondary};
    font-size: 12px;
    font-weight: bold;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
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
    border-bottom-left-radius: 18px;
    border-bottom-right-radius: 18px;
    border-top: 1px solid {c.border};
    padding: 3px 8px;
}}

QPushButton#toolbarBtn {{
    background: transparent;
    color: {c.text_secondary};
    border: none;
    border-radius: 8px;
    padding: 2px 8px;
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
    border-radius: 12px;
    padding: 5px;
    font-size: 11px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}

QMenu::item {{
    padding: 7px 26px 7px 14px;
    border-radius: 8px;
}}

QMenu::item:selected {{
    background-color: {c.bg_hover};
    color: {c.text_primary};
}}

QMenu::separator {{
    height: 1px;
    background: {c.border};
    margin: 5px 10px;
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


CANDY_THEME = Theme(
    name="candy",
    display_name="Candy (马卡龙)",
    colors=_COLORS,
    font_ui=_FONT_UI,
    font_mono=_FONT_MONO,
    qss=_build_qss(_COLORS, _FONT_UI, _FONT_MONO),
)

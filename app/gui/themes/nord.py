"""Nord theme — arctic night, frost and aurora, restrained code-cool.

Design language: the Nord palette as a widget. Flat polar-night
panels, snow-storm type, frost and aurora accents, modest 6px radius,
classic pill gauges. The calm of a well-organized code editor.
"""

from app.gui.themes.base import Theme, ThemeColors, ThemeParts

_COLORS = ThemeColors(
    cpu="#88C0D0",       # Frost
    gpu="#A3BE8C",       # Aurora green
    memory="#EBCB8B",    # Aurora yellow
    network="#B48EAD",   # Aurora purple
    net_down="#81A1C1",  # Frost blue
    net_up="#BF616A",    # Aurora red
    disk="#D08770",      # Aurora orange
    temp_low="#A3BE8C",  # Green (cool)
    temp_mid="#EBCB8B",  # Yellow (warm)
    temp_high="#BF616A", # Red (hot)
    bg_dark="#2E3440",
    bg_mid="#3B4252",
    bg_light="#434C5E",
    bg_hover="#4C566A",
    border="#4C566A",
    border_strong="#616E88",
    border_soft="#7B88A1",
    text_primary="#D8DEE9",
    text_secondary="#A2ACC0",
    text_dim="#6E7890",
)

_FONT_UI = "Microsoft YaHei"
_FONT_MONO = "Cascadia Code"


def _build_qss(c: ThemeColors, font_ui: str, font_mono: str) -> str:
    return f"""
QWidget#mainWindow {{
    background-color: {c.bg_dark};
    border: 1px solid {c.border};
    border-radius: 6px;
}}

QWidget#titleBar {{
    background-color: {c.bg_mid};
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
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
    border-bottom-left-radius: 6px;
    border-bottom-right-radius: 6px;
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
    width: 4px;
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
    border-radius: 5px;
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
    border-radius: 3px;
    padding: 4px 8px;
    font-size: 10px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}
"""


NORD_THEME = Theme(
    name="nord",
    display_name="Nord (极夜)",
    colors=_COLORS,
    font_ui=_FONT_UI,
    font_mono=_FONT_MONO,
    qss=_build_qss(_COLORS, _FONT_UI, _FONT_MONO),
)

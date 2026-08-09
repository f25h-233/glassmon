"""Coffee theme — dark roast, cream text, latte and caramel accents.

Design language: a warm café. Vertical gradient from dark roast to
espresso, cream typography, caramel and latte accents, comfortably
rounded 10px corners, classic pill gauges. Slow, warm, cozy.
"""

from app.gui.themes.base import Theme, ThemeColors, ThemeParts

_COLORS = ThemeColors(
    cpu="#D9A05B",       # Caramel
    gpu="#A1887F",       # Mocha
    memory="#E0B584",    # Cappuccino
    network="#BCAAA4",   # Latte foam
    net_down="#8FA9C4",  # Espresso sky
    net_up="#E08B5E",    # Burnt sugar
    disk="#C08552",      # Toffee
    temp_low="#A1887F",  # Mocha (cool)
    temp_mid="#D9A05B",  # Caramel (warm)
    temp_high="#E65C3C", # Chili (hot)
    bg_dark="#241610",
    bg_mid="#2E1D14",
    bg_light="#38251A",
    bg_hover="#432E20",
    border="#4A3320",
    border_strong="#5C412A",
    border_soft="#705038",
    text_primary="#E8D5B7",
    text_secondary="#B39A78",
    text_dim="#85705A",
)

_FONT_UI = "Microsoft YaHei"
_FONT_MONO = "Consolas"


def _build_qss(c: ThemeColors, font_ui: str, font_mono: str) -> str:
    return f"""
QWidget#mainWindow {{
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                      stop:0 {c.bg_mid}, stop:1 {c.bg_dark});
    border: 1px solid {c.border};
    border-radius: 10px;
}}

QWidget#titleBar {{
    background-color: {c.bg_mid};
    border-top-left-radius: 10px;
    border-top-right-radius: 10px;
    border-bottom: 1px solid {c.border};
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
    border-bottom-left-radius: 10px;
    border-bottom-right-radius: 10px;
    border-top: 1px solid {c.border};
    padding: 2px 6px;
}}

QPushButton#toolbarBtn {{
    background: transparent;
    color: {c.text_secondary};
    border: none;
    border-radius: 4px;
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
    border-radius: 8px;
    padding: 4px;
    font-size: 11px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}

QMenu::item {{
    padding: 6px 24px 6px 12px;
    border-radius: 4px;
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


COFFEE_THEME = Theme(
    name="coffee",
    display_name="Coffee (拿铁)",
    colors=_COLORS,
    font_ui=_FONT_UI,
    font_mono=_FONT_MONO,
    qss=_build_qss(_COLORS, _FONT_UI, _FONT_MONO),
)

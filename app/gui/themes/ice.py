"""Ice theme — pale glacier blue, cool translucent light.

Design language: a block of clear ice. Frost-white glass with cool
blue-tinted panels, deep glacial text, rounded corners, and soft
blue gauges. Bright, airy, and quiet.
"""

from app.gui.themes.base import Theme, ThemeColors, ThemeParts

_COLORS = ThemeColors(
    cpu="#0084D6",       # Glacier
    gpu="#00A0A0",       # Teal ice
    memory="#4FC3F7",    # Ice blue
    network="#7C9CF0",   # Periwinkle
    net_down="#0D99FF",  # Arctic
    net_up="#FF6B6B",    # Hot coral
    disk="#5CC8FF",      # Sky
    temp_low="#00A0A0",  # Teal (cool)
    temp_mid="#4FC3F7",  # Ice (warm)
    temp_high="#FF5252", # Coral (hot)
    bg_dark="#F0F7FF",
    bg_mid="#F8FCFF",
    bg_light="#DCEAF5",
    bg_hover="#CFE3F2",
    border="#C2D8E8",
    border_strong="#A8C6DB",
    border_soft="#8FB2CB",
    text_primary="#0E2A3A",
    text_secondary="#4E7288",
    text_dim="#7CA0B5",
)

_FONT_UI = "Microsoft YaHei"
_FONT_MONO = "Consolas"


def _build_qss(c: ThemeColors, font_ui: str, font_mono: str) -> str:
    return f"""
QWidget#mainWindow {{
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                      stop:0 #F4FAFF, stop:1 #EAF4FB);
    border: 1px solid {c.border};
    border-radius: 14px;
}}

QWidget#titleBar {{
    background-color: {c.bg_mid};
    border-top-left-radius: 14px;
    border-top-right-radius: 14px;
    border-bottom: 1px solid {c.border};
    padding: 5px 10px;
}}

QLabel#titleLabel {{
    color: {c.text_primary};
    font-size: 12px;
    font-weight: bold;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}

QLabel#titleIcon {{ font-size: 14px; }}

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
    border-bottom-left-radius: 14px;
    border-bottom-right-radius: 14px;
    border-top: 1px solid {c.border};
    padding: 3px 8px;
}}

QPushButton#toolbarBtn {{
    background: transparent;
    color: {c.text_secondary};
    border: none;
    border-radius: 6px;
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
    border-radius: 10px;
    padding: 4px;
    font-size: 11px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}

QMenu::item {{
    padding: 6px 24px 6px 12px;
    border-radius: 5px;
}}

QMenu::item:selected {{
    background-color: {c.bg_hover};
    color: {c.net_down};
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
    border-radius: 6px;
    padding: 4px 8px;
    font-size: 10px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}
"""


ICE_THEME = Theme(
    name="ice",
    display_name="Ice (冰蓝)",
    colors=_COLORS,
    font_ui=_FONT_UI,
    font_mono=_FONT_MONO,
    qss=_build_qss(_COLORS, _FONT_UI, _FONT_MONO),
)

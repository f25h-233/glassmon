"""OLED theme — pure black, neon glow, no chrome.

Design language: zero background, hairline borders, glowing slim bars,
geometric glyphs instead of emoji. Every pixel of glow on a true-black
canvas. The title bar melts into the body except for one neon hairline.
"""

from app.gui.themes.base import Theme, ThemeColors, ThemeParts

_COLORS = ThemeColors(
    cpu="#00FFD5",       # Neon mint
    gpu="#00E5FF",       # Neon cyan
    memory="#00FF9D",    # Neon green
    network="#B14EFF",   # Neon purple
    net_down="#2979FF",  # Blue
    net_up="#FF3D5A",    # Neon red
    disk="#FF9E1F",      # Amber
    temp_low="#00FF9D",  # Green (cool)
    temp_mid="#FFB300",  # Amber (warm)
    temp_high="#FF2D55", # Red (hot)
    bg_dark="#000000",
    bg_mid="#0A0A0C",
    bg_light="#0F0F13",
    bg_hover="#1A1A20",
    border="#1C1C22",
    border_strong="#2E2E36",
    border_soft="#3D3D48",
    text_primary="#E8FFF9",
    text_secondary="#7FA39A",
    text_dim="#415E57",
)

_FONT_UI = "Microsoft YaHei"
_FONT_MONO = "Cascadia Code"


def _build_qss(c: ThemeColors, font_ui: str, font_mono: str) -> str:
    return f"""
QWidget#mainWindow {{
    background-color: {c.bg_dark};
    border: 0px solid {c.border};
    border-radius: 4px;
}}

QWidget#titleBar {{
    background-color: {c.bg_dark};
    border-bottom: 1px solid {c.cpu};
    padding: 4px 8px;
}}

QLabel#titleLabel {{
    color: {c.cpu};
    font-size: 10px;
    font-weight: bold;
    letter-spacing: 2px;
    font-family: "{font_mono}", "Cascadia Code", monospace;
}}

QLabel#titleIcon {{ font-size: 12px; color: {c.cpu}; }}

QLabel#sectionHeader {{
    color: {c.text_secondary};
    font-size: 10px;
    font-weight: bold;
    letter-spacing: 1px;
    font-family: "{font_mono}", "Cascadia Code", monospace;
    padding: 2px 0px;
}}

QLabel#metricLabel {{
    color: {c.text_secondary};
    font-size: 9px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
    padding: 0px 2px;
}}

QLabel#metricValue {{
    color: {c.text_primary};
    font-size: 9px;
    font-weight: bold;
    font-family: "{font_mono}", "Cascadia Code", monospace;
    padding: 0px 2px;
}}

QLabel#metricValueSmall {{
    color: {c.text_secondary};
    font-size: 8px;
    font-family: "{font_mono}", "Cascadia Code", monospace;
    padding: 0px 2px;
}}

QLabel#naLabel {{
    color: {c.text_dim};
    font-size: 9px;
    font-style: italic;
    font-family: "{font_mono}", "Cascadia Code", monospace;
}}

QWidget#toolbar {{
    background-color: {c.bg_dark};
    border-top: 1px solid {c.border};
    padding: 2px 6px;
}}

QPushButton#toolbarBtn {{
    background: transparent;
    color: {c.text_secondary};
    border: none;
    border-radius: 2px;
    padding: 2px 6px;
    font-size: 9px;
    font-family: "{font_mono}", "Cascadia Code", monospace;
}}

QPushButton#toolbarBtn:hover {{
    background-color: {c.bg_hover};
    color: {c.cpu};
}}

QScrollArea {{ background: transparent; border: none; }}

QScrollBar:vertical {{
    background: {c.bg_mid};
    width: 2px;
    border-radius: 1px;
    margin: 0;
}}

QScrollBar::handle:vertical {{
    background: {c.cpu};
    border-radius: 1px;
    min-height: 20px;
}}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0px; }}

QMenu {{
    background-color: {c.bg_mid};
    color: {c.text_primary};
    border: 1px solid {c.cpu};
    border-radius: 4px;
    padding: 4px;
    font-size: 10px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}

QMenu::item {{
    padding: 6px 24px 6px 12px;
    border-radius: 2px;
}}

QMenu::item:selected {{
    background-color: {c.bg_hover};
    color: {c.cpu};
}}

QMenu::separator {{
    height: 1px;
    background: {c.border_strong};
    margin: 4px 8px;
}}

QToolTip {{
    background-color: {c.bg_mid};
    color: {c.cpu};
    border: 1px solid {c.cpu};
    border-radius: 2px;
    padding: 4px 8px;
    font-size: 9px;
    font-family: "{font_mono}", "Cascadia Code", monospace;
}}
"""


OLED_THEME = Theme(
    name="oled",
    display_name="OLED (纯黑霓虹)",
    colors=_COLORS,
    font_ui=_FONT_UI,
    font_mono=_FONT_MONO,
    qss=_build_qss(_COLORS, _FONT_UI, _FONT_MONO),
    parts=ThemeParts(
        gauge_shape="glow",
        gauge_track=False,
        title_icon="✦",
        section_icons=("◈", "◉", "◎", "◍", "◐"),
    ),
)

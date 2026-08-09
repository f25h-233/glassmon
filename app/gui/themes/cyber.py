"""Cyber theme — synthwave violet, electric cyan and magenta, sharp.

Design language: a night-drive through a neon city. Deep violet
gradient, razor corners, electric cyan hairline under the title and
a magenta tick on section headers, monospace numbers, glowing slim
gauges, and angular glyphs. Brutal, electric, futuristic.
"""

from app.gui.themes.base import Theme, ThemeColors, ThemeParts

_COLORS = ThemeColors(
    cpu="#00E5FF",       # Electric cyan
    gpu="#2979FF",       # Electric blue
    memory="#FF2E9A",    # Magenta
    network="#B14EFF",   # Neon purple
    net_down="#40C4FF",  # Laser blue
    net_up="#FF1744",    # Alert red
    disk="#FF9100",      # Neon orange
    temp_low="#00E5FF",  # Cyan (cool)
    temp_mid="#FF2E9A",  # Magenta (warm)
    temp_high="#FF1744", # Red (hot)
    bg_dark="#120A1E",
    bg_mid="#180E2A",
    bg_light="#20133A",
    bg_hover="#291A49",
    border="#3D2B5C",
    border_strong="#503A7A",
    border_soft="#64508F",
    text_primary="#E6E0FF",
    text_secondary="#A898D0",
    text_dim="#7A6AA5",
)

_FONT_UI = "Microsoft YaHei"
_FONT_MONO = "Cascadia Code"


def _build_qss(c: ThemeColors, font_ui: str, font_mono: str) -> str:
    return f"""
QWidget#mainWindow {{
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                      stop:0 #1A0F2E, stop:1 {c.bg_dark});
    border: 1px solid {c.border};
    border-radius: 2px;
}}

QWidget#titleBar {{
    background-color: #160D28;
    border-bottom: 1px solid {c.cpu};
    padding: 4px 8px;
}}

QLabel#titleLabel {{
    color: {c.text_primary};
    font-size: 11px;
    font-weight: bold;
    letter-spacing: 2px;
    font-family: "{font_mono}", "Cascadia Code", monospace;
}}

QLabel#titleIcon {{
    font-size: 13px;
    color: {c.memory};
}}

QLabel#sectionHeader {{
    color: {c.text_secondary};
    font-size: 11px;
    font-weight: bold;
    letter-spacing: 1px;
    font-family: "{font_mono}", "Cascadia Code", monospace;
    border-left: 3px solid {c.memory};
    padding: 1px 0px 1px 5px;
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
    font-family: "{font_mono}", "Cascadia Code", monospace;
}}

QWidget#toolbar {{
    background-color: {c.bg_mid};
    border-top: 1px solid {c.border};
    padding: 2px 6px;
}}

QPushButton#toolbarBtn {{
    background: transparent;
    color: {c.text_secondary};
    border: none;
    border-radius: 2px;
    padding: 2px 6px;
    font-size: 10px;
    font-family: "{font_mono}", "Cascadia Code", monospace;
}}

QPushButton#toolbarBtn:hover {{
    background-color: {c.bg_hover};
    color: {c.cpu};
}}

QScrollArea {{ background: transparent; border: none; }}

QScrollBar:vertical {{
    background: {c.bg_mid};
    width: 4px;
    border-radius: 2px;
    margin: 0;
}}

QScrollBar::handle:vertical {{
    background: {c.memory};
    border-radius: 2px;
    min-height: 20px;
}}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0px; }}

QMenu {{
    background-color: {c.bg_mid};
    color: {c.text_primary};
    border: 1px solid {c.cpu};
    border-radius: 2px;
    padding: 4px;
    font-size: 11px;
    font-family: "{font_mono}", "Cascadia Code", monospace;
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
    color: {c.text_primary};
    border: 1px solid {c.cpu};
    border-radius: 2px;
    padding: 4px 8px;
    font-size: 10px;
    font-family: "{font_mono}", "Cascadia Code", monospace;
}}
"""


CYBER_THEME = Theme(
    name="cyber",
    display_name="Cyber (赛博)",
    colors=_COLORS,
    font_ui=_FONT_UI,
    font_mono=_FONT_MONO,
    qss=_build_qss(_COLORS, _FONT_UI, _FONT_MONO),
    parts=ThemeParts(
        gauge_shape="glow",
        gauge_track=True,
        title_icon="◤",
        section_icons=("◢", "◣", "⬇", "◥", "◤"),
    ),
)

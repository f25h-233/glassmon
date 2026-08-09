"""Terminal theme — phosphor green terminal, square corners, mono everything.

Design language: a real terminal. Black canvas, 2px phosphor frame,
zero border-radius, every label set in the same monospace typeface,
ASCII glyphs instead of emoji, and blocky segmented gauges. The
section headers carry a left phosphor tick like a shell prompt.
"""

from app.gui.themes.base import Theme, ThemeColors, ThemeParts

_COLORS = ThemeColors(
    cpu="#33FF66",       # Phosphor
    gpu="#66FF99",       # Bright green
    memory="#00FF88",    # Mint
    network="#99FFCC",   # Pale green
    net_down="#33FFCC",  # Teal
    net_up="#FF6666",    # Alarm red
    disk="#FFFF33",      # Warn yellow
    temp_low="#33FF66",  # Green (cool)
    temp_mid="#FFFF33",  # Yellow (warm)
    temp_high="#FF3333", # Red (hot)
    bg_dark="#050505",
    bg_mid="#0A0A0A",
    bg_light="#101010",
    bg_hover="#181818",
    border="#33FF66",
    border_strong="#2EBF4F",
    border_soft="#1E8C3A",
    text_primary="#33FF66",
    text_secondary="#1FA04A",
    text_dim="#155C2C",
)

_FONT_UI = "SimHei"
_FONT_MONO = "Courier New"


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
    font-size: 12px;
    font-weight: bold;
    font-family: "{font_mono}", "Courier New", monospace;
}}

QLabel#titleIcon {{
    font-size: 13px;
    color: {c.border};
}}

QLabel#sectionHeader {{
    color: {c.text_primary};
    font-size: 12px;
    font-weight: bold;
    font-family: "{font_mono}", "Courier New", monospace;
    border-left: 3px solid {c.border};
    padding: 1px 0px 1px 5px;
}}

QLabel#metricLabel {{
    color: {c.text_secondary};
    font-size: 11px;
    font-family: "{font_mono}", "Courier New", monospace;
    padding: 0px 2px;
}}

QLabel#metricValue {{
    color: {c.text_primary};
    font-size: 11px;
    font-weight: bold;
    font-family: "{font_mono}", "Courier New", monospace;
    padding: 0px 2px;
}}

QLabel#metricValueSmall {{
    color: {c.text_secondary};
    font-size: 10px;
    font-family: "{font_mono}", "Courier New", monospace;
    padding: 0px 2px;
}}

QLabel#naLabel {{
    color: {c.text_dim};
    font-size: 10px;
    font-style: italic;
    font-family: "{font_mono}", "Courier New", monospace;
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
    font-family: "{font_mono}", "Courier New", monospace;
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
    font-family: "{font_mono}", "Courier New", monospace;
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
    font-family: "{font_mono}", "Courier New", monospace;
}}
"""


TERMINAL_THEME = Theme(
    name="terminal",
    display_name="Terminal (终端绿)",
    colors=_COLORS,
    font_ui=_FONT_UI,
    font_mono=_FONT_MONO,
    qss=_build_qss(_COLORS, _FONT_UI, _FONT_MONO),
    parts=ThemeParts(
        gauge_shape="segmented",
        title_icon=">",
        section_icons=("■", "▲", "●", "◆", "▬"),
    ),
)

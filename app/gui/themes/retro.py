"""Retro theme — cream paper, sepia ink, kai-serif headlines.

Design language: an old printed manual. Cream paper background, sepia
inks, kai-serif section titles, Courier numerals, dotted underlines
like typewritten documents, and stationery glyphs. Sharp-cornered
rect gauges read as printed bar charts.
"""

from app.gui.themes.base import Theme, ThemeColors, ThemeParts

_COLORS = ThemeColors(
    cpu="#B3541E",       # Burnt sienna
    gpu="#5B7A3A",       # Olive
    memory="#C9A227",    # Brass
    network="#3A5A78",   # Steel blue
    net_down="#4A7A5A",  # Forest
    net_up="#A03A2A",    # Brick
    disk="#7A5C3E",      # Leather
    temp_low="#5B7A3A",  # Olive (cool)
    temp_mid="#C9A227",  # Brass (warm)
    temp_high="#A03A2A", # Brick (hot)
    bg_dark="#F5EFDF",
    bg_mid="#FBF6EA",
    bg_light="#E8DFC8",
    bg_hover="#DED3B8",
    border="#C9B896",
    border_strong="#B3A077",
    border_soft="#9C8A5E",
    text_primary="#3E2F1E",
    text_secondary="#6B5740",
    text_dim="#94805F",
)

_FONT_UI = "Microsoft YaHei"
_FONT_MONO = "Courier New"


def _build_qss(c: ThemeColors, font_ui: str, font_mono: str) -> str:
    return f"""
QWidget#mainWindow {{
    background-color: {c.bg_dark};
    border: 1px solid {c.border_strong};
    border-radius: 2px;
}}

QWidget#titleBar {{
    background-color: {c.bg_mid};
    border-bottom: 2px solid {c.border_strong};
    padding: 4px 8px;
}}

QLabel#titleLabel {{
    color: {c.text_primary};
    font-size: 12px;
    font-weight: bold;
    font-family: "KaiTi", "{font_ui}", serif;
}}

QLabel#titleIcon {{ font-size: 13px; }}

QLabel#sectionHeader {{
    color: {c.text_primary};
    font-size: 12px;
    font-weight: bold;
    font-family: "KaiTi", "{font_ui}", serif;
    border-bottom: 1px dotted {c.border_strong};
    padding: 2px 0px 2px 0px;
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
    font-family: "{font_mono}", "Courier New", monospace;
    padding: 0px 2px;
}}

QLabel#metricValueSmall {{
    color: {c.text_secondary};
    font-size: 9px;
    font-family: "{font_mono}", "Courier New", monospace;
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
    border-top: 1px solid {c.border};
    padding: 2px 6px;
}}

QPushButton#toolbarBtn {{
    background: transparent;
    color: {c.text_secondary};
    border: 1px solid {c.border};
    border-radius: 2px;
    padding: 1px 6px;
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
    border-radius: 2px;
    padding: 4px;
    font-size: 11px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}

QMenu::item {{
    padding: 6px 24px 6px 12px;
    border-radius: 2px;
}}

QMenu::item:selected {{ background-color: {c.bg_hover}; }}

QMenu::separator {{
    height: 1px;
    background: {c.border};
    margin: 4px 8px;
}}

QToolTip {{
    background-color: {c.bg_mid};
    color: {c.text_primary};
    border: 1px solid {c.border_strong};
    border-radius: 2px;
    padding: 4px 8px;
    font-size: 10px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}
"""


RETRO_THEME = Theme(
    name="retro",
    display_name="Retro (纸面复古)",
    colors=_COLORS,
    font_ui=_FONT_UI,
    font_mono=_FONT_MONO,
    qss=_build_qss(_COLORS, _FONT_UI, _FONT_MONO),
    parts=ThemeParts(
        gauge_shape="rect",
        title_icon="✎",
        section_icons=("✎", "✍", "✑", "✉", "✦"),
    ),
)

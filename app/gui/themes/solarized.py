"""Solarized theme — scholarly paper, section-marked headers, thin rules.

Design language: a published technical paper. Solarized-light paper
background, deep ink type, an academic double rule under the title,
section headers marked with a left square like a margin note, flat
rect gauges, and precise geometric glyphs. No frills, just footnotes.
"""

from app.gui.themes.base import Theme, ThemeColors, ThemeParts

_COLORS = ThemeColors(
    cpu="#268BD2",       # Blue
    gpu="#859900",       # Green
    memory="#B58900",    # Yellow
    network="#6C71C4",   # Violet
    net_down="#2AA198",  # Cyan
    net_up="#DC322F",    # Red
    disk="#CB4B16",      # Orange
    temp_low="#859900",  # Green (cool)
    temp_mid="#B58900",  # Yellow (warm)
    temp_high="#DC322F", # Red (hot)
    bg_dark="#FDF6E3",
    bg_mid="#F5EDD8",
    bg_light="#E4DCC3",
    bg_hover="#DCD2B5",
    border="#D5C9A8",
    border_strong="#C0B491",
    border_soft="#A69B7C",
    text_primary="#586E75",
    text_secondary="#657B83",
    text_dim="#93A1A1",
)

_FONT_UI = "Microsoft YaHei"
_FONT_MONO = "Consolas"


def _build_qss(c: ThemeColors, font_ui: str, font_mono: str) -> str:
    return f"""
QWidget#mainWindow {{
    background-color: {c.bg_dark};
    border: 1px solid {c.border};
    border-radius: 2px;
}}

QWidget#titleBar {{
    background-color: {c.bg_mid};
    border-bottom: 2px double {c.border_strong};
    padding: 4px 8px;
}}

QLabel#titleLabel {{
    color: {c.text_primary};
    font-size: 11px;
    font-weight: bold;
    letter-spacing: 1px;
    font-family: "SimSun", "{font_ui}", serif;
}}

QLabel#titleIcon {{ font-size: 13px; color: {c.text_secondary}; }}

QLabel#sectionHeader {{
    color: {c.text_primary};
    font-size: 11px;
    font-weight: bold;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
    border-left: 3px solid {c.border_strong};
    padding: 1px 0px 1px 5px;
}}

QLabel#metricLabel {{
    color: {c.text_secondary};
    font-size: 9px;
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
    font-size: 9px;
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
    font-size: 9px;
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
    font-size: 10px;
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
    font-size: 9px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}
"""


SOLARIZED_THEME = Theme(
    name="solarized",
    display_name="Solarized (学术)",
    colors=_COLORS,
    font_ui=_FONT_UI,
    font_mono=_FONT_MONO,
    qss=_build_qss(_COLORS, _FONT_UI, _FONT_MONO),
    parts=ThemeParts(
        gauge_shape="rect",
        title_icon="§",
        section_icons=("◆", "▲", "●", "■", "✦"),
    ),
)

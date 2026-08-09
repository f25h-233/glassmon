"""Mono theme — grayscale minimalism, hairline type, roman numerals.

Design language: an instrument panel. Everything is graphite on
charcoal; no color anywhere except temperature urgency (dim→bright).
Thin type with wide tracking, roman-numeral section glyphs, and
trackless flat bars. The only ornament is a hairline rule under the
title.
"""

from app.gui.themes.base import Theme, ThemeColors, ThemeParts

_COLORS = ThemeColors(
    cpu="#CFCFD8",
    gpu="#B8B8C4",
    memory="#A0A0B0",
    network="#88889A",
    net_down="#B8B8C4",
    net_up="#88889A",
    disk="#CFCFD8",
    temp_low="#8A8A98",  # cool = dim
    temp_mid="#B8B8C4",  # warm = brighter
    temp_high="#EFEFEF", # hot = blazing white
    bg_dark="#101014",
    bg_mid="#16161C",
    bg_light="#1C1C24",
    bg_hover="#24242E",
    border="#262630",
    border_strong="#30303C",
    border_soft="#3A3A48",
    text_primary="#D8D8E0",
    text_secondary="#90909C",
    text_dim="#5A5A68",
)

_FONT_UI = "DengXian"
_FONT_MONO = "Consolas"


def _build_qss(c: ThemeColors, font_ui: str, font_mono: str) -> str:
    return f"""
QWidget#mainWindow {{
    background-color: {c.bg_dark};
    border: 1px solid {c.border};
    border-radius: 8px;
}}

QWidget#titleBar {{
    background-color: {c.bg_dark};
    border-bottom: 1px solid {c.border_strong};
    padding: 4px 10px;
}}

QLabel#titleLabel {{
    color: {c.text_primary};
    font-size: 10px;
    font-weight: 300;
    letter-spacing: 4px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}

QLabel#titleIcon {{
    font-size: 11px;
    color: {c.text_secondary};
}}

QLabel#sectionHeader {{
    color: {c.text_secondary};
    font-size: 10px;
    font-weight: 400;
    letter-spacing: 2px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
    padding: 2px 0px;
}}

QLabel#metricLabel {{
    color: {c.text_secondary};
    font-size: 9px;
    font-weight: 300;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
    padding: 0px 2px;
}}

QLabel#metricValue {{
    color: {c.text_primary};
    font-size: 10px;
    font-weight: 400;
    font-family: "{font_mono}", "Cascadia Code", monospace;
    padding: 0px 2px;
}}

QLabel#metricValueSmall {{
    color: {c.text_secondary};
    font-size: 8px;
    font-weight: 300;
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
    background-color: {c.bg_dark};
    border-top: 1px solid {c.border};
    padding: 2px 8px;
}}

QPushButton#toolbarBtn {{
    background: transparent;
    color: {c.text_secondary};
    border: none;
    border-radius: 2px;
    padding: 2px 6px;
    font-size: 9px;
    font-weight: 300;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}

QPushButton#toolbarBtn:hover {{
    background-color: {c.bg_hover};
    color: {c.text_primary};
}}

QScrollArea {{ background: transparent; border: none; }}

QScrollBar:vertical {{
    background: {c.bg_mid};
    width: 3px;
    border-radius: 1px;
    margin: 0;
}}

QScrollBar::handle:vertical {{
    background: {c.border_strong};
    border-radius: 1px;
    min-height: 20px;
}}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0px; }}

QMenu {{
    background-color: {c.bg_mid};
    color: {c.text_primary};
    border: 1px solid {c.border_strong};
    border-radius: 4px;
    padding: 4px;
    font-size: 10px;
    font-weight: 300;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}

QMenu::item {{
    padding: 6px 24px 6px 12px;
    border-radius: 2px;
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
    border: 1px solid {c.border_strong};
    border-radius: 2px;
    padding: 4px 8px;
    font-size: 9px;
    font-weight: 300;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}
"""


MONO_THEME = Theme(
    name="mono",
    display_name="Mono (灰阶极简)",
    colors=_COLORS,
    font_ui=_FONT_UI,
    font_mono=_FONT_MONO,
    qss=_build_qss(_COLORS, _FONT_UI, _FONT_MONO),
    parts=ThemeParts(
        gauge_shape="rect",
        gauge_track=False,
        title_icon="▬",
        section_icons=("Ⅰ", "Ⅱ", "Ⅲ", "Ⅳ", "Ⅴ"),
    ),
)

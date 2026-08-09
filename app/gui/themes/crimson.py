"""Crimson theme — blood red on charcoal black, thriller mood.

Design language: a horror film title card. Charcoal-black canvas with
a faint vertical blood gradient, every accent a shade of red, glowing
red filaments as gauges, playing-card glyphs, and a single bright-red
title hairline. Dark, urgent, alive.
"""

from app.gui.themes.base import Theme, ThemeColors, ThemeParts

_COLORS = ThemeColors(
    cpu="#FF6E6E",       # Bright blood
    gpu="#E53935",       # Crimson
    memory="#FF8A80",    # Pale red
    network="#D32F2F",   # Deep red
    net_down="#FF8A80",  # Light red
    net_up="#FF1744",    # Hot red
    disk="#FF7043",      # Ember
    temp_low="#FF8A80",  # Pale (cool)
    temp_mid="#FF5252",  # Red (warm)
    temp_high="#FF0000", # Pure fire (hot)
    bg_dark="#140A0A",
    bg_mid="#1C0E0E",
    bg_light="#241212",
    bg_hover="#2E1818",
    border="#3D1A1A",
    border_strong="#522424",
    border_soft="#6A3030",
    text_primary="#FFE3E3",
    text_secondary="#C08A8A",
    text_dim="#8F5E5E",
)

_FONT_UI = "Microsoft YaHei"
_FONT_MONO = "Consolas"


def _build_qss(c: ThemeColors, font_ui: str, font_mono: str) -> str:
    return f"""
QWidget#mainWindow {{
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                      stop:0 {c.bg_mid}, stop:1 {c.bg_dark});
    border: 1px solid {c.border};
    border-radius: 6px;
}}

QWidget#titleBar {{
    background-color: {c.bg_mid};
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
    border-bottom: 1px solid {c.border_strong};
    padding: 4px 8px;
}}

QLabel#titleLabel {{
    color: {c.cpu};
    font-size: 11px;
    font-weight: bold;
    letter-spacing: 2px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}

QLabel#titleIcon {{ font-size: 14px; color: {c.cpu}; }}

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
    background: {c.cpu};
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
    border: 1px solid {c.border_soft};
    border-radius: 4px;
    padding: 4px 8px;
    font-size: 10px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}
"""


CRIMSON_THEME = Theme(
    name="crimson",
    display_name="Crimson (血红)",
    colors=_COLORS,
    font_ui=_FONT_UI,
    font_mono=_FONT_MONO,
    qss=_build_qss(_COLORS, _FONT_UI, _FONT_MONO),
    parts=ThemeParts(
        gauge_shape="glow",
        gauge_track=True,
        title_icon="♥",
        section_icons=("♥", "♠", "♦", "♣", "★"),
    ),
)

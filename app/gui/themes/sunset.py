"""Sunset theme — dusk gradient, ember title bar, warm glass.

Design language: the whole window is a vertical sky gradient fading
from dusk violet to night; the title bar is the sunset itself, a
horizontal ember gradient. All metrics in warm dusk tones.
"""

from app.gui.themes.base import Theme, ThemeColors, ThemeParts

_COLORS = ThemeColors(
    cpu="#FF9E80",       # Peach
    gpu="#FFD180",       # Apricot
    memory="#FFB74D",    # Amber
    network="#F48FB1",   # Pink
    net_down="#80DEEA",  # Sky
    net_up="#FF8A65",    # Ember
    disk="#FFCC80",      # Sand
    temp_low="#A5D6A7",  # Green (cool)
    temp_mid="#FFD54F",  # Amber (warm)
    temp_high="#FF7043", # Red (hot)
    bg_dark="#241432",
    bg_mid="#2D1B3E",
    bg_light="#38224C",
    bg_hover="#432A5C",
    border="#4A2F63",
    border_strong="#5C3B7A",
    border_soft="#735090",
    text_primary="#FFEDE0",
    text_secondary="#C9A8B8",
    text_dim="#96768F",
)

_FONT_UI = "Microsoft YaHei"
_FONT_MONO = "Consolas"


def _build_qss(c: ThemeColors, font_ui: str, font_mono: str) -> str:
    return f"""
QWidget#mainWindow {{
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                      stop:0 #3A2050, stop:1 {c.bg_dark});
    border: 1px solid {c.border};
    border-radius: 14px;
}}

QWidget#titleBar {{
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                      stop:0 #E85D75, stop:1 #F5A623);
    border-top-left-radius: 14px;
    border-top-right-radius: 14px;
    padding: 4px 8px;
}}

QLabel#titleLabel {{
    color: #FFF8EF;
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
    border-bottom-left-radius: 14px;
    border-bottom-right-radius: 14px;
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
    border-radius: 6px;
    padding: 4px 8px;
    font-size: 10px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}
"""


SUNSET_THEME = Theme(
    name="sunset",
    display_name="Sunset (日落)",
    colors=_COLORS,
    font_ui=_FONT_UI,
    font_mono=_FONT_MONO,
    qss=_build_qss(_COLORS, _FONT_UI, _FONT_MONO),
)

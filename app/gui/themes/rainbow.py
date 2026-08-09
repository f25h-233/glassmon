"""Rainbow theme — spectral sections, prism gradient title bar.

Design language: a pride flag in a dark sky. The title bar is a full
red-to-violet prism gradient; every section wears its own spectrum
band; the window fades from violet dusk to deep night. Loud, festive,
unmistakable.
"""

from app.gui.themes.base import Theme, ThemeColors, ThemeParts

_COLORS = ThemeColors(
    cpu="#FF5252",       # Red
    gpu="#FFA726",       # Orange
    memory="#FFD740",    # Yellow
    network="#69F0AE",   # Green
    net_down="#40C4FF",  # Cyan
    net_up="#FF4081",    # Pink
    disk="#B388FF",      # Violet
    temp_low="#69F0AE",  # Green (cool)
    temp_mid="#FFD740",  # Yellow (warm)
    temp_high="#FF5252", # Red (hot)
    bg_dark="#141428",
    bg_mid="#1B1B33",
    bg_light="#23233F",
    bg_hover="#2C2C4D",
    border="#333358",
    border_strong="#434370",
    border_soft="#54548A",
    text_primary="#E8E8FF",
    text_secondary="#A0A0C8",
    text_dim="#70708F",
)

_FONT_UI = "Microsoft YaHei"
_FONT_MONO = "Consolas"


def _build_qss(c: ThemeColors, font_ui: str, font_mono: str) -> str:
    return f"""
QWidget#mainWindow {{
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                      stop:0 #1B1238, stop:1 {c.bg_dark});
    border: 1px solid {c.border};
    border-radius: 12px;
}}

QWidget#titleBar {{
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                      stop:0 #FF5252, stop:0.2 #FFA726,
                                      stop:0.4 #FFD740, stop:0.6 #69F0AE,
                                      stop:0.8 #40C4FF, stop:1 #B388FF);
    border-top-left-radius: 12px;
    border-top-right-radius: 12px;
    padding: 4px 8px;
}}

QLabel#titleLabel {{
    color: #FFFFFF;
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
    border-bottom-left-radius: 12px;
    border-bottom-right-radius: 12px;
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
    background: {c.memory};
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
    border-radius: 6px;
    padding: 4px 8px;
    font-size: 10px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}
"""


RAINBOW_THEME = Theme(
    name="rainbow",
    display_name="Rainbow (彩虹)",
    colors=_COLORS,
    font_ui=_FONT_UI,
    font_mono=_FONT_MONO,
    qss=_build_qss(_COLORS, _FONT_UI, _FONT_MONO),
)

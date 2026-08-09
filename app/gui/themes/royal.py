"""Royal theme — black velvet, gold rules, song-serif headline.

Design language: a luxury invitation card. Near-black velvet with a
faint vertical sheen, song-serif (SimSun) headline with wide tracking,
gold hairlines above the toolbar and below the title, diamond glyphs,
and flat gold bars on a dark track.
"""

from app.gui.themes.base import Theme, ThemeColors, ThemeParts

_COLORS = ThemeColors(
    cpu="#D4AF37",       # Gold
    gpu="#C9A227",       # Old gold
    memory="#E8C766",    # Champagne
    network="#B8952E",   # Dark gold
    net_down="#9E8C5E",  # Bronze
    net_up="#C9A227",    # Gold
    disk="#D4AF37",      # Gold
    temp_low="#C9A227",  # Gold (cool)
    temp_mid="#E8C766",  # Champagne (warm)
    temp_high="#FF6B57", # Cinnabar (hot)
    bg_dark="#0B0B0D",
    bg_mid="#111114",
    bg_light="#17171C",
    bg_hover="#1F1F26",
    border="#2A2A33",
    border_strong="#3A3A46",
    border_soft="#4A4A58",
    text_primary="#EFE6C8",
    text_secondary="#A89B72",
    text_dim="#6E6448",
)

_FONT_UI = "Microsoft YaHei"
_FONT_MONO = "Consolas"


def _build_qss(c: ThemeColors, font_ui: str, font_mono: str) -> str:
    return f"""
QWidget#mainWindow {{
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                      stop:0 #131318, stop:1 {c.bg_dark});
    border: 1px solid {c.border_strong};
    border-radius: 2px;
}}

QWidget#titleBar {{
    background-color: {c.bg_dark};
    border-bottom: 1px solid {c.cpu};
    padding: 5px 10px;
}}

QLabel#titleLabel {{
    color: {c.text_primary};
    font-size: 12px;
    font-weight: bold;
    letter-spacing: 4px;
    font-family: "SimSun", "{font_ui}", serif;
}}

QLabel#titleIcon {{ font-size: 13px; color: {c.cpu}; }}

QLabel#sectionHeader {{
    color: {c.cpu};
    font-size: 11px;
    font-weight: bold;
    letter-spacing: 2px;
    font-family: "SimSun", "{font_ui}", serif;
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
    background-color: {c.bg_dark};
    border-top: 1px solid {c.cpu};
    padding: 3px 8px;
}}

QPushButton#toolbarBtn {{
    background: transparent;
    color: {c.text_secondary};
    border: none;
    border-radius: 2px;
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
    border: 1px solid {c.cpu};
    border-radius: 2px;
    padding: 4px;
    font-size: 11px;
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
    color: {c.text_primary};
    border: 1px solid {c.cpu};
    border-radius: 2px;
    padding: 4px 8px;
    font-size: 10px;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}
"""


ROYAL_THEME = Theme(
    name="royal",
    display_name="Royal (黑金)",
    colors=_COLORS,
    font_ui=_FONT_UI,
    font_mono=_FONT_MONO,
    qss=_build_qss(_COLORS, _FONT_UI, _FONT_MONO),
    parts=ThemeParts(
        gauge_shape="rect",
        title_icon="❖",
        section_icons=("✦", "❖", "◆", "✧", "❂"),
    ),
)

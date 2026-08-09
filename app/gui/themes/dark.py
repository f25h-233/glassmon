"""Dark theme — the original GlassMon design, now as the default theme."""

from app.gui.themes.base import Theme, ThemeColors

# ── Color Palette ─────────────────────────────────────────────

_DARK_COLORS = ThemeColors(
    cpu="#00BCD4",       # Cyan
    gpu="#4CAF50",       # Green
    memory="#FFC107",    # Amber
    network="#9C27B0",   # Purple
    net_down="#42A5F5",  # Blue
    net_up="#EF5350",    # Red
    disk="#FF7043",      # Orange
    temp_low="#4CAF50",  # Green (cool)
    temp_mid="#FFC107",  # Amber (warm)
    temp_high="#F44336", # Red (hot)
    bg_dark="#1A1A24",
    bg_mid="#22222E",
    bg_light="#2A2A38",
    bg_hover="#32324A",
    border="#333355",
    border_strong="#444466",
    border_soft="#555577",
    text_primary="#E0E0E0",
    text_secondary="#9999AA",
    text_dim="#666688",
)

_FONT_UI = "Microsoft YaHei"
_FONT_MONO = "Consolas"


def _build_qss(c: ThemeColors, font_ui: str, font_mono: str) -> str:
    """Build the full dark-theme stylesheet from the palette."""
    return f"""
/* ── Main Window ──────────────────────────────── */
QWidget#mainWindow {{
    background-color: {c.bg_dark};
    border: 1px solid {c.border};
    border-radius: 10px;
}}

/* ── Title Bar ────────────────────────────────── */
QWidget#titleBar {{
    background-color: {c.bg_mid};
    border-top-left-radius: 10px;
    border-top-right-radius: 10px;
    padding: 4px 8px;
}}

QLabel#titleLabel {{
    color: {c.text_primary};
    font-size: 11px;
    font-weight: bold;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
}}

QLabel#titleIcon {{
    font-size: 14px;
}}

/* ── Section Headers ──────────────────────────── */
QLabel#sectionHeader {{
    color: {c.text_secondary};
    font-size: 11px;
    font-weight: bold;
    font-family: "{font_ui}", "Segoe UI", sans-serif;
    padding: 2px 0px;
}}

/* ── Metric Labels ────────────────────────────── */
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

/* ── Toolbar ──────────────────────────────────── */
QWidget#toolbar {{
    background-color: {c.bg_mid};
    border-bottom-left-radius: 10px;
    border-bottom-right-radius: 10px;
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

/* ── Scroll Area ──────────────────────────────── */
QScrollArea {{
    background: transparent;
    border: none;
}}

QScrollBar:vertical {{
    background: {c.bg_mid};
    width: 4px;
    border-radius: 2px;
    margin: 0;
}}

QScrollBar::handle:vertical {{
    background: {c.border_strong};
    border-radius: 2px;
    min-height: 20px;
}}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
    height: 0px;
}}

/* ── Context Menu ─────────────────────────────── */
QMenu {{
    background-color: {c.bg_mid};
    color: {c.text_primary};
    border: 1px solid {c.border_strong};
    border-radius: 6px;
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
}}

QMenu::separator {{
    height: 1px;
    background: {c.border_strong};
    margin: 4px 8px;
}}

/* ── Tooltip ──────────────────────────────────── */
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


DARK_THEME = Theme(
    name="dark",
    display_name="Dark (默认)",
    colors=_DARK_COLORS,
    font_ui=_FONT_UI,
    font_mono=_FONT_MONO,
    qss=_build_qss(_DARK_COLORS, _FONT_UI, _FONT_MONO),
)

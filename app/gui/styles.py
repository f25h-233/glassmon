"""Dark theme QSS stylesheet and color constants for the monitoring widget."""

# ── Color Palette ─────────────────────────────────────────────

# Section accent colors
COLOR_CPU = "#00BCD4"       # Cyan
COLOR_GPU = "#4CAF50"       # Green
COLOR_MEMORY = "#FFC107"    # Amber
COLOR_NETWORK = "#9C27B0"   # Purple
COLOR_NET_DOWN = "#42A5F5"  # Blue
COLOR_NET_UP = "#EF5350"    # Red
COLOR_DISK = "#FF7043"      # Orange
COLOR_TEMP_LOW = "#4CAF50"  # Green (cool)
COLOR_TEMP_MID = "#FFC107"  # Amber (warm)
COLOR_TEMP_HIGH = "#F44336" # Red (hot)

# Background colors
BG_DARK = "#1A1A24"
BG_MID = "#22222E"
BG_LIGHT = "#2A2A38"
BG_HOVER = "#32324A"

# Text colors
TEXT_PRIMARY = "#E0E0E0"
TEXT_SECONDARY = "#9999AA"
TEXT_DIM = "#666688"

# ── QSS Stylesheet ────────────────────────────────────────────

QSS_STYLESHEET = f"""
/* ── Main Window ──────────────────────────────── */
QWidget#mainWindow {{
    background-color: {BG_DARK};
    border: 1px solid #333355;
    border-radius: 10px;
}}

/* ── Title Bar ────────────────────────────────── */
QWidget#titleBar {{
    background-color: {BG_MID};
    border-top-left-radius: 10px;
    border-top-right-radius: 10px;
    padding: 4px 8px;
}}

QLabel#titleLabel {{
    color: {TEXT_PRIMARY};
    font-size: 11px;
    font-weight: bold;
    font-family: "Microsoft YaHei", "Segoe UI", sans-serif;
}}

QLabel#titleIcon {{
    font-size: 14px;
}}

/* ── Section Headers ──────────────────────────── */
QLabel#sectionHeader {{
    color: {TEXT_SECONDARY};
    font-size: 11px;
    font-weight: bold;
    font-family: "Microsoft YaHei", "Segoe UI", sans-serif;
    padding: 2px 0px;
}}

/* ── Metric Labels ────────────────────────────── */
QLabel#metricLabel {{
    color: {TEXT_SECONDARY};
    font-size: 10px;
    font-family: "Microsoft YaHei", "Segoe UI", sans-serif;
    padding: 0px 2px;
}}

QLabel#metricValue {{
    color: {TEXT_PRIMARY};
    font-size: 10px;
    font-weight: bold;
    font-family: "Consolas", "Cascadia Code", monospace;
    padding: 0px 2px;
}}

QLabel#metricValueSmall {{
    color: {TEXT_SECONDARY};
    font-size: 9px;
    font-family: "Consolas", "Cascadia Code", monospace;
    padding: 0px 2px;
}}

QLabel#naLabel {{
    color: {TEXT_DIM};
    font-size: 10px;
    font-style: italic;
    font-family: "Microsoft YaHei", "Segoe UI", sans-serif;
}}

/* ── Toolbar ──────────────────────────────────── */
QWidget#toolbar {{
    background-color: {BG_MID};
    border-bottom-left-radius: 10px;
    border-bottom-right-radius: 10px;
    padding: 2px 6px;
}}

QPushButton#toolbarBtn {{
    background: transparent;
    color: {TEXT_SECONDARY};
    border: none;
    border-radius: 4px;
    padding: 2px 6px;
    font-size: 10px;
    font-family: "Microsoft YaHei", "Segoe UI", sans-serif;
}}

QPushButton#toolbarBtn:hover {{
    background-color: {BG_HOVER};
    color: {TEXT_PRIMARY};
}}

/* ── Scroll Area ──────────────────────────────── */
QScrollArea {{
    background: transparent;
    border: none;
}}

QScrollBar:vertical {{
    background: {BG_MID};
    width: 4px;
    border-radius: 2px;
    margin: 0;
}}

QScrollBar::handle:vertical {{
    background: #444466;
    border-radius: 2px;
    min-height: 20px;
}}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
    height: 0px;
}}

/* ── Context Menu ─────────────────────────────── */
QMenu {{
    background-color: {BG_MID};
    color: {TEXT_PRIMARY};
    border: 1px solid #444466;
    border-radius: 6px;
    padding: 4px;
    font-size: 11px;
    font-family: "Microsoft YaHei", "Segoe UI", sans-serif;
}}

QMenu::item {{
    padding: 6px 24px 6px 12px;
    border-radius: 4px;
}}

QMenu::item:selected {{
    background-color: {BG_HOVER};
}}

QMenu::separator {{
    height: 1px;
    background: #444466;
    margin: 4px 8px;
}}

/* ── Tooltip ──────────────────────────────────── */
QToolTip {{
    background-color: {BG_MID};
    color: {TEXT_PRIMARY};
    border: 1px solid #555577;
    border-radius: 4px;
    padding: 4px 8px;
    font-size: 10px;
    font-family: "Microsoft YaHei", "Segoe UI", sans-serif;
}}
"""

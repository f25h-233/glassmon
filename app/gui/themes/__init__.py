"""Theme registry and active-theme access.

Adding a new theme: create ``themes/xxx.py`` defining a ``Theme`` instance
with its own QSS template, then register it in ``REGISTRY`` below. The
context-menu Theme switcher and the widgets pick it up automatically —
no other code changes needed.
"""
import logging

from PySide6.QtWidgets import QWidget

from app.gui.themes.base import Theme, ThemeColors
from app.gui.themes.dark import DARK_THEME
from app.gui.themes.light import LIGHT_THEME
from app.gui.themes.oled import OLED_THEME
from app.gui.themes.sunset import SUNSET_THEME
from app.gui.themes.ocean import OCEAN_THEME
from app.gui.themes.forest import FOREST_THEME
from app.gui.themes.terminal import TERMINAL_THEME
from app.gui.themes.amber import AMBER_THEME
from app.gui.themes.retro import RETRO_THEME
from app.gui.themes.candy import CANDY_THEME
from app.gui.themes.mono import MONO_THEME
from app.gui.themes.royal import ROYAL_THEME
from app.gui.themes.ice import ICE_THEME
from app.gui.themes.sakura import SAKURA_THEME
from app.gui.themes.coffee import COFFEE_THEME
from app.gui.themes.nord import NORD_THEME
from app.gui.themes.gruvbox import GRUVBOX_THEME
from app.gui.themes.solarized import SOLARIZED_THEME
from app.gui.themes.rainbow import RAINBOW_THEME
from app.gui.themes.cyber import CYBER_THEME
from app.gui.themes.crimson import CRIMSON_THEME

logger = logging.getLogger(__name__)

# ── Registry ─────────────────────────────────────────────────
# Extension point for new themes: add "name" -> Theme here.
REGISTRY: dict[str, Theme] = {
    "dark": DARK_THEME,
    "light": LIGHT_THEME,
    "oled": OLED_THEME,
    "sunset": SUNSET_THEME,
    "ocean": OCEAN_THEME,
    "forest": FOREST_THEME,
    "terminal": TERMINAL_THEME,
    "amber": AMBER_THEME,
    "retro": RETRO_THEME,
    "candy": CANDY_THEME,
    "mono": MONO_THEME,
    "royal": ROYAL_THEME,
    "ice": ICE_THEME,
    "sakura": SAKURA_THEME,
    "coffee": COFFEE_THEME,
    "nord": NORD_THEME,
    "gruvbox": GRUVBOX_THEME,
    "solarized": SOLARIZED_THEME,
    "rainbow": RAINBOW_THEME,
    "cyber": CYBER_THEME,
    "crimson": CRIMSON_THEME,
}

DEFAULT_THEME_NAME = "dark"

# Active theme; defaults to the dark theme so widgets are safe even
# before set_active() is called (e.g. offscreen tests).
_active: Theme = REGISTRY[DEFAULT_THEME_NAME]

__all__ = ["Theme", "ThemeColors", "REGISTRY", "available", "get_theme",
           "set_active", "active_theme", "refresh_style"]


def available() -> list[Theme]:
    """All registered themes, for the switcher menu."""
    return list(REGISTRY.values())


def get_theme(name: str) -> Theme:
    """Look up a theme by registry key; unknown names fall back to default."""
    theme = REGISTRY.get(name)
    if theme is None:
        logger.warning("Unknown theme '%s', falling back to '%s'",
                       name, DEFAULT_THEME_NAME)
        return REGISTRY[DEFAULT_THEME_NAME]
    return theme


def set_active(name: str) -> Theme:
    """Set the active theme by registry key and return it."""
    global _active
    _active = get_theme(name)
    return _active


def active_theme() -> Theme:
    """The currently active theme (never None)."""
    return _active


def refresh_style(widget: QWidget) -> None:
    """Force style re-evaluation after a QSS change.

    Unpolish/polish every descendant so selector-driven styles update
    immediately, then schedule repaint.
    """
    for w in [widget, *widget.findChildren(QWidget)]:
        w.style().unpolish(w)
        w.style().polish(w)
        w.update()

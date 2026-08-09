"""Theme data model: colors, fonts, and stylesheet bundled as one unit."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ThemeColors:
    """Full color palette for one theme.

    Add new design colors here (with a dark-theme default) when needed;
    every slot is referenced by the theme's QSS template and by widgets
    reading ``active_theme().colors`` at paint time.
    """

    # Section accent colors
    cpu: str = "#00BCD4"       # Cyan
    gpu: str = "#4CAF50"       # Green
    memory: str = "#FFC107"    # Amber
    network: str = "#9C27B0"   # Purple
    net_down: str = "#42A5F5"  # Blue
    net_up: str = "#EF5350"    # Red
    disk: str = "#FF7043"      # Orange
    temp_low: str = "#4CAF50"  # Green (cool)
    temp_mid: str = "#FFC107"  # Amber (warm)
    temp_high: str = "#F44336" # Red (hot)

    # Background colors
    bg_dark: str = "#1A1A24"
    bg_mid: str = "#22222E"
    bg_light: str = "#2A2A38"
    bg_hover: str = "#32324A"

    # Border colors (window frame / strong lines / tooltip)
    border: str = "#333355"
    border_strong: str = "#444466"
    border_soft: str = "#555577"

    # Text colors
    text_primary: str = "#E0E0E0"
    text_secondary: str = "#9999AA"
    text_dim: str = "#666688"


@dataclass(frozen=True)
class ThemeParts:
    """Art direction for custom-painted widgets (things QSS can't reach).

    Every theme hand-tunes these; a theme is a design system, not a recolor.

    gauge_shape:  pill (rounded gradient capsule) | rect (sharp flat)
                  | segmented (blocky chunks) | glow (slim + halo)
                  | none (text only, no bar)
    gauge_track:  paint the background track
    gauge_text:   center | right | none  — value text on the bar
    title_icon:   glyph shown left of the title
    section_icons: glyphs for (cpu, gpu, memory, network, disk)
    """

    gauge_shape: str = "pill"
    gauge_track: bool = True
    gauge_text: str = "center"
    title_icon: str = "📊"
    section_icons: tuple[str, str, str, str, str] = ("🔥", "🎮", "💾", "🌐", "💿")


@dataclass(frozen=True)
class Theme:
    """One UI design: palette + fonts + parts + full QSS stylesheet.

    ``name`` is the registry key (persisted in config); ``display_name``
    is shown in the context menu. ``qss`` is prebuilt at module load by
    the theme module's own hand-written template function — every theme
    owns its stylesheet, no shared template.
    """

    name: str
    display_name: str
    colors: ThemeColors
    font_ui: str            # primary UI font family (CJK-aware)
    font_mono: str          # primary monospace font family
    qss: str                # complete stylesheet for the whole widget tree
    parts: ThemeParts = ThemeParts()

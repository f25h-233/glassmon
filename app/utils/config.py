"""Configuration management with JSON persistence."""
import json
import os
import logging
from dataclasses import dataclass, field, asdict
from typing import Optional

logger = logging.getLogger(__name__)

CONFIG_DIR = os.path.join(os.environ.get("APPDATA", ""), "SystemMonitor")
CONFIG_PATH = os.path.join(CONFIG_DIR, "config.json")

# Built-in default path (bundled with app)
DEFAULT_CONFIG_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "config.json")


@dataclass
class WindowConfig:
    opacity: float = 0.88
    position_x: Optional[int] = None
    position_y: Optional[int] = None
    width: int = 320
    collapsed_sections: list[str] = field(default_factory=list)


@dataclass
class MonitorConfig:
    cpu_poll_interval: float = 1.0
    gpu_poll_interval: float = 1.0
    memory_poll_interval: float = 2.0
    network_poll_interval: float = 1.0
    temp_poll_interval: float = 3.0
    disk_poll_interval: float = 10.0
    per_process_network_interval: int = 3


@dataclass
class DisplayConfig:
    show_per_process_network: bool = True
    per_process_top_n: int = 5
    temperature_unit: str = "celsius"


@dataclass
class StartupConfig:
    auto_start: bool = False
    start_minimized: bool = True


@dataclass
class AppearanceConfig:
    theme: str = "dark"


@dataclass
class AppConfig:
    window: WindowConfig = field(default_factory=WindowConfig)
    monitor: MonitorConfig = field(default_factory=MonitorConfig)
    display: DisplayConfig = field(default_factory=DisplayConfig)
    startup: StartupConfig = field(default_factory=StartupConfig)
    appearance: AppearanceConfig = field(default_factory=AppearanceConfig)


class ConfigManager:
    """Singleton configuration manager with JSON persistence."""

    _instance: Optional["ConfigManager"] = None

    def __new__(cls) -> "ConfigManager":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._loaded = False
        return cls._instance

    def __init__(self) -> None:
        if self._loaded:
            return
        self._loaded = True
        self.config = AppConfig()
        self._load()

    def _load_defaults(self) -> None:
        """Load defaults from bundled config.json if available."""
        try:
            norm_path = os.path.normpath(os.path.abspath(DEFAULT_CONFIG_PATH))
            if os.path.exists(norm_path):
                with open(norm_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                self.config = self._parse_config(data)
        except Exception as e:
            logger.debug(f"Failed to load default config: {e}")

    def _parse_config(self, data: dict) -> AppConfig:
        """Parse config dict into AppConfig dataclass."""
        window_data = data.get("window", {})
        monitor_data = data.get("monitor", {})
        display_data = data.get("display", {})
        startup_data = data.get("startup", {})
        appearance_data = data.get("appearance", {})

        return AppConfig(
            window=WindowConfig(
                opacity=window_data.get("opacity", 0.88),
                position_x=window_data.get("position_x"),
                position_y=window_data.get("position_y"),
                width=window_data.get("width", 320),
                collapsed_sections=window_data.get("collapsed_sections", []),
            ),
            monitor=MonitorConfig(
                cpu_poll_interval=monitor_data.get("cpu_poll_interval", 1.0),
                gpu_poll_interval=monitor_data.get("gpu_poll_interval", 1.0),
                memory_poll_interval=monitor_data.get("memory_poll_interval", 2.0),
                network_poll_interval=monitor_data.get("network_poll_interval", 1.0),
                temp_poll_interval=monitor_data.get("temp_poll_interval", 3.0),
                disk_poll_interval=monitor_data.get("disk_poll_interval", 10.0),
                per_process_network_interval=monitor_data.get("per_process_network_interval", 3),
            ),
            display=DisplayConfig(
                show_per_process_network=display_data.get("show_per_process_network", True),
                per_process_top_n=display_data.get("per_process_top_n", 5),
                temperature_unit=display_data.get("temperature_unit", "celsius"),
            ),
            startup=StartupConfig(
                auto_start=startup_data.get("auto_start", False),
                start_minimized=startup_data.get("start_minimized", True),
            ),
            appearance=AppearanceConfig(
                theme=appearance_data.get("theme", "dark"),
            ),
        )

    def _load(self) -> None:
        """Load config from user's AppData, falling back to defaults."""
        if os.path.exists(CONFIG_PATH):
            try:
                with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                    data = json.load(f)
                self.config = self._parse_config(data)
                logger.info(f"Loaded config from {CONFIG_PATH}")
                return
            except Exception as e:
                logger.warning(f"Config load failed, using defaults: {e}")

        # Load from bundled defaults
        self._load_defaults()

    def save(self) -> None:
        """Persist current config to user's AppData."""
        try:
            os.makedirs(CONFIG_DIR, exist_ok=True)
            data = {
                "window": asdict(self.config.window),
                "monitor": asdict(self.config.monitor),
                "display": asdict(self.config.display),
                "startup": asdict(self.config.startup),
                "appearance": asdict(self.config.appearance),
            }
            with open(CONFIG_PATH, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            logger.info(f"Config saved to {CONFIG_PATH}")
        except Exception as e:
            logger.error(f"Failed to save config: {e}")

    def get(self) -> AppConfig:
        return self.config

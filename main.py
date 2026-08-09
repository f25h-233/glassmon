#!/usr/bin/env python3
"""System Performance Monitor — Semi-transparent always-on-top floating widget.

Monitors CPU, GPU, memory, disk, and network in real time.
Runs in the system tray. Supports Windows auto-start.

Usage:
    python main.py                Normal launch
    python main.py --minimized    Start minimized to tray
"""
import sys
import os
import logging

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt

from app.monitors.base import DataStore
from app.monitors.collector import CollectorOrchestrator
from app.utils.config import ConfigManager, CONFIG_DIR
from app.utils.startup import set_auto_start, is_auto_start_enabled
from app.gui.main_window import MonitorWindow
from app.gui.tray import TrayManager


def setup_logging() -> logging.Logger:
    """Configure file + console logging."""
    log_dir = os.path.join(CONFIG_DIR, "logs")
    os.makedirs(log_dir, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        handlers=[
            logging.FileHandler(
                os.path.join(log_dir, "monitor.log"), encoding="utf-8"
            ),
            logging.StreamHandler(),
        ],
    )
    return logging.getLogger(__name__)


def main() -> int:
    logger = setup_logging()
    logger.info("System Monitor starting...")

    # High-DPI support
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)  # Keep alive in tray
    app.setApplicationName("SystemMonitor")

    # Load configuration
    config = ConfigManager().get()
    logger.info("Configuration loaded")

    # Initialize data store and collectors
    store = DataStore()
    orchestrator = CollectorOrchestrator(store, config.monitor)
    orchestrator.start()
    logger.info("Data collectors started")

    # Create main window
    window = MonitorWindow(store, config.window, config.appearance.theme)

    # Create system tray
    tray = TrayManager(window)
    logger.info("System tray initialized")

    # Apply auto-start setting
    if config.startup.auto_start and not is_auto_start_enabled():
        set_auto_start(True)

    # Show window (or start minimized)
    if "--minimized" in sys.argv or config.startup.start_minimized:
        window.hide()
        logger.info("Started minimized to tray")
    else:
        window.show()
        logger.info("Window shown")

    exit_code = app.exec()

    # Cleanup on exit
    orchestrator.stop()
    window._save_window_state()
    logger.info("System Monitor exited")
    return exit_code


if __name__ == "__main__":
    sys.exit(main())

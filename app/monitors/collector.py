"""Collector orchestrator: manages lifecycle of all monitor threads."""
import logging
from threading import Thread

from app.monitors.base import DataStore
from app.monitors.cpu import CPUCollector
from app.monitors.gpu import GPUCollector
from app.monitors.memory import MemoryCollector
from app.monitors.network import NetworkCollector
from app.monitors.disk import DiskCollector
from app.utils.config import MonitorConfig

logger = logging.getLogger(__name__)


class CollectorOrchestrator:
    """Manages all data collector threads."""

    def __init__(self, store: DataStore, config: MonitorConfig) -> None:
        self.store = store
        self.config = config
        self._collectors: list = []
        self._threads: list[Thread] = []

    def start(self) -> None:
        """Create and start all collector threads."""
        self._collectors = [
            CPUCollector(self.store, interval=self.config.cpu_poll_interval),
            GPUCollector(self.store, interval=self.config.gpu_poll_interval),
            MemoryCollector(self.store, interval=self.config.memory_poll_interval),
            NetworkCollector(
                self.store,
                interval=self.config.network_poll_interval,
                per_process_interval=self.config.per_process_network_interval,
            ),
            DiskCollector(self.store, interval=self.config.disk_poll_interval),
        ]

        for collector in self._collectors:
            t = collector.start()
            self._threads.append(t)
            logger.info(f"Started {collector.__class__.__name__} (interval={collector.interval}s)")

    def stop(self) -> None:
        """Stop all collectors and wait for threads."""
        for collector in self._collectors:
            collector.stop()
        for t in self._threads:
            t.join(timeout=2.0)
        logger.info("All collectors stopped")

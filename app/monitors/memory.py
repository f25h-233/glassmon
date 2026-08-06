"""Memory (RAM) usage collector."""
import psutil
from app.monitors.base import BaseCollector, DataStore, MemorySnapshot


class MemoryCollector(BaseCollector):
    name = "memory"

    def __init__(self, store: DataStore, interval: float = 2.0) -> None:
        super().__init__(store, interval)

    def collect(self) -> None:
        mem = psutil.virtual_memory()
        self.store.update_memory(MemorySnapshot(
            usage_percent=mem.percent,
            used_gb=mem.used / (1024 ** 3),
            total_gb=mem.total / (1024 ** 3),
            available_gb=mem.available / (1024 ** 3),
        ))

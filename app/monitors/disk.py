"""Disk usage and temperature collector."""
import time
import logging
import psutil
from app.monitors.base import BaseCollector, DataStore, DiskInfo
from app.utils.temp_sensors import get_disk_temperature

logger = logging.getLogger(__name__)


class DiskCollector(BaseCollector):
    name = "disk"

    def __init__(self, store: DataStore, interval: float = 10.0) -> None:
        super().__init__(store, interval)
        self._temp_cache: dict[str, float | None] = {}
        self._last_temp_poll = 0.0

    def collect(self) -> None:
        now = time.monotonic()
        disks: list[DiskInfo] = []

        for part in psutil.disk_partitions():
            # Skip optical drives, removable without media, etc.
            if "cdrom" in part.opts.lower():
                continue
            try:
                usage = psutil.disk_usage(part.mountpoint)
            except (PermissionError, OSError):
                continue

            device = part.device  # e.g. "C:" or "C:\"
            mount = part.mountpoint

            # Poll disk temperature every 30 seconds
            temp = self._temp_cache.get(device)
            if now - self._last_temp_poll > 30.0 or device not in self._temp_cache:
                try:
                    temp = get_disk_temperature(device)
                    self._temp_cache[device] = temp
                except Exception:
                    pass

            disks.append(DiskInfo(
                device=device.rstrip("\\"),
                mountpoint=mount,
                usage_percent=usage.percent,
                used_gb=usage.used / (1024 ** 3),
                total_gb=usage.total / (1024 ** 3),
                temperature=temp,
            ))

        if now - self._last_temp_poll > 30.0:
            self._last_temp_poll = now

        self.store.update_disks(disks)

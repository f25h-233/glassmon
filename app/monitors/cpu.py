"""CPU usage and temperature collector."""
import psutil
from app.monitors.base import BaseCollector, DataStore, CPUSnapshot
from app.utils.temp_sensors import get_cpu_temperature


class CPUCollector(BaseCollector):
    name = "cpu"

    def __init__(self, store: DataStore, interval: float = 1.0) -> None:
        super().__init__(store, interval)

    def setup(self) -> None:
        """Prime psutil's CPU percent counters for both overall and per-core."""
        # Call both to initialise internal state; discard the result
        psutil.cpu_percent(interval=0.1)
        psutil.cpu_percent(interval=0.1, percpu=True)

    def collect(self) -> None:
        # Get per-core percentages first (since percpu and overall share internal
        # state in psutil, calling percpu first gives us consistent data)
        per_core = psutil.cpu_percent(interval=None, percpu=True)
        usage = psutil.cpu_percent(interval=None)
        # Use average of per-core as overall if psutil returns 0 for the overall call
        if usage == 0.0 and per_core:
            usage = sum(per_core) / len(per_core)
        temp, source = get_cpu_temperature()

        self.store.update_cpu(CPUSnapshot(
            usage_percent=usage,
            temperature=temp,
            temperature_source=source,
            per_core=per_core,
        ))

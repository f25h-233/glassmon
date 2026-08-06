"""Base monitor infrastructure: data snapshots, thread-safe store, abstract collector."""
import threading
import copy
import logging
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Optional
from threading import Thread, Event, RLock

logger = logging.getLogger(__name__)


# ── Data Snapshots ────────────────────────────────────────────

@dataclass
class CPUSnapshot:
    usage_percent: float = 0.0
    temperature: Optional[float] = None
    temperature_source: str = "N/A"
    per_core: list[float] = field(default_factory=list)


@dataclass
class GPUSnapshot:
    name: str = "N/A"
    usage_percent: float = 0.0
    temperature: Optional[float] = None
    vram_used_mb: float = 0.0
    vram_total_mb: float = 0.0
    available: bool = False


@dataclass
class MemorySnapshot:
    usage_percent: float = 0.0
    used_gb: float = 0.0
    total_gb: float = 0.0
    available_gb: float = 0.0


@dataclass
class ProcessNetEntry:
    pid: int = 0
    name: str = ""
    down_bps: float = 0.0
    up_bps: float = 0.0
    connections: int = 0


@dataclass
class NetworkSnapshot:
    total_down_bps: float = 0.0
    total_up_bps: float = 0.0
    processes: list[ProcessNetEntry] = field(default_factory=list)


@dataclass
class DiskInfo:
    device: str = ""
    mountpoint: str = ""
    usage_percent: float = 0.0
    used_gb: float = 0.0
    total_gb: float = 0.0
    temperature: Optional[float] = None


@dataclass
class SystemSnapshot:
    cpu: CPUSnapshot = field(default_factory=CPUSnapshot)
    gpu: GPUSnapshot = field(default_factory=GPUSnapshot)
    memory: MemorySnapshot = field(default_factory=MemorySnapshot)
    network: NetworkSnapshot = field(default_factory=NetworkSnapshot)
    disks: list[DiskInfo] = field(default_factory=list)


# ── Thread-Safe Data Store ────────────────────────────────────

class DataStore:
    """Single-writer, multiple-reader thread-safe metrics store."""

    def __init__(self) -> None:
        self._lock = RLock()
        self._snapshot = SystemSnapshot()

    def update_cpu(self, data: CPUSnapshot) -> None:
        with self._lock:
            self._snapshot.cpu = data

    def update_gpu(self, data: GPUSnapshot) -> None:
        with self._lock:
            self._snapshot.gpu = data

    def update_memory(self, data: MemorySnapshot) -> None:
        with self._lock:
            self._snapshot.memory = data

    def update_network(self, data: NetworkSnapshot) -> None:
        with self._lock:
            self._snapshot.network = data

    def update_disks(self, data: list[DiskInfo]) -> None:
        with self._lock:
            self._snapshot.disks = data

    def read_snapshot(self) -> SystemSnapshot:
        """Return a deep copy so GUI reads are temporally consistent."""
        with self._lock:
            return copy.deepcopy(self._snapshot)


# ── Abstract Collector ────────────────────────────────────────

class BaseCollector(ABC):
    """Base class for all metric collectors. Runs in its own daemon thread."""

    def __init__(self, store: DataStore, interval: float = 1.0) -> None:
        self.store = store
        self.interval = interval
        self._stop_event = Event()

    @property
    @abstractmethod
    def name(self) -> str:
        """Short name for logging, e.g. 'cpu', 'gpu'."""
        ...

    @abstractmethod
    def collect(self) -> None:
        """Poll sensors and push data to `self.store`. Called every interval."""
        ...

    def setup(self) -> None:
        """Optional one-time setup before the loop starts."""
        pass

    def teardown(self) -> None:
        """Optional cleanup when stopping."""
        pass

    def _run_loop(self) -> None:
        """Main polling loop."""
        self.setup()
        while not self._stop_event.wait(self.interval):
            try:
                self.collect()
            except Exception:
                logger.exception(f"[{self.name}] Collection error")

    def start(self) -> Thread:
        """Spawn the collector thread."""
        t = Thread(target=self._run_loop, daemon=True, name=f"monitor-{self.name}")
        t.start()
        return t

    def stop(self) -> None:
        """Signal the collector to stop and clean up."""
        self._stop_event.set()
        self.teardown()

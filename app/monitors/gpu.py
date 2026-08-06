"""NVIDIA GPU collector via pynvml (NVML API)."""
import logging
from app.monitors.base import BaseCollector, DataStore, GPUSnapshot

logger = logging.getLogger(__name__)


class GPUCollector(BaseCollector):
    name = "gpu"

    def __init__(self, store: DataStore, interval: float = 1.0) -> None:
        super().__init__(store, interval)
        self._available = False
        self._handle = None
        self._vram_total_mb = 0.0
        self._gpu_name = "N/A"

    def setup(self) -> None:
        """Initialize NVML and get the first GPU handle."""
        try:
            import pynvml
            pynvml.nvmlInit()
            self._handle = pynvml.nvmlDeviceGetHandleByIndex(0)
            name = pynvml.nvmlDeviceGetName(self._handle)
            self._gpu_name = name.decode("utf-8") if isinstance(name, bytes) else str(name)
            mem_info = pynvml.nvmlDeviceGetMemoryInfo(self._handle)
            self._vram_total_mb = mem_info.total / (1024 * 1024)
            self._available = True
            logger.info(f"GPU detected: {self._gpu_name} ({self._vram_total_mb:.0f} MB VRAM)")
        except Exception as e:
            logger.warning(f"GPU unavailable: {e}")
            self._available = False

    def collect(self) -> None:
        if not self._available:
            self.store.update_gpu(GPUSnapshot(available=False))
            return

        try:
            import pynvml
            util = pynvml.nvmlDeviceGetUtilizationRates(self._handle)
            temp = pynvml.nvmlDeviceGetTemperature(self._handle, pynvml.NVML_TEMPERATURE_GPU)
            mem = pynvml.nvmlDeviceGetMemoryInfo(self._handle)

            self.store.update_gpu(GPUSnapshot(
                name=self._gpu_name,
                usage_percent=float(util.gpu),
                temperature=float(temp),
                vram_used_mb=mem.used / (1024 * 1024),
                vram_total_mb=self._vram_total_mb,
                available=True,
            ))
        except Exception as e:
            logger.debug(f"GPU poll failed: {e}")
            self.store.update_gpu(GPUSnapshot(available=False, name=self._gpu_name))

    def teardown(self) -> None:
        if self._available:
            try:
                import pynvml
                pynvml.nvmlShutdown()
            except Exception:
                pass

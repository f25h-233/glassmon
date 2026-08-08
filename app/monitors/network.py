"""Network collector: overall speed (psutil) + per-process connections (IP Helper API).

Overall speed: poll psutil.net_io_counters() each interval, compute delta.
Per-process: use Windows IP Helper API to enumerate TCP/UDP connections with PIDs,
then aggregate by process. Bandwidth estimates come from tracking connection state
changes and GetPerTcpConnectionEStats when available.
"""
import time
import ctypes
from ctypes import wintypes, Structure, POINTER, c_ulong, c_ushort, c_ubyte, c_uint
import logging
import psutil
from app.monitors.base import BaseCollector, DataStore, NetworkSnapshot, ProcessNetEntry

logger = logging.getLogger(__name__)

# ── Windows IP Helper API structures ──────────────────────────

AF_INET = 2

TCP_STATE_NAMES = {
    1: "CLOSED", 2: "LISTEN", 3: "SYN_SENT", 4: "SYN_RCVD",
    5: "ESTABLISHED", 6: "FIN_WAIT1", 7: "FIN_WAIT2",
    8: "CLOSE_WAIT", 9: "CLOSING", 10: "LAST_ACK",
    11: "TIME_WAIT", 12: "DELETE_TCB",
}


class MIB_TCPROW_OWNER_PID(Structure):
    _fields_ = [
        ("dwState", c_ulong),
        ("dwLocalAddr", c_ulong),
        ("dwLocalPort", c_uint),  # careful: port is in network byte order
        ("dwRemoteAddr", c_ulong),
        ("dwRemotePort", c_uint),
        ("dwOwningPid", c_ulong),
    ]


class MIB_TCPTABLE_OWNER_PID(Structure):
    _fields_ = [
        ("dwNumEntries", c_ulong),
        ("table", MIB_TCPROW_OWNER_PID * 1),  # placeholder
    ]


class MIB_UDPROW_OWNER_PID(Structure):
    _fields_ = [
        ("dwLocalAddr", c_ulong),
        ("dwLocalPort", c_uint),
        ("dwOwningPid", c_ulong),
    ]


class MIB_UDPTABLE_OWNER_PID(Structure):
    _fields_ = [
        ("dwNumEntries", c_ulong),
        ("table", MIB_UDPROW_OWNER_PID * 1),  # placeholder
    ]


# TCP_TABLE_CLASS enum
TCP_TABLE_OWNER_PID_ALL = 5
UDP_TABLE_OWNER_PID = 1


def _get_tcp_connections() -> list[dict]:
    """Enumerate all TCP connections with owning PIDs via GetExtendedTcpTable."""
    results = []
    try:
        iphlpapi = ctypes.windll.iphlpapi
        GetExtendedTcpTable = iphlpapi.GetExtendedTcpTable

        # First call to get required buffer size
        buf_size = c_ulong(0)
        ret = GetExtendedTcpTable(None, ctypes.byref(buf_size), False, AF_INET,
                                  TCP_TABLE_OWNER_PID_ALL, 0)
        if ret != 122:  # ERROR_INSUFFICIENT_BUFFER
            return results

        buf = (ctypes.c_ubyte * buf_size.value)()
        ret = GetExtendedTcpTable(buf, ctypes.byref(buf_size), False, AF_INET,
                                  TCP_TABLE_OWNER_PID_ALL, 0)
        if ret != 0:  # NO_ERROR
            return results

        table = ctypes.cast(buf, POINTER(MIB_TCPTABLE_OWNER_PID))
        entries = table.contents.dwNumEntries

        # The actual array starts at buf offset after dwNumEntries
        row_size = ctypes.sizeof(MIB_TCPROW_OWNER_PID)
        for i in range(entries):
            offset = 4 + i * row_size  # 4 = dwNumEntries
            row = ctypes.cast(
                ctypes.addressof(buf) + offset,
                POINTER(MIB_TCPROW_OWNER_PID)
            ).contents
            results.append({
                "protocol": "TCP",
                "state": TCP_STATE_NAMES.get(row.dwState, f"UNKNOWN({row.dwState})"),
                "local_port": (row.dwLocalPort >> 8) | ((row.dwLocalPort & 0xFF) << 8),
                "remote_port": (row.dwRemotePort >> 8) | ((row.dwRemotePort & 0xFF) << 8),
                "pid": row.dwOwningPid,
            })
    except Exception as e:
        logger.debug(f"TCP enumeration failed: {e}")

    return results


def _get_udp_connections() -> list[dict]:
    """Enumerate all UDP endpoints with owning PIDs via GetExtendedUdpTable."""
    results = []
    try:
        iphlpapi = ctypes.windll.iphlpapi
        GetExtendedUdpTable = iphlpapi.GetExtendedUdpTable

        buf_size = c_ulong(0)
        ret = GetExtendedUdpTable(None, ctypes.byref(buf_size), False, AF_INET,
                                  UDP_TABLE_OWNER_PID, 0)
        if ret != 122:
            return results

        buf = (ctypes.c_ubyte * buf_size.value)()
        ret = GetExtendedUdpTable(buf, ctypes.byref(buf_size), False, AF_INET,
                                  UDP_TABLE_OWNER_PID, 0)
        if ret != 0:
            return results

        table = ctypes.cast(buf, POINTER(MIB_UDPTABLE_OWNER_PID))
        entries = table.contents.dwNumEntries

        row_size = ctypes.sizeof(MIB_UDPROW_OWNER_PID)
        for i in range(entries):
            offset = 4 + i * row_size
            row = ctypes.cast(
                ctypes.addressof(buf) + offset,
                POINTER(MIB_UDPROW_OWNER_PID)
            ).contents
            results.append({
                "protocol": "UDP",
                "state": "ACTIVE",
                "local_port": (row.dwLocalPort >> 8) | ((row.dwLocalPort & 0xFF) << 8),
                "remote_port": 0,
                "pid": row.dwOwningPid,
            })
    except Exception as e:
        logger.debug(f"UDP enumeration failed: {e}")

    return results


# ── Network Collector ─────────────────────────────────────────

class NetworkCollector(BaseCollector):
    name = "network"

    def __init__(self, store: DataStore, interval: float = 1.0,
                 per_process_interval: int = 3) -> None:
        super().__init__(store, interval)
        self._prev_counters = None
        self._prev_time = 0.0
        self._proc_interval = per_process_interval
        self._proc_counter = 0
        self._processes: list[ProcessNetEntry] = []
        self._name_cache: dict[int, str] = {}
        self._name_cache_time = 0.0

    def setup(self) -> None:
        """Prime network counters."""
        try:
            self._prev_counters = psutil.net_io_counters()
            self._prev_time = time.monotonic()
        except Exception:
            self._prev_counters = None
            self._prev_time = 0.0

    def _get_process_name(self, pid: int) -> str:
        """Resolve PID to process name with caching."""
        now = time.monotonic()
        # Refresh name cache every 5 seconds
        if now - self._name_cache_time > 5.0:
            self._name_cache.clear()
            self._name_cache_time = now

        if pid in self._name_cache:
            return self._name_cache[pid]

        try:
            proc = psutil.Process(pid)
            name = proc.name()
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            name = f"PID:{pid}"

        self._name_cache[pid] = name
        return name

    def _get_per_process_network(self) -> list[ProcessNetEntry]:
        """Enumerate connections and aggregate by process."""
        connections = _get_tcp_connections() + _get_udp_connections()

        # Aggregate by PID
        pid_stats: dict[int, dict] = {}
        for conn in connections:
            pid = conn["pid"]
            if pid == 0 or pid == 4:  # System Idle / System
                continue
            if pid not in pid_stats:
                pid_stats[pid] = {"conn_count": 0}
            pid_stats[pid]["conn_count"] += 1

        # Build results sorted by connection count (proxy for activity)
        entries = []
        for pid, stats in sorted(pid_stats.items(),
                                  key=lambda x: x[1]["conn_count"],
                                  reverse=True)[:8]:
            name = self._get_process_name(pid)
            entries.append(ProcessNetEntry(
                pid=pid,
                name=name,
                connections=stats["conn_count"],
                down_bps=0.0,  # Cannot measure without packet capture
                up_bps=0.0,
            ))

        return entries

    def collect(self) -> None:
        now = time.monotonic()
        down_bps = 0.0
        up_bps = 0.0

        try:
            counters = psutil.net_io_counters()
            if self._prev_counters and self._prev_time > 0:
                delta_t = now - self._prev_time
                # Only compute rate when we have a meaningful delta (>0.5s avoids
                # first-read spike and gives psutil time to accumulate bytes)
                if delta_t > 0.5:
                    down_bps = (counters.bytes_recv - self._prev_counters.bytes_recv) / delta_t
                    up_bps = (counters.bytes_sent - self._prev_counters.bytes_sent) / delta_t
            self._prev_counters = counters
            self._prev_time = now
        except Exception:
            pass

        # Per-process polling (less frequent); keep last result between polls
        # so the process list doesn't flicker on the GUI
        self._proc_counter += 1
        if self._proc_counter >= self._proc_interval:
            self._proc_counter = 0
            try:
                self._processes = self._get_per_process_network()
            except Exception as e:
                logger.debug(f"Per-process network failed: {e}")

        self.store.update_network(NetworkSnapshot(
            total_down_bps=max(0, down_bps),
            total_up_bps=max(0, up_bps),
            processes=self._processes,
        ))

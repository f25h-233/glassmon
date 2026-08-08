<div align="center">

# 📊 GlassMon

**A glassy, semi-transparent system monitor that floats above everything — for Windows.**

A frameless, always-on-top desktop widget that shows CPU, GPU, memory, disk and
network in real time. Drag it anywhere, scroll to change opacity, collapse
sections, or tuck it into the system tray.

</div>

---

## ✨ Features

- **CPU** — overall + per-core usage with color-coded core dots, temperature
- **GPU** — NVIDIA usage / temperature / VRAM via NVML (gracefully hides on machines without one)
- **Memory** — used/total RAM with live gauge
- **Network** — real-time ↓/↑ bandwidth + top processes by active connections (Windows IP Helper API)
- **Disks** — per-drive usage + temperature (SMART / LibreHardwareMonitor)
- **Semi-transparent, frameless, always-on-top** — scroll over it to adjust opacity (30%–100%)
- **Drag anywhere** (title bar), collapse any section, restore window position across restarts
- **System tray** — minimize to tray, live tooltip with CPU/GPU/MEM/NET summary
- **Windows auto-start** — toggle from the tray or context menu (registry `HKCU\...\Run`)
- **Dark theme** with custom-painted gauge bars

## 🖥️ Requirements

| | |
|---|---|
| OS | Windows 10 / 11 |
| Python | 3.10+ |
| GPU | optional — NVIDIA required only for GPU stats |

Temperature readings are best-effort: LibreHardwareMonitor is used when available,
falling back to WMI (ACPI / SMART). When nothing is detected, the widget shows `N/A`
and keeps working.

## 🚀 Getting Started

```bash
git clone https://github.com/f25h-233/glassmon.git
cd glassmon
pip install -r requirements.txt
python main.py                # normal launch
python main.py --minimized    # start hidden in the system tray
```

**Or just double-click a launcher** — both check Python and install missing
dependencies automatically, then launch the app. Extra arguments are passed
through:

- `start.bat` — GUI only, no console window (runs via `pythonw`)
- `[dev]start.bat` — frontend + console window, logs stream to the terminal

> **Optional:** drop `LibreHardwareMonitorLib.dll` into `app/libs/` for more
> accurate CPU/disk temperature readings via pythonnet.

## ⚙️ Configuration

All settings live in `config.json` at the project root (loaded on first start):

```json
{
  "window": { "opacity": 0.88, "width": 320, "collapsed_sections": [] },
  "monitor": { "cpu_poll_interval": 1.0, "gpu_poll_interval": 1.0, "network_poll_interval": 1.0, "disk_poll_interval": 10.0 },
  "display": { "show_per_process_network": true, "per_process_top_n": 5, "temperature_unit": "celsius" },
  "startup": { "auto_start": false, "start_minimized": true }
}
```

Your window position and opacity are persisted to `%APPDATA%\SystemMonitor\config.json`
at runtime — the bundled file stays as clean defaults.

## 🧱 Project Layout

```
glassmon/
├── main.py                 # entry point
├── config.json             # bundled default configuration
├── app/
│   ├── monitors/           # psutil / NVML / IP Helper collectors (threaded)
│   │   └── collector.py    # orchestrates all collector threads
│   ├── gui/                # frameless widget, tray, dark theme widgets
│   └── utils/              # config manager, auto-start, temperature sensors
```

Data flows one-way: each collector polls hardware on its own daemon thread and
pushes snapshots into a lock-protected `DataStore`; the GUI reads consistent
snapshots on a 1 s timer. No locking issues, no cross-thread UI access.

## 📜 License

[MIT](LICENSE)

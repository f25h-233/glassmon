# GlassMon

A frameless, semi-transparent, always-on-top system monitor widget for Windows. Displays CPU, GPU, memory, disk, and network stats in real time. Drag it anywhere, scroll to adjust opacity, collapse sections, or minimize it to the system tray.

## Features

- **CPU**: overall and per-core usage with color-coded core dots, plus temperature
- **GPU**: NVIDIA usage, temperature, and VRAM via NVML (hidden automatically when no NVIDIA GPU is present)
- **Memory**: used/total RAM with live gauge
- **Network**: real-time download/upload bandwidth and top processes by active connections (Windows IP Helper API)
- **Disks**: per-drive usage and temperature (SMART / LibreHardwareMonitor)
- **Window behavior**: frameless, always-on-top, scroll-wheel opacity control (30%–100%), collapsible sections, and saved window position
- **System tray**: minimize to tray with a live CPU/GPU/MEM/NET tooltip, plus optional Windows auto-start (`HKCU\...\Run`)

## Requirements

| | |
|---|---|
| OS | Windows 10 / 11 |
| Python | 3.10+ |
| GPU | Optional (NVIDIA required only for GPU stats) |

Temperature readings use LibreHardwareMonitor when available, falling back to WMI (ACPI / SMART). When no sensor is detected, the widget displays `N/A` and continues running normally.

## Getting Started

```bash
git clone https://github.com/f25h-233/glassmon.git
cd glassmon
pip install -r requirements.txt
python main.py                # normal launch
python main.py --minimized    # start hidden in the system tray
```

You can also double-click either launcher script, which checks Python, installs missing dependencies, and forwards extra arguments:

- `start.bat`: GUI only, no console window (runs via `pythonw`)
- `[dev]start.bat`: opens with a console window for live log output

Optional: place `LibreHardwareMonitorLib.dll` in `app/libs/` for more accurate CPU and disk temperatures via `pythonnet`.

## Configuration

Default settings live in `config.json` at the project root:

```json
{
  "window": { "opacity": 0.88, "width": 320, "collapsed_sections": [] },
  "monitor": { "cpu_poll_interval": 1.0, "gpu_poll_interval": 1.0, "network_poll_interval": 1.0, "disk_poll_interval": 10.0 },
  "display": { "show_per_process_network": true, "per_process_top_n": 5, "temperature_unit": "celsius" },
  "startup": { "auto_start": false, "start_minimized": true }
}
```

At runtime, window position and opacity are saved to `%APPDATA%\SystemMonitor\config.json` so the bundled `config.json` stays untouched.

## Project Layout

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

Each collector polls hardware on its own daemon thread and pushes snapshots into a lock-protected `DataStore`; the GUI reads consistent snapshots on a 1 s timer without cross-thread UI access.

## License

[MIT](LICENSE)

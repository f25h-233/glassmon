"""Multi-fallback CPU and disk temperature acquisition for Windows.

Fallback chain for CPU temperature:
  1. LibreHardwareMonitorLib.dll via pythonnet (if DLL is bundled in app/libs/)
  2. WMI LibreHardwareMonitor namespace (if user has LHM installed independently)
  3. WMI MSAcpi_ThermalZoneTemperature (requires admin)
  4. Return None → GUI shows "N/A"

Disk temperature:
  1. LibreHardwareMonitorLib.dll via pythonnet
  2. WMI MSStorageDriver_ATAPISmartData (SMART attribute 194)
  3. Return None → GUI shows "N/A"
"""
import logging
import os
from typing import Optional

logger = logging.getLogger(__name__)

# Module-level cache: remember which method succeeded
_cpu_temp_method: Optional[str] = None  # None = not probed yet
_disk_temp_method: Optional[str] = None


# ── CPU Temperature ────────────────────────────────────────────

def _try_lhm_pythonnet() -> tuple[Optional[float], str]:
    """Try reading CPU temp via LibreHardwareMonitorLib.dll loaded by pythonnet."""
    try:
        import clr  # type: ignore

        dll_path = os.path.normpath(os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", "libs", "LibreHardwareMonitorLib.dll")
        ))
        if not os.path.exists(dll_path):
            return None, "LHM DLL not found"

        clr.AddReference(dll_path)
        from LibreHardwareMonitor.Hardware import Computer  # type: ignore

        computer = Computer()
        computer.IsCpuEnabled = True
        computer.Open()

        for hw in computer.Hardware:
            if str(hw.HardwareType) == "Cpu":
                hw.Update()
                for sensor in hw.Sensors:
                    if str(sensor.SensorType) == "Temperature":
                        val = sensor.Value
                        if val is not None and 0 < float(val) < 125:
                            name = sensor.Name or "CPU"
                            computer.Close()
                            return float(val), f"LHM ({name})"

        computer.Close()
        return None, "LHM: no CPU temp sensor found"
    except Exception as e:
        logger.debug(f"LHM pythonnet: {e}")
        return None, f"LHM error: {str(e)[:60]}"


def _try_lhm_wmi() -> tuple[Optional[float], str]:
    """Try reading CPU temp from LibreHardwareMonitor's WMI provider."""
    try:
        import subprocess
        ps_cmd = (
            "Get-CimInstance -Namespace root/LibreHardwareMonitor "
            "-ClassName Sensor -ErrorAction SilentlyContinue | "
            "Where-Object { $_.SensorType -eq 'Temperature' -and "
            "$_.Name -match 'CPU' } | "
            "Select-Object -First 1 -ExpandProperty Value"
        )
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command", ps_cmd],
            capture_output=True, text=True, timeout=8,
        )
        if result.returncode == 0 and result.stdout.strip():
            val_str = result.stdout.strip().splitlines()[-1].strip()
            val = float(val_str)
            if 0 < val < 125:
                return val, "LHM WMI"
        return None, "LHM WMI not available"
    except Exception as e:
        logger.debug(f"LHM WMI: {e}")
        return None, "LHM WMI error"


def _try_wmi_acpi_thermal() -> tuple[Optional[float], str]:
    """Try reading CPU temp from WMI MSAcpi_ThermalZoneTemperature (needs admin)."""
    try:
        import subprocess
        ps_cmd = (
            "Get-CimInstance -Namespace root/WMI "
            "-ClassName MSAcpi_ThermalZoneTemperature "
            "-ErrorAction SilentlyContinue | "
            "Select-Object -First 1 -ExpandProperty CurrentTemperature"
        )
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command", ps_cmd],
            capture_output=True, text=True, timeout=5,
        )
        if result.returncode == 0 and result.stdout.strip():
            raw = float(result.stdout.strip().splitlines()[-1].strip())
            # Value is in tenths of Kelvin → Celsius
            celsius = (raw / 10.0) - 273.15
            if 0 < celsius < 125:
                return round(celsius, 1), "WMI ACPI"
        return None, "WMI ACPI not available"
    except Exception as e:
        logger.debug(f"WMI ACPI: {e}")
        return None, "WMI ACPI error"


def get_cpu_temperature() -> tuple[Optional[float], str]:
    """Return (celsius, source_string). Returns (None, 'N/A') on failure."""
    global _cpu_temp_method

    # Probe chain on first call
    if _cpu_temp_method is None:
        for method_name, method in [
            ("LHM pythonnet", _try_lhm_pythonnet),
            ("LHM WMI", _try_lhm_wmi),
            ("WMI ACPI", _try_wmi_acpi_thermal),
        ]:
            temp, source = method()
            if temp is not None:
                _cpu_temp_method = method_name
                logger.info(f"CPU temp source: {source}")
                return temp, source
        _cpu_temp_method = ""
        logger.warning("No CPU temperature sensor available")

    if not _cpu_temp_method:
        return None, "N/A"

    # Re-poll using the working method
    if _cpu_temp_method == "LHM pythonnet":
        temp, source = _try_lhm_pythonnet()
        if temp is not None:
            return temp, source
    elif _cpu_temp_method == "LHM WMI":
        temp, source = _try_lhm_wmi()
        if temp is not None:
            return temp, source
    elif _cpu_temp_method == "WMI ACPI":
        temp, source = _try_wmi_acpi_thermal()
        if temp is not None:
            return temp, source

    return None, "N/A"


# ── Disk Temperature ───────────────────────────────────────────

def _try_disk_smart_wmi(device: str) -> Optional[float]:
    """Try reading disk temperature via MSStorageDriver_ATAPISmartData."""
    try:
        import subprocess
        drive_letter = device.rstrip(":\\")
        # MSStorageDriver_ATAPISmartData returns raw SMART data
        # Attribute ID 194 = Temperature Celsius
        ps_cmd = (
            "Get-CimInstance -Namespace root/WMI "
            "-ClassName MSStorageDriver_ATAPISmartData "
            "-ErrorAction SilentlyContinue | "
            "ForEach-Object { "
            "  $inst = $_.InstanceName; "
            "  $data = $_.VendorSpecific; "
            "  if ($inst -match '" + drive_letter + "') { "
            "    for ($i = 0; $i -lt $data.Count - 11; $i += 12) { "
            "      if ($data[$i] -eq 194) { $data[$i + 5]; break } "
            "    } "
            "  } "
            "}"
        )
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command", ps_cmd],
            capture_output=True, text=True, timeout=8,
        )
        if result.returncode == 0 and result.stdout.strip():
            val = float(result.stdout.strip().splitlines()[-1].strip())
            if 0 < val < 100:
                return val
        return None
    except Exception as e:
        logger.debug(f"Disk SMART WMI: {e}")
        return None


def _try_disk_lhm(device: str) -> Optional[float]:
    """Try reading disk temp via LibreHardwareMonitorLib.dll."""
    try:
        import clr  # type: ignore

        dll_path = os.path.normpath(os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", "libs", "LibreHardwareMonitorLib.dll")
        ))
        if not os.path.exists(dll_path):
            return None

        clr.AddReference(dll_path)
        from LibreHardwareMonitor.Hardware import Computer  # type: ignore

        computer = Computer()
        computer.IsStorageEnabled = True
        computer.Open()

        for hw in computer.Hardware:
            hw_type = str(hw.HardwareType)
            # LHM classifies NVMe/SSD/HDD under "Storage" type
            if "Storage" in hw_type or "Hdd" in hw_type or "HardDrive" in hw_type:
                hw.Update()
                for sensor in hw.Sensors:
                    if str(sensor.SensorType) == "Temperature":
                        val = sensor.Value
                        if val is not None and 0 < float(val) < 100:
                            computer.Close()
                            return float(val)

        computer.Close()
        return None
    except Exception as e:
        logger.debug(f"Disk LHM: {e}")
        return None


def get_disk_temperature(device: str) -> Optional[float]:
    """Return disk temperature in Celsius, or None."""
    global _disk_temp_method

    if _disk_temp_method is None:
        temp = _try_disk_lhm(device)
        if temp is not None:
            _disk_temp_method = "LHM"
            return temp
        temp = _try_disk_smart_wmi(device)
        if temp is not None:
            _disk_temp_method = "SMART"
            return temp
        _disk_temp_method = ""
        logger.warning("No disk temperature sensor available")

    if _disk_temp_method == "LHM":
        return _try_disk_lhm(device)
    elif _disk_temp_method == "SMART":
        return _try_disk_smart_wmi(device)

    return None

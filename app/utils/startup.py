"""Windows auto-start management via Registry and Startup folder."""
import os
import sys
import logging
import subprocess

logger = logging.getLogger(__name__)

APP_NAME = "SystemMonitor"
REG_RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"


def get_startup_target() -> str:
    """Get the command string used to launch the app for auto-start.

    Uses a VBS wrapper to launch pythonw.exe silently (no console window).
    """
    if getattr(sys, "frozen", False):
        # Running as PyInstaller bundle
        return f'"{sys.executable}" --minimized'

    # Running as script: create a VBS launcher in AppData
    vbs_dir = os.path.join(os.environ.get("APPDATA", ""), "SystemMonitor")
    os.makedirs(vbs_dir, exist_ok=True)

    vbs_path = os.path.join(vbs_dir, "launch.vbs")
    pythonw = sys.executable.replace("python.exe", "pythonw.exe")
    main_script = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "main.py"))

    vbs_content = (
        f'CreateObject("WScript.Shell").Run '
        f'"""{pythonw}"" ""{main_script}"" --minimized", 0, False'
    )
    try:
        existing = ""
        if os.path.exists(vbs_path):
            with open(vbs_path, "r", encoding="utf-8") as f:
                existing = f.read()
        if existing != vbs_content:
            with open(vbs_path, "w", encoding="utf-8") as f:
                f.write(vbs_content)
    except Exception:
        # Fallback: direct pythonw command
        return f'"{pythonw}" "{main_script}" --minimized'

    return f'wscript.exe "{vbs_path}"'


def set_auto_start(enabled: bool) -> bool:
    """Enable or disable auto-start via Windows Registry (HKCU)."""
    try:
        import winreg
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            REG_RUN_KEY,
            0,
            winreg.KEY_SET_VALUE | winreg.KEY_QUERY_VALUE,
        )
        if enabled:
            target = get_startup_target()
            winreg.SetValueEx(key, APP_NAME, 0, winreg.REG_SZ, target)
            logger.info(f"Auto-start enabled: {target}")
        else:
            try:
                winreg.DeleteValue(key, APP_NAME)
                logger.info("Auto-start disabled")
            except FileNotFoundError:
                pass
        winreg.CloseKey(key)
        return True
    except Exception as e:
        logger.error(f"Auto-start registry operation failed: {e}")
        return False


def is_auto_start_enabled() -> bool:
    """Check if auto-start registry key exists."""
    try:
        import winreg
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            REG_RUN_KEY,
            0,
            winreg.KEY_READ,
        )
        value, _ = winreg.QueryValueEx(key, APP_NAME)
        winreg.CloseKey(key)
        return bool(value)
    except FileNotFoundError:
        return False
    except Exception as e:
        logger.debug(f"Auto-start check failed: {e}")
        return False

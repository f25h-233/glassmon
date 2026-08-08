@echo off
setlocal
REM ============================================================
REM  GlassMon launcher - GUI only, no console window.
REM  Launches the frontend with pythonw.exe (nothing attached
REM  to a terminal). For frontend + console (dev), use
REM  [dev]start.bat instead.
REM  Extra arguments are passed through to main.py, e.g.:
REM      start.bat --minimized     start hidden in the tray
REM ============================================================
cd /d "%~dp0"

REM ---- 1. Locate Python (prefer `python`, fall back to `py -3`) ----
set "PYCMD=python"
python --version >nul 2>&1
if errorlevel 1 set "PYCMD=py -3"
%PYCMD% --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found. Install Python 3.10+ and try again:
    echo         https://www.python.org/downloads/
    pause
    exit /b 1
)

REM ---- 2. Check dependencies; install from requirements.txt if missing ----
%PYCMD% -c "import psutil, PySide6, pynvml" >nul 2>&1
if errorlevel 1 (
    echo [INFO] Dependencies missing - installing from requirements.txt ...
    %PYCMD% -m pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Dependency install failed. Check your network and try again.
        pause
        exit /b 1
    )
)

REM ---- 3. Launch without a console (pythonw.exe next to python.exe) ----
REM      Runtime errors go to %APPDATA%\SystemMonitor\logs\monitor.log
for /f "delims=" %%i in ('%PYCMD% -c "import sys; print(sys.executable)"') do set "PYEXE=%%i"
set "PYWEXE=%PYEXE:python.exe=pythonw.exe%"
if exist "%PYWEXE%" (
    start "" "%PYWEXE%" main.py %*
) else (
    echo [WARN] pythonw.exe not found, falling back to console launch
    %PYCMD% main.py %*
    if errorlevel 1 pause
)
endlocal

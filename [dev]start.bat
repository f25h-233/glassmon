@echo off
setlocal
REM ============================================================
REM  GlassMon [dev] launcher - frontend + console window.
REM  Runs with python.exe so log lines stream to the terminal.
REM  For GUI only (no console), use start.bat instead.
REM  Extra arguments are passed through to main.py, e.g.:
REM      [dev]start.bat --minimized     start hidden in the tray
REM ============================================================
title GlassMon [dev]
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

REM ---- 3. Launch in the console (python.exe) ----
%PYCMD% main.py %*
if errorlevel 1 (
    echo.
    echo [ERROR] GlassMon exited with code %errorlevel%.
    pause
)
endlocal

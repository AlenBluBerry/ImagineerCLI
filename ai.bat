@echo off
REM Creative AI CLI Wrapper for Windows
REM Run: ai.bat <command> [arguments]
REM Or set it up in PATH for system-wide access

setlocal enabledelayedexpansion

REM Find the script directory
set "SCRIPT_DIR=%~dp0"

REM Check if venv exists
if exist "%SCRIPT_DIR%venv\Scripts\python.exe" (
    set "PYTHON=%SCRIPT_DIR%venv\Scripts\python.exe"
) else (
    REM Fall back to system Python
    set "PYTHON=python"
)

REM Change to script directory
cd /d "%SCRIPT_DIR%"

REM Run the CLI
"%PYTHON%" main.py %*

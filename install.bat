@echo off
REM Quick installer for imgcli on Windows
REM This script sets up the CLI and makes it available globally

echo.
echo ========================================
echo  imgcli Installation Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.9+ from https://www.python.org/
    pause
    exit /b 1
)

echo [1/4] Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

echo [2/4] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

echo [3/4] Installing imgcli...
pip install -e . --quiet
if errorlevel 1 (
    echo ERROR: Failed to install package
    pause
    exit /b 1
)

echo [4/4] Verifying installation...
imgcli --version
if errorlevel 1 (
    echo WARNING: Installation may have issues
    echo Try running: venv\Scripts\activate.bat
    echo Then: imgcli --version
) else (
    echo.
    echo ========================================
    echo  ✓ Installation Complete!
    echo ========================================
    echo.
    echo Next steps:
    echo   1. Activate: venv\Scripts\activate.bat
    echo   2. Configure: imgcli config set-key gemini
    echo   3. Create: imgcli create image "Your prompt"
    echo.
    echo See INSTALL.md for more details.
    echo.
)

pause

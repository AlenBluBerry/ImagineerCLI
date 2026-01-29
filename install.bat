@echo off
REM Quick installer for bb-ai-cli on Windows
REM This script sets up the CLI and makes it available globally

echo.
echo ========================================
echo  bb-ai-cli Installation Script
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

echo [3/4] Installing bb-ai-cli...
pip install -e . --quiet
if errorlevel 1 (
    echo ERROR: Failed to install package
    pause
    exit /b 1
)

echo [4/4] Verifying installation...
bb-ai-cli --version
if errorlevel 1 (
    echo WARNING: Installation may have issues
    echo Try running: venv\Scripts\activate.bat
    echo Then: bb-ai-cli --version
) else (
    echo.
    echo ========================================
    echo  ✓ Installation Complete!
    echo ========================================
    echo.
    echo Next steps:
    echo   1. Activate: venv\Scripts\activate.bat
    echo   2. Configure: bb-ai-cli config set-key gemini
    echo   3. Create: bb-ai-cli create image "Your prompt"
    echo.
    echo See INSTALL.md for more details.
    echo.
)

pause

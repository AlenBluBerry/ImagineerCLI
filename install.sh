#!/bin/bash
# Quick installer for bb-ai-cli on macOS/Linux
# This script sets up the CLI and makes it available globally

echo ""
echo "========================================"
echo "  bb-ai-cli Installation Script"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python3 is not installed"
    echo "Please install Python 3.9+ from https://www.python.org/"
    exit 1
fi

echo "[1/4] Creating virtual environment..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create virtual environment"
    exit 1
fi

echo "[2/4] Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to activate virtual environment"
    exit 1
fi

echo "[3/4] Installing bb-ai-cli..."
pip install -e . --quiet
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install package"
    exit 1
fi

echo "[4/4] Verifying installation..."
bb-ai-cli --version
if [ $? -ne 0 ]; then
    echo "WARNING: Installation may have issues"
    echo "Try running: source venv/bin/activate"
    echo "Then: bb-ai-cli --version"
else
    echo ""
    echo "========================================"
    echo "  ✓ Installation Complete!"
    echo "========================================"
    echo ""
    echo "Next steps:"
    echo "  1. Activate: source venv/bin/activate"
    echo "  2. Configure: bb-ai-cli config set-key gemini"
    echo "  3. Create: bb-ai-cli create image 'Your prompt'"
    echo ""
    echo "See INSTALL.md for more details."
    echo ""
fi

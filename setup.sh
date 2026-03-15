#!/bin/bash
# Setup script for Mac/Linux
# Creates virtual environment and installs dependencies

set -e

echo "========================================"
echo "Realtime Analytics Platform Setup"
echo "========================================"
echo

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed or not in PATH"
    exit 1
fi

echo "[1/4] Creating virtual environment..."
python3 -m venv venv

echo "[2/4] Activating virtual environment..."
source venv/bin/activate

echo "[3/4] Upgrading pip..."
python -m pip install --upgrade pip

echo "[4/4] Installing dependencies..."
python -m pip install -e ".[dev]"

echo
echo "========================================"
echo "Setup complete!"
echo "========================================"
echo
echo "To activate the virtual environment, run:"
echo "    source venv/bin/activate"
echo
echo "To run the event generator:"
echo "    python -m src.generator.main --mode batch --batch-size 10"
echo
echo "To run tests:"
echo "    pytest tests/ -v"
echo

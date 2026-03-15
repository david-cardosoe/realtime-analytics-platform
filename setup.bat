@echo off
REM Setup script for Windows
REM Creates virtual environment and installs dependencies

echo ========================================
echo Realtime Analytics Platform Setup
echo ========================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    exit /b 1
)

echo [1/4] Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    exit /b 1
)

echo [2/4] Activating virtual environment...
call venv\Scripts\activate.bat

echo [3/4] Upgrading pip...
python -m pip install --upgrade pip

echo [4/4] Installing dependencies...
python -m pip install -e ".[dev]"

echo.
echo ========================================
echo Setup complete!
echo ========================================
echo.
echo To activate the virtual environment, run:
echo     venv\Scripts\activate
echo.
echo To run the event generator:
echo     python -m src.generator.main --mode batch --batch-size 10
echo.
echo To run tests:
echo     pytest tests/ -v
echo.

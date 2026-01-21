@echo off
REM Quick Start Script for Depression Detection Web App

cd /d "%~dp0"

echo.
echo ===============================================
echo   MindCare - Depression Detection App
echo ===============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

echo [1] Installing dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo [2] Starting Flask application...
echo.
echo ===============================================
echo   Opening: http://localhost:5000
echo ===============================================
echo.
echo Press Ctrl+C to stop the server
echo.

python flask_app.py

pause

@echo off
REM Change to script directory
cd /d "%~dp0"

cls
echo ============================================
echo   Fantasy MMA API - Quick Start
echo ============================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found!
    echo Please install Python from python.org
    echo.
    pause
    exit /b 1
)

echo [1/2] Checking database...
if not exist "mma_fantasy.db" (
    echo Creating database...
    python setup_db.py
    echo.
)

echo [2/2] Starting API server...
echo.
echo ============================================
echo   Once running, open your browser to:
echo   http://localhost:8000/docs
echo ============================================
echo.
echo Press Ctrl+C to stop the server
echo.

python run.py

echo.
echo Server stopped.
pause

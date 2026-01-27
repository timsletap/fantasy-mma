@echo off
REM Simple API startup - no virtual environment needed
cls
echo ============================================
echo   Fantasy MMA API Server (Simple Start)
echo ============================================
echo.

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python not found
    echo Please install Python 3.9+ from python.org
    pause
    exit /b 1
)

echo [1/3] Creating sample data...
if not exist "data\raw\fighters.json" (
    python create-sample-data.py
) else (
    echo Sample data already exists
)
echo.

echo [2/3] Setting up database...
if not exist "mma_fantasy.db" (
    python setup_db.py
) else (
    echo Database already exists
)
echo.

echo [3/3] Starting API server...
echo.
echo ============================================
echo   API Ready!
echo   Docs:   http://localhost:8000/docs
echo   Health: http://localhost:8000/health
echo ============================================
echo.
echo Press Ctrl+C to stop the server
echo.

python run.py

pause

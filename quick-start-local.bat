@echo off
echo ============================================
echo Fantasy MMA - Local Development Quick Start
echo ============================================
echo.

echo [1/4] Installing Python dependencies...
python -m pip install --user --quiet fastapi uvicorn pydantic pydantic-settings sqlalchemy alembic beautifulsoup4 lxml requests httpx python-dateutil python-dotenv redis

if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo [2/4] Creating data directories...
if not exist "data\raw" mkdir data\raw
if not exist "logs" mkdir logs

echo.
echo [3/4] Setting up SQLite database...
python setup_db.py

echo.
echo [4/4] Starting API server...
echo.
echo ============================================
echo   API will be available at:
echo   http://localhost:8000/docs
echo ============================================
echo.
echo Press Ctrl+C to stop the server
echo.

python run.py

@echo off
REM Fantasy MMA Platform - Dependency Installation Script for Windows

echo ========================================
echo Fantasy MMA - Installing Dependencies
echo ========================================
echo.

REM Check if virtual environment exists
if exist .venv (
    echo [1/4] Virtual environment found
) else (
    echo [1/4] Creating virtual environment...
    python -m venv .venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        echo Make sure Python is installed and in PATH
        pause
        exit /b 1
    )
    echo     Virtual environment created successfully
)

echo.
echo [2/4] Activating virtual environment...
call .venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

echo.
echo [3/4] Upgrading pip...
python -m pip install --upgrade pip --quiet

echo.
echo [4/4] Installing dependencies (this may take a few minutes)...
echo     This includes: FastAPI, SQLAlchemy, BeautifulSoup, Celery, and more
echo.

pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo WARNING: Some packages may have failed to install
    echo This might be due to missing build tools or incompatible versions
    echo.
    echo Common issues:
    echo - psycopg2-binary may need Visual C++ Build Tools
    echo - Some packages may not support Python 3.13 yet
    echo.
    echo Trying to install essential packages only...
    pip install fastapi uvicorn pydantic pydantic-settings sqlalchemy beautifulsoup4 lxml requests httpx python-dateutil
)

echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Keep this terminal open (virtual environment is active)
echo 2. Run the scraper: python -m src.main
echo 3. Or start the API: python run.py
echo.
echo To activate the virtual environment in the future:
echo     .venv\Scripts\activate
echo.

pause

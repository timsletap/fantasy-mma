@echo off
REM Simple Windows startup script for MMA Fantasy Platform

echo ========================================
echo    MMA Fantasy Platform - Local Dev
echo ========================================
echo.

REM Activate virtual environment
echo [1/4] Activating virtual environment...
call .venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Virtual environment not found!
    echo Please create it: python -m venv .venv
    pause
    exit /b 1
)

REM Setup database
echo.
echo [2/4] Setting up database...
python setup_db.py
if errorlevel 1 (
    echo WARNING: Database setup had issues, continuing anyway...
)

REM Optional: Run scraper to get some data
echo.
echo [3/4] Do you want to scrape initial data? (y/n)
set /p scrape_data=

if /i "%scrape_data%"=="y" (
    echo Running scraper to get sample data...
    python src/main.py
)

REM Start the API
echo.
echo [4/4] Starting API server...
echo.
echo ========================================
echo    Server starting at http://localhost:8000
echo    API Docs: http://localhost:8000/docs
echo ========================================
echo.

python run.py

pause


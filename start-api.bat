@echo off
echo ============================================
echo   Fantasy MMA API Server
echo ============================================
echo.

REM Create sample data if needed
if not exist "data\raw\fighters.json" (
    echo Creating sample data...
    python create-sample-data.py
    echo.
)

REM Setup database if needed
if not exist "mma_fantasy.db" (
    echo Setting up database...
    python setup_db.py
    echo.
)

echo Starting API server...
echo.
echo Visit: http://localhost:8000/docs
echo Press Ctrl+C to stop
echo.

python run.py

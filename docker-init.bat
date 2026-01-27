@echo off
REM Fantasy MMA Platform - Docker Initialization Script for Windows
REM This script sets up and starts the entire application stack

echo ========================================
echo Fantasy MMA Platform - Docker Setup
echo ========================================
echo.

REM Check if Docker is installed
docker --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Docker is not installed or not in PATH
    echo Please install Docker Desktop from: https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)

docker-compose --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Docker Compose is not installed or not in PATH
    pause
    exit /b 1
)

echo [1/6] Checking Docker daemon...
docker info >nul 2>&1
if errorlevel 1 (
    echo ERROR: Docker daemon is not running
    echo Please start Docker Desktop and try again
    pause
    exit /b 1
)
echo     Docker daemon is running

echo.
echo [2/6] Creating .env file from .env.example...
if not exist .env (
    copy .env.example .env
    echo     Created .env file - please review and update if needed
) else (
    echo     .env file already exists
)

echo.
echo [3/6] Building Docker images (this may take a few minutes)...
docker-compose build
if errorlevel 1 (
    echo ERROR: Failed to build Docker images
    pause
    exit /b 1
)

echo.
echo [4/6] Starting database and Redis...
docker-compose up -d db redis
echo     Waiting for database to be ready...
timeout /t 10 /nobreak >nul

echo.
echo [5/6] Running database migrations...
docker-compose run --rm api alembic upgrade head
if errorlevel 1 (
    echo WARNING: Database migrations failed - this might be okay for first run
)

echo.
echo [6/6] Starting all services...
docker-compose up -d

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Services are starting up...
echo.
echo API Documentation: http://localhost:8000/docs
echo API Health Check:  http://localhost:8000/health
echo Frontend:          http://localhost:3000
echo.
echo To view logs:          docker-compose logs -f
echo To stop services:      docker-compose down
echo To stop and clean:     docker-compose down -v
echo.
echo Checking service status...
timeout /t 5 /nobreak >nul
docker-compose ps

pause

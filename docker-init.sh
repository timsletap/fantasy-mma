#!/bin/bash
# Fantasy MMA Platform - Docker Initialization Script for Linux/Mac
# This script sets up and starts the entire application stack

set -e  # Exit on error

echo "========================================"
echo "Fantasy MMA Platform - Docker Setup"
echo "========================================"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo -e "${RED}ERROR: Docker is not installed${NC}"
    echo "Please install Docker from: https://docs.docker.com/get-docker/"
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo -e "${RED}ERROR: Docker Compose is not installed${NC}"
    exit 1
fi

echo "[1/6] Checking Docker daemon..."
if ! docker info &> /dev/null; then
    echo -e "${RED}ERROR: Docker daemon is not running${NC}"
    echo "Please start Docker and try again"
    exit 1
fi
echo -e "${GREEN}    Docker daemon is running${NC}"

echo ""
echo "[2/6] Creating .env file from .env.example..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo -e "${GREEN}    Created .env file - please review and update if needed${NC}"
else
    echo -e "${YELLOW}    .env file already exists${NC}"
fi

echo ""
echo "[3/6] Building Docker images (this may take a few minutes)..."
docker-compose build

echo ""
echo "[4/6] Starting database and Redis..."
docker-compose up -d db redis
echo "    Waiting for database to be ready..."
sleep 10

echo ""
echo "[5/6] Running database migrations..."
docker-compose run --rm api alembic upgrade head || echo -e "${YELLOW}WARNING: Database migrations failed - this might be okay for first run${NC}"

echo ""
echo "[6/6] Starting all services..."
docker-compose up -d

echo ""
echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "Services are starting up..."
echo ""
echo "API Documentation: http://localhost:8000/docs"
echo "API Health Check:  http://localhost:8000/health"
echo "Frontend:          http://localhost:3000"
echo ""
echo "To view logs:          docker-compose logs -f"
echo "To stop services:      docker-compose down"
echo "To stop and clean:     docker-compose down -v"
echo ""
echo "Checking service status..."
sleep 5
docker-compose ps

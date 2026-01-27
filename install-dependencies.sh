#!/bin/bash
# Fantasy MMA Platform - Dependency Installation Script for Mac/Linux

set -e

echo "========================================"
echo "Fantasy MMA - Installing Dependencies"
echo "========================================"
echo ""

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Check if virtual environment exists
if [ -d ".venv" ]; then
    echo -e "${GREEN}[1/4] Virtual environment found${NC}"
else
    echo "[1/4] Creating virtual environment..."
    python3 -m venv .venv
    echo -e "${GREEN}    Virtual environment created successfully${NC}"
fi

echo ""
echo "[2/4] Activating virtual environment..."
source .venv/bin/activate

echo ""
echo "[3/4] Upgrading pip..."
pip install --upgrade pip --quiet

echo ""
echo "[4/4] Installing dependencies (this may take a few minutes)..."
echo "    This includes: FastAPI, SQLAlchemy, BeautifulSoup, Celery, and more"
echo ""

if pip install -r requirements.txt; then
    echo ""
    echo -e "${GREEN}========================================"
    echo "Installation Complete!"
    echo "========================================${NC}"
else
    echo ""
    echo -e "${YELLOW}WARNING: Some packages may have failed to install${NC}"
    echo "Trying to install essential packages only..."
    pip install fastapi uvicorn pydantic pydantic-settings sqlalchemy beautifulsoup4 lxml requests httpx python-dateutil
fi

echo ""
echo "Next steps:"
echo "1. Keep this terminal open (virtual environment is active)"
echo "2. Run the scraper: python -m src.main"
echo "3. Or start the API: python run.py"
echo ""
echo "To activate the virtual environment in the future:"
echo "    source .venv/bin/activate"
echo ""

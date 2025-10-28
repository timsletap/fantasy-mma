#!/bin/bash
# Simple Unix/Mac startup script for MMA Fantasy Platform

echo "========================================"
echo "   MMA Fantasy Platform - Local Dev"
echo "========================================"
echo ""

# Activate virtual environment
echo "[1/4] Activating virtual environment..."
source .venv/bin/activate || {
    echo "ERROR: Virtual environment not found!"
    echo "Please create it: python3 -m venv .venv"
    exit 1
}

# Setup database
echo ""
echo "[2/4] Setting up database..."
python3 setup_db.py || {
    echo "WARNING: Database setup had issues, continuing anyway..."
}

# Optional: Run scraper to get some data
echo ""
echo "[3/4] Do you want to scrape initial data? (y/n)"
read -r scrape_data

if [ "$scrape_data" = "y" ] || [ "$scrape_data" = "Y" ]; then
    echo "Running scraper to get sample data..."
    python3 src/main.py
fi

# Start the API
echo ""
echo "[4/4] Starting API server..."
echo ""
echo "========================================"
echo "   Server starting at http://localhost:8000"
echo "   API Docs: http://localhost:8000/docs"
echo "========================================"
echo ""

python3 run.py


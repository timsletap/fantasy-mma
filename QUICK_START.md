# Quick Start Guide - MMA Fantasy Platform

## ⚡ Get Running in 2 Minutes

### Prerequisites
- Python 3.11+ installed
- Git installed

### Installation & Running

#### Windows:
```powershell
# 1. Clone the repository (if not already done)
git clone <your-repo-url>
cd fantasy-mma

# 2. Create virtual environment (first time only)
python -m venv .venv

# 3. Run the startup script
.\start.bat
```

#### Mac/Linux:
```bash
# 1. Clone the repository (if not already done)
git clone <your-repo-url>
cd fantasy-mma

# 2. Create virtual environment (first time only)
python3 -m venv .venv

# 3. Run the startup script
chmod +x start.sh
./start.sh
```

---

## Manual Setup (Alternative)

### Step 1: Setup Environment

```bash
# Create virtual environment
python -m venv .venv

# Activate it
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Setup Database

```bash
# Create database and tables
python setup_db.py
```

### Step 3: (Optional) Add Some Data

```bash
# Scrape sample data
python src/main.py
```

### Step 4: Start the API

```bash
# Start the server
python run.py

# Or with uvicorn directly:
uvicorn src.api.main:app --reload
```

### Step 5: Access the API

- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **API Root**: http://localhost:8000/

---

## What Changed?

- ✅ **No Docker Required** - Uses SQLite locally
- ✅ **No Redis Required** - Caching is optional
- ✅ **Single Command Start** - Just run `start.bat` or `start.sh`
- ✅ **Clone & Run** - Easy to get started

---

## File Structure (Simplified)

```
fantasy-mma/
├── src/              # Backend code
├── frontend/         # Frontend code (optional)
├── tests/            # Tests
├── config/           # Configuration
├── migrations/       # Database migrations
├── run.py            # 🚀 START HERE - Run this to start API
├── setup_db.py       # Database setup
├── start.bat         # Windows startup script
└── start.sh          # Unix/Mac startup script
```

---

## Testing the Setup

### 1. Check Server is Running
```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "timestamp": "...",
  "version": "1.0.0"
}
```

### 2. Visit API Docs
Open browser to: http://localhost:8000/docs

### 3. Try an Endpoint
- Go to http://localhost:8000/docs
- Click "GET /health"
- Click "Try it out"
- Click "Execute"
- See the response!

---

## Common Commands

### Start API
```bash
python run.py
```

### Add Data
```bash
python src/main.py  # Scrapes sample data
```

### Run Tests
```bash
pytest
```

### Database Reset
```bash
python setup_db.py  # Recreates tables
```

---

## Troubleshooting

### "No module named 'xxx'"
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### "Port 8000 already in use"
```bash
# Kill the process or use different port
python run.py --port 8001
```

### "Database locked"
```bash
# Delete and recreate database
del mma_fantasy.db  # Windows
rm mma_fantasy.db   # Mac/Linux
python setup_db.py
```

---

## Next Steps

1. ✅ API is running - visit http://localhost:8000/docs
2. ✅ Try the endpoints in the interactive docs
3. ✅ (Optional) Install Node.js for frontend: https://nodejs.org/
4. ✅ (Optional) Run frontend: `cd frontend && npm install && npm run dev`

---

## What You Have Now

- ✅ Backend API (FastAPI)
- ✅ SQLite Database (local, no Docker needed)
- ✅ Interactive API docs
- ✅ All endpoints working
- ✅ Simple to run and maintain

**That's it! You're ready to develop.**


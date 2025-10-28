# How to Run the Application - Step by Step

## Your Current Setup
- ✅ Python 3.11.9 installed
- ✅ Virtual environment (.venv) exists
- ❌ Node.js not installed (optional)

---

## Option 1: Backend Only (Quick Start)

Since Node.js isn't installed, let's start with just the backend:

### Step 1: Activate Virtual Environment

```powershell
.venv\Scripts\Activate.ps1
```

### Step 2: Start Docker Services (Database & Redis)

```powershell
docker-compose up -d db redis
```

Wait 10 seconds for services to start.

### Step 3: Run Database Migrations

```powershell
alembic upgrade head
```

### Step 4: Start the API Server

```powershell
uvicorn src.api.main:app --reload
```

✅ **API is now running at**: http://localhost:8000
✅ **API Docs**: http://localhost:8000/docs
✅ **Health Check**: http://localhost:8000/health

### Step 5: Test It Works

Open your browser and visit:
- **API Docs**: http://localhost:8000/docs
- Click "Try it out" on any endpoint
- Execute the request

---

## Option 2: Install Node.js and Run Frontend

### Install Node.js

1. Download from: https://nodejs.org/
2. Install (recommended: LTS version)
3. Restart terminal
4. Verify:
   ```powershell
   node --version
   npm --version
   ```

### Then Run Frontend

```powershell
cd frontend
npm install
npm run dev
```

✅ **Frontend will be at**: http://localhost:3000

---

## Option 3: Use Docker for Everything (Easiest)

### Install Docker Desktop

1. Download: https://www.docker.com/products/docker-desktop/
2. Install and start Docker Desktop
3. Wait for Docker to fully start

### Run Complete Stack

```powershell
docker-compose up --build
```

This starts everything in one command!

---

## Visual Guide

### Terminal 1: Infrastructure
```powershell
docker-compose up -d db redis
# (Leave this running)
```

### Terminal 2: Backend API
```powershell
.venv\Scripts\Activate.ps1
uvicorn src.api.main:app --reload
# (Leave this running)
```

### Terminal 3 (Optional): Frontend
```powershell
cd frontend
npm install  # First time only
npm run dev
# (Leave this running)
```

### Terminal 4 (Optional): Scrapers
```powershell
celery -A src.orchestrator.tasks worker --loglevel=info
# (Leave this running)
```

---

## Immediate Actions

Right now, let's just get the backend running:

```powershell
# 1. Activate venv
.venv\Scripts\Activate.ps1

# 2. Start infrastructure
docker-compose up -d db redis

# 3. Run migrations
alembic upgrade head

# 4. Start API
uvicorn src.api.main:app --reload --port 8000
```

Then open: http://localhost:8000/docs in your browser!

---

## What You'll See

### API Documentation (FastAPI Swagger)
- Interactive API explorer
- Try endpoints directly
- See request/response examples
- No need for Postman!

### Available Endpoints
- `/health` - Health check
- `/v1/fighters` - Get fighters list
- `/v1/events` - Get events list
- `/v1/search` - Search functionality
- `/metrics` - Prometheus metrics

---

## Troubleshooting

### "uvicorn not found"
```powershell
pip install -r requirements.txt
```

### "Port 8000 already in use"
```powershell
# Use different port
uvicorn src.api.main:app --reload --port 8001
```

### "Database connection failed"
```powershell
# Check Docker is running
docker ps

# Restart database
docker-compose restart db
```

### "Module not found"
```powershell
# Make sure venv is activated
.venv\Scripts\Activate.ps1

# Check you're in project directory
pwd
```

---

## Testing the API

### Using Browser
Just visit: http://localhost:8000/docs

### Using PowerShell
```powershell
# Health check
curl http://localhost:8000/health

# Get fighters
curl http://localhost:8000/v1/fighters

# Get events
curl http://localhost:8000/v1/events
```

### Using the Interactive Docs
1. Go to http://localhost:8000/docs
2. Expand an endpoint
3. Click "Try it out"
4. Click "Execute"
5. See the response!

---

## Next Steps After API is Running

1. **Explore API Docs**: http://localhost:8000/docs
2. **Try endpoints**: Use the interactive explorer
3. **Add data** (if you want):
   ```powershell
   python src/main.py  # Scrapes sample data
   ```
4. **Install Node.js** (for frontend):
   - Download from nodejs.org
   - Install LTS version
   - Restart terminal
   - Run: `cd frontend && npm install && npm run dev`

---

## Success = You Can:

✅ Visit http://localhost:8000/docs
✅ See the Swagger UI
✅ Try any endpoint
✅ Get JSON responses
✅ See API schema

---

**Ready to start? Run these commands now:**

```powershell
# Activate environment
.venv\Scripts\Activate.ps1

# Start infrastructure
docker-compose up -d db redis

# Setup database
alembic upgrade head

# Start API
uvicorn src.api.main:app --reload
```

**Then open**: http://localhost:8000/docs


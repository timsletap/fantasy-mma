# How to Run the MMA Fantasy Platform

## Quick Start (5 Minutes)

### Prerequisites

- Python 3.11+ installed
- Node.js 18+ installed
- Docker Desktop installed (optional, for easy database setup)
- Git installed

---

## Method 1: Quick Start with Docker (Recommended)

### Step 1: Start Infrastructure

```bash
# Start database and Redis
docker-compose up -d db redis

# Wait 10 seconds for services to start
```

### Step 2: Install Python Dependencies

```bash
# Create virtual environment (first time only)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Setup Database

```bash
# Create database schema
alembic upgrade head

# (Optional) Load test data
python src/main.py
```

### Step 4: Start Backend API

```bash
# Start the API server
uvicorn src.api.main:app --reload
```

API will be available at: http://localhost:8000
API Documentation: http://localhost:8000/docs

### Step 5: Start Frontend (New Terminal)

```bash
# Navigate to frontend
cd frontend

# Install dependencies (first time only)
npm install

# Start development server
npm run dev
```

Frontend will be available at: http://localhost:3000

---

## Method 2: All Services with Docker Compose

### Complete Stack in One Command

```bash
# Build and start all services
docker-compose up --build

# Or run in background
docker-compose up -d
```

This starts:
- PostgreSQL database
- Redis cache
- FastAPI backend (port 8000)
- Scraper service
- Celery worker
- Celery beat scheduler
- **Note**: Frontend needs separate setup (see Step 5 above)

### Access Services

- **Frontend**: http://localhost:3000 (need to run separately)
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

---

## Detailed Setup Instructions

### Backend Setup

#### 1. Python Environment

```bash
# Create virtual environment
python -m venv .venv

# Activate (Windows PowerShell)
.venv\Scripts\Activate.ps1

# Or (Windows CMD)
.venv\Scripts\activate.bat

# Or (Mac/Linux)
source .venv/bin/activate
```

#### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

#### 3. Environment Configuration

```bash
# Copy environment template
cp .env.example .env

# Edit .env file with your settings
# Minimum required:
DATABASE_URL=postgresql://mma_user:mma_password@localhost:5432/mma_fantasy
REDIS_URL=redis://localhost:6379/0
```

#### 4. Database Setup

```bash
# Start PostgreSQL and Redis (if using Docker)
docker-compose up -d db redis

# Or install PostgreSQL locally and create database
createdb mma_fantasy

# Run migrations
alembic upgrade head
```

#### 5. Start the API

```bash
# Development mode with auto-reload
uvicorn src.api.main:app --reload --port 8000

# Production mode
uvicorn src.api.main:app --host 0.0.0.0 --port 8000
```

### Frontend Setup

#### 1. Navigate to Frontend

```bash
cd frontend
```

#### 2. Install Dependencies

```bash
npm install
# or
yarn install
```

#### 3. Configure API URL

Edit `frontend/.env` (create if doesn't exist):

```bash
VITE_API_URL=http://localhost:8000
```

#### 4. Start Development Server

```bash
npm run dev
```

Frontend runs at: http://localhost:3000

---

## Running Background Workers

### Celery Worker (Data Scraping)

```bash
# In a new terminal
celery -A src.orchestrator.tasks worker --loglevel=info --concurrency=2
```

### Celery Beat (Scheduler)

```bash
# In another new terminal
celery -A src.orchestrator.tasks beat --loglevel=info
```

**Note**: These are already configured in docker-compose if using Docker.

---

## Testing the Setup

### 1. Check API Health

```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "timestamp": "2024-...",
  "version": "1.0.0"
}
```

### 2. Check Database Connection

```bash
curl http://localhost:8000/health/ready
```

Expected response:
```json
{
  "status": "ready",
  "checks": {
    "database": true,
    "redis": true
  }
}
```

### 3. Access API Documentation

Open browser: http://localhost:8000/docs

### 4. Access Frontend

Open browser: http://localhost:3000

---

## Common Issues & Solutions

### Issue: Port Already in Use

**Solution 1**: Kill process using the port
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID [pid] /F

# Mac/Linux
lsof -ti:8000 | xargs kill
```

**Solution 2**: Use different port
```bash
uvicorn src.api.main:app --port 8001
```

### Issue: Database Connection Error

**Check**:
1. Is PostgreSQL running?
2. Correct credentials in .env?
3. Database exists?

```bash
# Check Docker services
docker-compose ps

# Restart database
docker-compose restart db
```

### Issue: Module Not Found

**Solution**: Activate virtual environment
```bash
# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

### Issue: Frontend Can't Connect to API

**Solution**: Check API is running
```bash
curl http://localhost:8000/health
```

If API is on different port, update `frontend/.env`:
```bash
VITE_API_URL=http://localhost:8001
```

---

## Development Workflow

### Daily Development

1. **Start Infrastructure**
   ```bash
   docker-compose up -d db redis
   ```

2. **Activate Python Environment**
   ```bash
   .venv\Scripts\activate  # Windows
   # OR
   source .venv/bin/activate  # Mac/Linux
   ```

3. **Start Backend**
   ```bash
   uvicorn src.api.main:app --reload
   ```

4. **Start Frontend** (new terminal)
   ```bash
   cd frontend
   npm run dev
   ```

5. **Start Workers** (optional, for scraping)
   ```bash
   # Terminal 3: Worker
   celery -A src.orchestrator.tasks worker
   
   # Terminal 4: Scheduler
   celery -A src.orchestrator.tasks beat
   ```

### Making Changes

- **Backend**: API auto-reloads on file save
- **Frontend**: Hot module replacement enabled
- **Database**: Run migrations after model changes
  ```bash
  alembic revision --autogenerate -m "description"
  alembic upgrade head
  ```

---

## Production Deployment

### Using Docker Compose

```bash
# Build images
docker-compose build

# Start all services
docker-compose up -d

# View logs
docker-compose logs -f api

# Stop services
docker-compose down
```

### Check Running Services

```bash
# List containers
docker-compose ps

# Check logs
docker-compose logs api
docker-compose logs scraper
```

---

## Verification Checklist

- [ ] PostgreSQL running on port 5432
- [ ] Redis running on port 6379
- [ ] Backend API running on port 8000
- [ ] Frontend running on port 3000
- [ ] Can access http://localhost:8000/health
- [ ] Can access http://localhost:8000/docs
- [ ] Can access http://localhost:3000
- [ ] API documentation loads correctly
- [ ] Frontend displays without errors

---

## Next Steps After Running

1. **Seed Some Data**
   ```bash
   python src/main.py  # Scrapes sample data
   ```

2. **Test API**
   - Visit http://localhost:8000/docs
   - Try the "GET /v1/fighters" endpoint
   - Try the "GET /v1/events" endpoint

3. **Explore Frontend**
   - Navigate to http://localhost:3000
   - Browse fighters
   - View events
   - Try search functionality

4. **Check Metrics**
   - Visit http://localhost:8000/metrics (Prometheus format)

---

## Quick Reference Commands

### Start Everything
```bash
docker-compose up -d db redis    # Infrastructure
uvicorn src.api.main:app --reload  # Backend
cd frontend && npm run dev       # Frontend
```

### Stop Everything
```bash
docker-compose down              # Stop containers
# Press Ctrl+C in terminals running API/frontend
```

### Reset Database
```bash
alembic downgrade base
alembic upgrade head
```

### View Logs
```bash
docker-compose logs -f api       # API logs
docker-compose logs -f scraper   # Scraper logs
```

---

## Need Help?

### Check These Files
- **README.md** - General project info
- **ARCHITECTURE.md** - System architecture
- **IMPLEMENTATION_STATUS.md** - What's been built

### Common Commands
- `docker-compose ps` - Check running containers
- `docker-compose logs -f` - Follow logs
- `docker-compose restart` - Restart services

### Still Having Issues?

1. Check all prerequisites are installed
2. Verify ports are not in use
3. Check .env file configuration
4. Review error messages in logs
5. Try restarting all services

---

## Success Indicators

You know everything is working when:

✅ Can access http://localhost:8000/docs
✅ Can access http://localhost:3000
✅ API health check returns "healthy"
✅ Frontend displays home page
✅ No errors in console/logs


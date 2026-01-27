# Fantasy MMA Platform - Complete Setup Guide

## Quick Start (Choose Your Method)

### Option 1: Docker Setup (Recommended)
**Windows:**
```bash
docker-init.bat
```

**Mac/Linux:**
```bash
chmod +x docker-init.sh
./docker-init.sh
```

### Option 2: Local Development
**Windows:**
```bash
start.bat
```

**Mac/Linux:**
```bash
chmod +x start.sh
./start.sh
```

---

## What's Been Fixed and Implemented

### ✅ UFC Stats Scraper (FIXED)
The scraper now correctly pulls data from `www.ufcstats.com` with proper CSS selectors:

**Comprehensive Fighter Data:**
- Basic info: Name, height, reach, stance, weight class, record
- Striking stats: SLPM, Strike Accuracy, SAPM, Strike Defense
- Grappling stats: Takedown Average, TD Accuracy, TD Defense, Submission Average
- Complete fight history for each fighter
- Detailed fight statistics (knockdowns, strikes, takedowns)

**Scraper Methods Available:**
- `get_recent_events(limit)` - Get recent UFC events
- `get_fights_from_event(event_id)` - Get all fights from an event
- `get_fighter_details(fighter_id)` - Get comprehensive fighter stats
- `get_fighter_fight_history(fighter_id)` - Get complete fight history
- `get_fight_details(fight_id)` - Get detailed fight statistics

### ✅ Docker Setup (COMPLETE)
Full containerized environment with:
- **PostgreSQL** database
- **Redis** for caching and message queue
- **FastAPI** backend API
- **Celery** worker for background tasks
- **Celery Beat** for scheduled scraping
- **Frontend** (React/Next.js)

### ✅ Project Cleanup (DONE)
Removed 14 duplicate/unnecessary files:
- 9 redundant documentation files
- 3 empty/stub files
- 2 config artifacts

---

## Current Implementation Status (Per PRD)

### Phase 1: Data Infrastructure ✅ COMPLETE
- [x] Automated scraping from UFCStats.com
- [x] Fighter statistics with comprehensive metrics
- [x] Event and fight data extraction
- [x] REST API with FastAPI
- [x] PostgreSQL database
- [x] Redis caching
- [x] Docker containerization
- [x] Health checks and monitoring

### Phase 2: Fantasy Features 🚧 NOT IMPLEMENTED YET
- [ ] User authentication (JWT)
- [ ] Salary cap system
- [ ] Lineup submission
- [ ] League creation
- [ ] Scoring matrix implementation
- [ ] Live scoring updates

### Phase 3: Advanced Features 📋 PLANNED
- [ ] Push notifications
- [ ] Mobile app integration
- [ ] Real-time score streaming

---

## API Endpoints (Current)

### Available Now:
- `GET /health` - Health check
- `GET /v1/fighters` - List fighters with pagination
- `GET /v1/fighters/{fighter_id}` - Get fighter details
- `GET /v1/events` - List events
- `GET /v1/events/{event_id}` - Get event details
- `GET /v1/events/upcoming/next` - Next upcoming event
- `GET /v1/search?q={query}` - Search fighters and events

### Coming in Phase 2:
- `POST /v1/lineups` - Submit roster
- `GET /v1/leagues/{id}/standings` - League rankings
- `GET /v1/scoring/live/{event_id}` - Live scoring

---

## Testing the Scraper

### Run Scraper Manually:
```bash
# Activate virtual environment first
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Mac/Linux

# Run the scraper
python -m src.main
```

This will:
1. Scrape recent UFC events
2. Extract fight details
3. Get comprehensive fighter statistics
4. Save data to `data/raw/*.json`

### View Scraped Data:
```bash
cat data/raw/fighters.json  # Mac/Linux
type data\raw\fighters.json  # Windows
```

---

## Docker Commands

### Start Everything:
```bash
docker-compose up -d
```

### View Logs:
```bash
docker-compose logs -f          # All services
docker-compose logs -f api      # Just API
docker-compose logs -f celery_worker  # Background tasks
```

### Stop Services:
```bash
docker-compose down              # Stop services
docker-compose down -v           # Stop and remove volumes
```

### Rebuild After Code Changes:
```bash
docker-compose up -d --build
```

---

## Environment Configuration

Copy the example environment file:
```bash
cp .env.example .env
```

Key variables to configure:
```env
# Database
POSTGRES_USER=fantasy_user
POSTGRES_PASSWORD=your_password_here
POSTGRES_DB=fantasy_mma

# API
API_PORT=8000
ENVIRONMENT=development

# Frontend
NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

## Database Migrations

### Create a new migration:
```bash
docker-compose exec api alembic revision --autogenerate -m "Description"
```

### Apply migrations:
```bash
docker-compose exec api alembic upgrade head
```

### Rollback:
```bash
docker-compose exec api alembic downgrade -1
```

---

## Troubleshooting

### Docker Issues:
```bash
# Check if Docker is running
docker ps

# Check service status
docker-compose ps

# View service logs
docker-compose logs api
```

### Database Issues:
```bash
# Connect to database
docker-compose exec db psql -U fantasy_user -d fantasy_mma

# Reset database (CAUTION: Deletes all data)
docker-compose down -v
docker-compose up -d
```

### Scraper Not Working:
1. Check if website structure changed
2. Verify network connectivity
3. Check rate limiting delays in `config/settings.py`
4. Review logs for specific errors

---

## Next Steps

### For Development:
1. Implement user authentication (Phase 2)
2. Build salary cap system
3. Create lineup submission endpoints
4. Implement scoring matrix

### For Frontend:
1. Match UFC website theme (red/black/white)
2. Build fighter profile pages
3. Create lineup builder UI
4. Implement live scoring dashboard

---

## Resources

- **API Documentation:** http://localhost:8000/docs
- **Health Check:** http://localhost:8000/health
- **Frontend:** http://localhost:3000
- **UFC Stats Source:** http://www.ufcstats.com

---

## Support

For issues or questions:
1. Check the logs: `docker-compose logs -f`
2. Review the [PRD.md](PRD.md) for requirements
3. Check [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines

# Fantasy MMA Platform - Quick Reference

## Installation (Choose One)

### Method 1: Automatic (Recommended)
```bash
install-dependencies.bat
```

### Method 2: Manual
```bash
python -m pip install --user fastapi uvicorn pydantic pydantic-settings sqlalchemy beautifulsoup4 lxml requests httpx python-dateutil redis alembic python-json-logger python-dotenv
```

### Method 3: Docker (Production-Ready)
```bash
docker-init.bat
```

---

## Common Commands

### Run the Scraper
```bash
python -m src.main
```
Output: `data/raw/*.json` files with UFC fighter data

### Start the API Server
```bash
python run.py
```
Access: http://localhost:8000/docs

### Docker Commands
```bash
# Start everything
docker-compose up -d

# View logs
docker-compose logs -f api

# Stop everything
docker-compose down
```

---

## Project Status

### ✅ Phase 1 Complete (95%)
- UFC Stats scraper with comprehensive fighter data
- REST API (7 endpoints)
- Docker environment
- PostgreSQL + Redis + Celery

### 🚧 Phase 2 Pending
- User authentication (JWT)
- Salary cap system ($50k, 6 fighters)
- Lineup submission
- Scoring matrix
- League management

### 📋 Phase 3 Planned
- Live scoring updates
- Push notifications
- Mobile app

---

## File Structure

```
fantasy-mma/
├── src/
│   ├── extractors/ufc_stats_scraper.py  # ✨ FIXED
│   ├── api/                              # REST endpoints
│   ├── models/                           # Database models
│   └── utils/                            # Utilities
├── docker-compose.yml                    # ✨ NEW
├── Dockerfile                            # ✨ NEW
├── install-dependencies.bat              # ✨ NEW
├── docker-init.bat                       # ✨ NEW
├── SETUP_GUIDE.md                        # ✨ NEW
├── PRD_ALIGNMENT.md                      # ✨ NEW
└── requirements.txt
```

---

## Troubleshooting

### Import Errors
```bash
# Install missing package
python -m pip install --user <package-name>
```

### Scraper Not Working
- Check: `www.ufcstats.com` is accessible
- Rate limiting: 2-3 seconds between requests
- Logs: Check terminal output for errors

### Docker Issues
```bash
# Check if Docker is running
docker ps

# Rebuild containers
docker-compose up -d --build
```

---

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /health` | Health check |
| `GET /v1/fighters` | List all fighters |
| `GET /v1/fighters/{id}` | Fighter details |
| `GET /v1/events` | List events |
| `GET /v1/events/{id}` | Event details |
| `GET /v1/events/upcoming/next` | Next event |
| `GET /v1/search?q=<query>` | Search |

---

## What Data Gets Scraped

### Fighter Data
- Basic: Name, height, reach, stance, record
- Striking: SLPM, accuracy, defense
- Grappling: Takedown avg/acc/def, submissions
- History: Complete fight history

### Event Data
- Event name, location, date
- All fights in the event
- Fight results and statistics

---

## Next Steps

1. **Run the scraper** to populate data
2. **Start the API** to access the data
3. **Check PRD_ALIGNMENT.md** for Phase 2 requirements
4. **Read SETUP_GUIDE.md** for detailed instructions

---

## Documentation

- [SETUP_GUIDE.md](SETUP_GUIDE.md) - Complete setup
- [PRD.md](PRD.md) - Product requirements
- [PRD_ALIGNMENT.md](PRD_ALIGNMENT.md) - Implementation status
- [CHANGES_SUMMARY.md](CHANGES_SUMMARY.md) - What was fixed today
- [HOW_TO_RUN.md](HOW_TO_RUN.md) - Detailed run instructions

---

**Status:** Ready for Phase 2 development! 🚀

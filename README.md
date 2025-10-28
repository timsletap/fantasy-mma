# MMA Fantasy Platform - Data Infrastructure

A robust, scalable data extraction and API system that collects MMA fighter statistics, fight results, and event information from multiple sources to power a fantasy sports application.

## 🥊 Features

- **Data Extraction Pipeline**: Automated scraping from UFCStats.com, Wikipedia, and other sources
- **REST API**: Clean, documented endpoints for mobile app consumption
- **Database**: PostgreSQL with optimized schema for read-heavy workloads
- **Task Queue**: Celery with Redis for background job processing
- **Caching**: Redis caching layer for performance
- **Monitoring**: Health checks, logging, and metrics

## 📋 Quick Start

### Prerequisites

- Python 3.11+
- Docker & Docker Compose
- PostgreSQL 15+ (via Docker)
- Redis 7+ (via Docker)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd fantasy-mma
   ```

2. **Create environment file**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Start infrastructure**
   ```bash
   docker-compose up -d db redis
   ```

4. **Set up Python environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

5. **Run database migrations**
   ```bash
   alembic upgrade head
   ```

6. **Start the application**
   ```bash
   # Start API server
   uvicorn src.api.main:app --reload
   
   # In separate terminals:
   # Celery worker
   celery -A src.orchestrator.tasks worker --loglevel=info
   
   # Celery beat (scheduler)
   celery -A src.orchestrator.tasks beat --loglevel=info
   ```

7. **Access the API**
   - API: http://localhost:8000
   - API Docs: http://localhost:8000/docs
   - Health Check: http://localhost:8000/health

## 🏗️ Project Structure

```
fantasy-mma/
├── src/
│   ├── api/                # FastAPI application
│   │   ├── v1/             # API version 1 endpoints
│   │   └── main.py         # FastAPI app entry
│   ├── models/              # SQLAlchemy database models
│   ├── extractors/          # Data extraction adapters
│   ├── services/           # Business logic layer
│   ├── orchestrator/       # Celery task orchestration
│   └── utils/              # Shared utilities
├── migrations/              # Alembic database migrations
├── tests/                   # Test suite
├── config/                 # Configuration files
├── docker/                 # Dockerfiles
└── docker-compose.yml      # Docker services

```

## 📡 API Endpoints

### Fighters
- `GET /v1/fighters` - List fighters with pagination and filtering
- `GET /v1/fighters/{fighter_id}` - Get fighter details

### Events
- `GET /v1/events` - List events (upcoming, recent, all)
- `GET /v1/events/{event_id}` - Get event details
- `GET /v1/events/upcoming/next` - Get next upcoming event

### Search
- `GET /v1/search?q={query}` - Global search across fighters and events

### Health
- `GET /health` - Basic health check
- `GET /health/ready` - Readiness check (checks dependencies)
- `GET /health/live` - Liveness check

## 🧪 Testing

```bash
# Run all tests
pytest

# With coverage
pytest --cov=src --cov-report=html

# Specific test file
pytest tests/unit/test_scraper.py
```

## 🗄️ Database

### Creating Migrations

```bash
# Auto-generate migration
alembic revision --autogenerate -m "Description"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1
```

### Database Schema

- **fighters**: Fighter profiles and physical stats
- **events**: MMA events and scheduling
- **fights**: Individual fights linking fighters and events
- **fight_stats**: Detailed fight statistics (strikes, takedowns, etc.)

## 🚀 Deployment

### Using Docker Compose

```bash
docker-compose up -d
```

This starts all services:
- API server (port 8000)
- Celery worker
- Celery beat
- PostgreSQL
- Redis

### Production Considerations

- Set appropriate environment variables
- Configure HTTPS/SSL
- Set up monitoring (Sentry, Prometheus)
- Configure backups for PostgreSQL
- Set up log aggregation

## 📊 Monitoring

- **Health Checks**: `/health`, `/health/ready`, `/health/live`
- **API Docs**: `/docs` (Swagger UI) or `/redoc`
- **Metrics**: Prometheus metrics available at `/metrics` (if configured)

## 🤝 Contributing

1. Create a feature branch
2. Make your changes
3. Write/update tests
4. Submit a pull request

## 📝 License

MIT License - see LICENSE file for details

## 📖 Project Documentation

### Quick Start Guides
- **[PROJECT_INDEX.md](PROJECT_INDEX.md)** - Complete documentation index (START HERE!)
- **[README.md](README.md)** - This file
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - System architecture overview
- **[DIRECTORY_STRUCTURE_FOR_MANAGERS.md](DIRECTORY_STRUCTURE_FOR_MANAGERS.md)** - Detailed structure explanation

### Setup & Development
- **[FRONTEND_SETUP.md](FRONTEND_SETUP.md)** - Frontend installation guide
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - Contribution guidelines
- **[MONITORING_AND_TESTING.md](MONITORING_AND_TESTING.md)** - Testing guide

### Implementation Status
- **[IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md)** - What's completed
- **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** - Proposed structure
- **[CICD_SETUP.md](CICD_SETUP.md)** - CI/CD documentation

## 🔗 External Resources

- **FastAPI Documentation**: https://fastapi.tiangolo.com/
- **SQLAlchemy Documentation**: https://docs.sqlalchemy.org/
- **Celery Documentation**: https://docs.celeryproject.org/
- **React Documentation**: https://react.dev/
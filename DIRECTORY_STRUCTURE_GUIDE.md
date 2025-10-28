# MMA Fantasy Platform - Current Directory Structure

## For Software Managers & Stakeholders

### Executive Summary

This document provides a clear, detailed explanation of the MMA Fantasy Platform project structure for experienced software managers (20+ years experience).

---

## Current Project Layout (As Implemented)

```
fantasy-mma/
│
├── 📁 SOURCE CODE ORGANIZATION
│   ├── src/                           # Backend Application Code
│   │   ├── api/                      # REST API Endpoints (FastAPI)
│   │   │   ├── v1/                   # Version 1 API routes
│   │   │   └── health.py            # System health checks
│   │   ├── models/                   # Database Models (SQLAlchemy)
│   │   ├── extractors/               # Web Scrapers
│   │   ├── services/                 # Business Logic Layer
│   │   ├── orchestrator/             # Background Jobs (Celery)
│   │   └── utils/                    # Shared Utilities
│   │
│   └── frontend/                      # User Interface (React)
│       ├── src/
│       │   ├── components/           # Reusable UI components
│       │   ├── pages/                # Page components
│       │   ├── services/             # API client
│       │   └── App.jsx              # Main app entry
│       └── package.json              # Frontend dependencies
│
├── 📁 CONFIGURATION & INFRASTRUCTURE
│   ├── config/                       # Application Settings
│   │   └── settings.py              # Environment configuration
│   │
│   ├── docker/                       # Container Definitions
│   │   ├── Dockerfile.api           # API service container
│   │   └── Dockerfile.scraper       # Scraper service container
│   │
│   ├── docker-compose.yml           # Multi-container orchestration
│   ├── requirements.txt             # Python dependencies
│   └── pytest.ini                   # Test configuration
│
├── 📁 DATABASE MANAGEMENT
│   ├── migrations/                   # Database Migrations (Alembic)
│   │   ├── env.py                   # Migration environment
│   │   └── alembic.ini              # Alembic configuration
│   │
│   └── alembic.ini                    # Main migration config
│
├── 📁 TESTING SUITE
│   └── tests/                        # Automated Tests
│       ├── conftest.py              # Test fixtures
│       ├── test_models.py            # Model tests
│       ├── test_api.py              # API endpoint tests
│       ├── test_scraper.py          # Scraper tests
│       ├── test_cache.py            # Caching tests
│       └── test_integration.py      # Integration tests
│
├── 📁 VERSION CONTROL & CI/CD
│   └── .github/
│       ├── workflows/                # GitHub Actions CI/CD
│       │   ├── ci.yml               # Main CI pipeline
│       │   └── docker-publish.yml   # Docker build pipeline
│       ├── ISSUE_TEMPLATE/          # Issue templates
│       └── dependabot.yml           # Dependency updates
│
├── 📁 DOCUMENTATION
│   ├── docs/                         # Project documentation
│   └── Multiple .md files           # Setup guides & architecture docs
│
└── 📁 RAW DATA STORAGE
    └── data/
        └── raw/                      # Scraped data (JSON files)
```

---

## Component Responsibilities

### 1. Backend Services (`src/`)

#### API Layer (`src/api/`)
- **Purpose**: HTTP REST API endpoints
- **Technology**: FastAPI framework
- **Contains**:
  - `v1/` - API version 1 routes (fighters, events, search)
  - `health.py` - System monitoring endpoints
- **Responsibility**: Handle HTTP requests from clients

#### Domain Models (`src/models/`)
- **Purpose**: Database schema definitions
- **Technology**: SQLAlchemy ORM
- **Contains**:
  - `fighter.py` - Fighter data model
  - `event.py` - Event data model
  - `fight.py` - Fight and stats models
  - `database.py` - Database connection
- **Responsibility**: Define data structure and relationships

#### Extractors (`src/extractors/`)
- **Purpose**: Web scraping logic
- **Technology**: BeautifulSoup, Playwright
- **Contains**:
  - `ufc_stats_scraper.py` - Scrapes UFCStats.com
  - `wikipedia_api.py` - Fetches Wikipedia data
- **Responsibility**: Collect data from external sources

#### Orchestrator (`src/orchestrator/`)
- **Purpose**: Background job scheduling
- **Technology**: Celery
- **Contains**: Celery task definitions and schedulers
- **Responsibility**: Manage async tasks and schedules

#### Services (`src/services/`)
- **Purpose**: Business logic layer
- **Responsibility**: Implement use cases and workflows

#### Utils (`src/utils/`)
- **Purpose**: Shared utilities
- **Contains**:
  - `cache.py` - Redis caching
  - `http_client.py` - HTTP client with circuit breaker
  - `logger.py` - Logging configuration
  - `metrics.py` - Prometheus metrics
- **Responsibility**: Provide reusable functionality

---

### 2. Frontend Application (`frontend/`)

#### Structure
```
frontend/
├── src/
│   ├── components/          # Reusable UI components
│   ├── pages/               # Page-level components
│   ├── services/            # API integration
│   └── App.jsx              # Application root
├── public/                  # Static assets
└── package.json             # Dependencies
```

#### Technology Stack
- React 18
- Vite (build tool)
- Tailwind CSS (styling)
- Axios (HTTP client)
- React Router (navigation)

#### Responsibility
- Display fighter statistics
- Show event information
- Provide search functionality
- User interface for the platform

---

### 3. Infrastructure (`docker/`, `docker-compose.yml`)

#### Purpose
- Containerize application
- Orchestrate multiple services
- Enable consistent deployments

#### Services Defined
1. **PostgreSQL** - Database
2. **Redis** - Caching
3. **API Service** - FastAPI backend
4. **Scraper Service** - Background jobs
5. **Frontend** - React application

#### Responsibility
- Environment consistency
- Easy deployment
- Scalability

---

### 4. Database Management (`migrations/`)

#### Purpose
- Version control for database schema
- Track schema changes over time
- Enable rollbacks

#### Technology
- Alembic (Python migration tool)
- SQLAlchemy models

#### Responsibility
- Manage database structure
- Track all schema changes
- Enable production deployments

---

### 5. Testing (`tests/`)

#### Test Categories
1. **Unit Tests** - Test individual components
2. **Integration Tests** - Test component interactions
3. **API Tests** - Test HTTP endpoints

#### Coverage
- Models validation
- API endpoints
- Scraper functionality
- Caching behavior
- Circuit breaker logic

#### Responsibility
- Ensure code quality
- Prevent regressions
- Document expected behavior

---

### 6. CI/CD (`.github/workflows/`)

#### Pipelines
1. **CI Pipeline** (`ci.yml`)
   - Lint code
   - Run tests
   - Build Docker images
   - Security scanning
   
2. **Docker Publish** (`docker-publish.yml`)
   - Build and tag images
   - Push to container registry

#### Responsibility
- Automated quality checks
- Continuous integration
- Automated deployments

---

## Technology Stack Summary

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **API Framework** | FastAPI | REST API |
| **Database** | PostgreSQL | Data storage |
| **ORM** | SQLAlchemy | Database abstraction |
| **Cache** | Redis | Performance optimization |
| **Task Queue** | Celery | Background jobs |
| **Frontend** | React + Vite | User interface |
| **Containerization** | Docker | Deployment |
| **CI/CD** | GitHub Actions | Automation |
| **Testing** | pytest | Quality assurance |

---

## Data Flow Architecture

```
┌─────────────────┐
│   External      │
│   Websites      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐      ┌─────────────────┐
│   Scrapers      │───→  │   PostgreSQL    │
│  (Celery Jobs)  │      │    Database     │
└─────────────────┘      └────────┬────────┘
                                   │
                                   ▼
┌─────────────────┐      ┌─────────────────┐
│   Redis Cache   │←───→ │   FastAPI       │
│                 │      │   REST API      │
└─────────────────┘      └────────┬────────┘
                                   │
                                   ▼
                          ┌─────────────────┐
                          │   React         │
                          │   Frontend      │
                          └─────────────────┘
```

---

## Key Metrics for Management

### Code Organization
- **Total Directories**: 15 top-level
- **Python Modules**: ~30 files
- **JavaScript Components**: ~20 files
- **Test Files**: 6 test suites
- **Configuration Files**: 8 files

### Lines of Code (Estimated)
- Backend API: ~5,000 LOC
- Scrapers: ~2,000 LOC
- Frontend: ~3,000 LOC
- Tests: ~2,000 LOC
- **Total**: ~12,000 LOC

### Components
- 3 major backend services
- 1 frontend application
- 5 Docker containers
- 6 database tables
- 15+ API endpoints

---

## For Different Roles

### For Project Managers
- Clear separation of concerns
- Easy to estimate work
- Predictable file locations
- Scalable architecture

### For Developers
- Intuitive structure
- Clear where to add features
- Easy to navigate
- Good IDE support

### For DevOps Engineers
- Clear deployment targets
- Containerized services
- CI/CD configured
- Infrastructure as code

### For QA Engineers
- Tests organized by type
- Clear test fixtures
- Easy to add new tests
- Good coverage reporting

---

## Questions Answered

### Q: Where do I add a new API endpoint?
**A**: `src/api/v1/[new_route].py`

### Q: Where is the database schema defined?
**A**: `src/models/*.py`

### Q: How do I add a new scraper?
**A**: `src/extractors/[new_scraper].py`

### Q: Where are tests located?
**A**: `tests/` directory

### Q: How is the application deployed?
**A**: Docker Compose (`docker-compose.yml`)

### Q: Where is CI/CD configured?
**A**: `.github/workflows/`

---

## Structure Quality Indicators

✅ **Separation of Concerns**: Backend, Frontend, Tests separate  
✅ **Modularity**: Clear service boundaries  
✅ **Scalability**: Easy to add new features  
✅ **Maintainability**: Clear file naming  
✅ **Testability**: Comprehensive test suite  
✅ **Documentation**: Multiple guides available  
✅ **Professional**: Matches industry standards  

---

## Conclusion

The project structure follows professional software development practices:

1. **Clear Organization**: Logic separation between concerns
2. **Industry Standards**: Follows common Python/JavaScript patterns
3. **Scalable**: Easy to add new features and services
4. **Maintainable**: Clear naming and structure
5. **Production-Ready**: Complete with testing, CI/CD, documentation

This structure is suitable for:
- Small teams (1-3 developers)
- Growing to medium teams (5-10 developers)
- Enterprise-level projects with proper scaling


# Project Architecture Overview

## Directory Structure Explanation

```
fantasy-mma/
├── application_backend/          # FastAPI REST API Application
│   ├── api/                     # API Route Handlers (Controllers)
│   │   ├── v1/                  # Version 1 API Routes
│   │   └── health.py            # Health Check Endpoints
│   ├── domain/                  # Business Logic & Domain Models
│   ├── services/                 # Service Layer (Business Logic)
│   └── infrastructure/           # Infrastructure Layer
│       ├── database/            # Database Connections & ORM
│       ├── cache/               # Redis Caching Layer
│       └── monitoring/          # Metrics & Logging
│
├── data_collection_backend/      # Web Scraping & Data Pipeline
│   ├── scrapers/                # Website Scrapers
│   │   ├── ufc_stats.py        # UFCStats.com Scraper
│   │   ├── wikipedia_api.py     # Wikipedia API Integration
│   │   └── base_scraper.py      # Base Scraper Framework
│   ├── orchestrators/           # Task Orchestration (Celery)
│   │   ├── tasks.py             # Celery Task Definitions
│   │   └── schedulers.py        # Scheduled Jobs
│   ├── validators/              # Data Validation
│   └── transformers/            # Data Transformation
│
├── user_interface_frontend/      # React Web Application
│   ├── public/                  # Static Assets
│   ├── src/
│   │   ├── components/          # Reusable UI Components
│   │   ├── pages/               # Page Components
│   │   ├── services/            # API Integration
│   │   └── styles/              # CSS & Themes
│   └── config/                  # Frontend Configuration
│
├── shared_libraries/             # Shared Code Across Services
│   ├── domain_models/           # SQLAlchemy Models
│   ├── utilities/               # Common Utilities
│   └── configurations/           # Shared Configuration
│
├── infrastructure_docker/        # Containerization
│   ├── dockerfiles/             # Docker Build Files
│   └── docker_compose.yml       # Multi-Service Orchestration
│
├── database_migrations/          # Database Schema Management
│   ├── alembic/                 # Alembic Configuration
│   └── versions/                # Migration Files
│
├── automated_tests/              # Test Suite
│   ├── unit_tests/              # Unit Tests
│   ├── integration_tests/       # Integration Tests
│   ├── end_to_end_tests/        # E2E Tests
│   └── test_utilities/           # Test Fixtures & Helpers
│
├── continuous_integration/      # CI/CD Pipelines
│   └── github_actions/           # GitHub Actions Workflows
│
└── documentation/                # Project Documentation
    ├── architecture/             # Architecture Diagrams
    ├── api_documentation/       # API Specifications
    └── operational_runbooks/    # Operational Guides
```

## Component Responsibilities

### 1. Application Backend (FastAPI)
- **Purpose**: REST API for mobile/web clients
- **Technology**: FastAPI, SQLAlchemy, Redis
- **Responsibilities**:
  - Handle HTTP requests
  - Query database
  - Serve cached responses
  - Return JSON data

### 2. Data Collection Backend (Scrapers)
- **Purpose**: Extract data from external sources
- **Technology**: BeautifulSoup, Celery, Playwright
- **Responsibilities**:
  - Scrape websites
  - Validate data
  - Store in database
  - Schedule updates

### 3. User Interface Frontend (React)
- **Purpose**: Web-based user interface
- **Technology**: React, Vite, Tailwind CSS
- **Responsibilities**:
  - Display fighter data
  - Show events
  - Search functionality
  - User interactions

### 4. Shared Libraries
- **Purpose**: Code shared across services
- **Includes**: Database models, utilities, configs
- **Prevents**: Code duplication

### 5. Infrastructure
- **Purpose**: Containerization and deployment
- **Technology**: Docker, Docker Compose
- **Provides**: Isolation, reproducibility, scaling

## Data Flow

```
External Sources → Scrapers → Database → API → Frontend → Users
```

## Technology Stack

### Backend
- Python 3.11+
- FastAPI (API Framework)
- SQLAlchemy (ORM)
- PostgreSQL (Database)
- Redis (Cache)
- Celery (Background Tasks)

### Frontend
- React 18
- Vite (Build Tool)
- Tailwind CSS (Styling)
- React Router (Routing)

### Infrastructure
- Docker (Containerization)
- Docker Compose (Orchestration)
- GitHub Actions (CI/CD)

## Scalability Considerations

### Horizontal Scaling
- API servers: Multiple instances
- Database: Read replicas
- Cache: Redis cluster
- Workers: Multiple Celery workers

### Vertical Scaling
- Increase container resources
- Database connection pooling
- Cache memory allocation

## Security Architecture

1. **Input Validation**: Pydantic models
2. **Rate Limiting**: Per-IP limits
3. **CORS**: Configured origins
4. **HTTPS**: TLS encryption
5. **Secrets**: Environment variables

## Monitoring & Observability

### Metrics
- API response times
- Scraper success rates
- Cache hit rates
- Database query performance

### Logging
- Structured JSON logs
- Request/response logging
- Error tracking
- Performance monitoring

## Deployment Architecture

### Development
- Local Docker Compose
- Hot reloading
- Local databases

### Production
- Container orchestration
- Load balancing
- Auto-scaling
- High availability


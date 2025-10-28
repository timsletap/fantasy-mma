# MMA Fantasy Platform - Professional Directory Structure

## Current vs. Proposed Structure

### Current Structure (As Is)
```
fantasy-mma/
├── src/                      # Mixed backend code
├── frontend/                 # Frontend code
├── tests/                    # All tests
├── config/                   # Configuration files
├── migrations/              # Database migrations
├── docker/                   # Docker files
└── docs/                     # Documentation
```

### Proposed Enterprise Structure
```
fantasy-mma/
├── 01_backend_services/
│   ├── api_service/                    # FastAPI REST API
│   │   ├── application/
│   │   │   ├── routes/                 # API endpoints
│   │   │   │   ├── fighters_route.py
│   │   │   │   ├── events_route.py
│   │   │   │   └── health_route.py
│   │   │   ├── middleware/             # Auth, CORS, Rate Limiting
│   │   │   └── main_application.py     # FastAPI app instance
│   │   ├── domain/
│   │   │   ├── entities/               # Business entities
│   │   │   └── use_cases/              # Business logic
│   │   ├── infrastructure/
│   │   │   ├── database/               # Database connections
│   │   │   ├── caching/                # Redis implementation
│   │   │   └── monitoring/             # Logging & metrics
│   │   └── tests/
│   │       ├── unit/
│   │       ├── integration/
│   │       └── fixtures/
│   │
│   ├── data_collection_service/         # Scraping pipeline
│   │   ├── scrapers/
│   │   │   ├── ufc_stats_scraper.py
│   │   │   ├── wikipedia_scraper.py
│   │   │   └── base_scraper_interface.py
│   │   ├── orchestrators/
│   │   │   ├── celery_tasks.py         # Background jobs
│   │   │   ├── task_scheduler.py       # Scheduling
│   │   │   └── circuit_breaker.py     # Resilience patterns
│   │   ├── validators/
│   │   │   ├── data_validators.py     # Pydantic models
│   │   │   └── quality_checkers.py
│   │   ├── transformers/
│   │   │   └── data_transformers.py   # Data transformation
│   │   └── tests/
│   │       ├── unit/
│   │       └── integration/
│   │
│   └── shared_infrastructure/
│       ├── database/
│       │   ├── models/                 # SQLAlchemy models
│       │   │   ├── fighter_model.py
│       │   │   ├── event_model.py
│       │   │   ├── fight_model.py
│       │   │   └── fight_stats_model.py
│       │   ├── migrations/             # Alembic migrations
│       │   └── database_factory.py     # DB connection factory
│       ├── caching/
│       │   ├── redis_client.py
│       │   └── cache_service.py
│       └── messaging/
│           └── celery_config.py
│
├── 02_user_interface_frontend/
│   ├── public/                         # Static assets
│   │   ├── index.html
│   │   └── assets/
│   ├── src/
│   │   ├── application/
│   │   │   ├── routing/                # React Router config
│   │   │   └── state_management/       # Global state
│   │   ├── presentation/
│   │   │   ├── pages/                  # Page components
│   │   │   │   ├── HomePage.jsx
│   │   │   │   ├── FightersPage.jsx
│   │   │   │   ├── EventsPage.jsx
│   │   │   │   └── SearchPage.jsx
│   │   │   └── components/             # Reusable UI components
│   │   │       ├── LayoutComponent.jsx
│   │   │       ├── FighterCard.jsx
│   │   │       └── EventCard.jsx
│   │   ├── data_access/
│   │   │   └── api_client.js           # Axios configuration
│   │   └── styling/
│   │       ├── themes/                 # CSS themes
│   │       └── tailwind.config.js
│   ├── build/                          # Production builds
│   └── tests/
│       ├── unit/
│       └── e2e/
│
├── 03_infrastructure_as_code/
│   ├── containerization/
│   │   ├── dockerfiles/
│   │   │   ├── api_service.dockerfile
│   │   │   ├── scraper_service.dockerfile
│   │   │   └── frontend.dockerfile
│   │   └── docker_compose.yml         # Multi-container setup
│   ├── continuous_integration/
│   │   └── github_actions/
│   │       ├── ci_pipeline.yml        # Test & build
│   │       └── cd_pipeline.yml        # Deploy
│   └── configuration_management/
│       ├── environment_templates/
│       │   ├── development.env
│       │   ├── staging.env
│       │   └── production.env
│       └── deployment_scripts/
│           ├── deploy.sh
│           └── rollback.sh
│
├── 04_database_design/
│   ├── schema_definitions/
│   │   └── database_schema.sql        # Human-readable schema
│   ├── migrations/
│   │   └── alembic/
│   │       ├── versions/              # Version files
│   │       └── env.py
│   └── seed_data/
│       └── initial_data.sql            # Test data
│
├── 05_testing_framework/
│   ├── unit_tests/
│   │   ├── backend_unit/
│   │   └── frontend_unit/
│   ├── integration_tests/
│   │   ├── api_integration/
│   │   └── database_integration/
│   ├── end_to_end_tests/
│   │   ├── user_workflows/
│   │   └── smoke_tests/
│   └── test_infrastructure/
│       ├── fixtures/
│       ├── mocks/
│       └── helpers/
│
├── 06_documentation/
│   ├── architecture_documentation/
│   │   ├── system_overview.md
│   │   ├── component_diagrams/
│   │   └── data_flow_diagrams/
│   ├── api_documentation/
│   │   ├── openapi_spec.yaml
│   │   └── endpoint_documentation.md
│   ├── operational_runbooks/
│   │   ├── deployment_procedures.md
│   │   ├── troubleshooting_guide.md
│   │   └── disaster_recovery.md
│   └── user_documentation/
│       ├── getting_started.md
│       └── user_guide.md
│
└── 07_scripts_and_utilities/
    ├── development_tools/
    │   ├── setup_environment.sh
    │   └── run_local_stack.sh
    ├── maintenance_scripts/
    │   ├── database_backup.sh
    │   └── data_quality_check.py
    └── migration_tools/
        └── generate_migration.py
```

## Directory Naming Convention

### Pattern: `NN_purpose_category/`

- **NN**: Numeric prefix for ordering (01-07)
- **purpose**: What this directory contains
- **category**: Type of content

### Benefits for Managers

1. **Clear Separation**: Each directory has a single responsibility
2. **Numerical Order**: Easy to understand priority and organization
3. **Descriptive Names**: Immediately understand what each section contains
4. **Scalability**: Easy to add new services/directories
5. **Professional**: Matches enterprise software patterns

## Component Communication

```
User Interface ←→ API Service ←→ Database
                      ↑
                      │
            Data Collection Service
                 (Scrapers)
```

## Technology Mapping

| Component | Technology | Responsibility |
|-----------|-----------|----------------|
| API Service | FastAPI | HTTP endpoints |
| Data Collection | Celery/BeautifulSoup | Web scraping |
| Frontend | React | User interface |
| Database | PostgreSQL | Data storage |
| Cache | Redis | Performance |
| Containers | Docker | Deployment |

## Development Workflow

1. **Backend Development**: Work in `01_backend_services/`
2. **Frontend Development**: Work in `02_user_interface_frontend/`
3. **Testing**: Run tests in `05_testing_framework/`
4. **Deployment**: Use scripts in `03_infrastructure_as_code/`

## File Organization Principles

### 1. Separation of Concerns
- API logic separate from scraping logic
- Frontend separate from backend
- Tests separate from source code

### 2. Flat Hierarchy
- Max 3-4 levels deep
- Easy to navigate
- No buried files

### 3. Clear Naming
- Descriptive file names
- Consistent patterns
- Self-documenting structure

### 4. Reusability
- Shared code in `shared_infrastructure/`
- Common utilities separated
- DRY principle applied

## Benefits for Stakeholders

### For Developers
- Clear where to add new features
- Easy to find existing code
- Predictable file locations

### For Managers
- Understand project scope quickly
- Estimate effort accurately
- Plan resources effectively

### For DevOps
- Clear deployment targets
- Isolated services
- Easy to scale

### For New Team Members
- Intuitive structure
- Self-documenting
- Quick onboarding


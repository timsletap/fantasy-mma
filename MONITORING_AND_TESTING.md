# Monitoring and Testing Infrastructure

## ✅ Monitoring Infrastructure

### 1. Prometheus Metrics (`src/utils/metrics.py`)
Complete metrics collection system with the following metrics:

#### API Metrics
- `api_requests_total`: Total API requests by method, endpoint, and status
- `api_request_duration_seconds`: Request duration histograms

#### Scraping Metrics  
- `scrape_attempts_total`: Total scrape attempts by source and status
- `scrape_duration_seconds`: Scrape operation duration

#### Database Metrics
- `db_queries_total`: Total database queries by table and operation
- `db_query_duration_seconds`: Query duration histograms
- `db_connections_active`: Active database connections gauge

#### Cache Metrics
- `cache_hits_total`: Total cache hits by cache type
- `cache_misses_total`: Total cache misses by cache type
- `cache_size_bytes`: Cache size in bytes

#### Business Metrics
- `fighters_total`: Total fighters in database
- `events_total`: Total events in database
- `circuit_breaker_state`: Circuit breaker state (0=closed, 1=open, 2=half-open)

#### Data Quality Metrics
- `data_quality_issues_total`: Issues detected by type and severity

### 2. Metrics Endpoint
Added `/metrics` endpoint to FastAPI that returns Prometheus-compatible metrics.

**Usage:**
```bash
curl http://localhost:8000/metrics
```

### 3. Structured Logging
- JSON logging in production
- Configurable log levels
- Request/response logging
- Error tracking with context

## ✅ Test Infrastructure

### Test Structure
```
tests/
├── __init__.py
├── conftest.py              # Pytest fixtures and configuration
├── test_models.py           # Database model tests
├── test_api.py              # API endpoint tests
├── test_scraper.py          # Scraper functionality tests
├── test_cache.py            # Cache service tests
└── test_integration.py      # Full workflow integration tests
```

### Test Categories

#### 1. Unit Tests (`test_models.py`, `test_cache.py`)
- Model creation and validation
- Constraint enforcement
- Timestamp automation
- Cache service operations
- Circuit breaker behavior

#### 2. API Tests (`test_api.py`)
- Health check endpoints
- Fighter CRUD operations
- Event CRUD operations
- Search functionality
- Pagination
- Filtering

#### 3. Scraper Tests (`test_scraper.py`)
- HTTP helper functionality
- Circuit breaker integration
- HTML parsing
- Error handling

#### 4. Integration Tests (`test_integration.py`)
- Complete workflows (fighter → event → fight)
- Multi-step operations
- Database transaction integrity
- Cross-service interactions

### Test Fixtures (`conftest.py`)

#### Database Fixtures
```python
@pytest.fixture(scope="function")
def db_session():
    """In-memory SQLite database for testing"""
    # Creates fresh database for each test
```

#### API Client Fixture
```python
@pytest.fixture(scope="function")
def client(db_session):
    """FastAPI test client with dependency overrides"""
```

#### Sample Data Fixtures
- `sample_fighter_data`: Pre-configured fighter data
- `sample_event_data`: Pre-configured event data

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_api.py

# Run specific test
pytest tests/test_api.py::TestFighterEndpoints::test_list_fighters_success

# Run with verbose output
pytest -v

# Run only unit tests
pytest -m unit

# Run only integration tests
pytest -m integration

# Run async tests
pytest -m async
```

### Test Coverage
- **Unit Tests**: Models, cache service, HTTP client
- **API Tests**: All endpoints with various scenarios
- **Integration Tests**: Full workflows
- **Coverage Target**: >80% (configured in pytest.ini)

### Key Test Files

#### `test_models.py` - Database Model Tests
```python
# Tests model creation, constraints, relationships
- test_create_fighter()
- test_fighter_constraints()
- test_fighter_timestamps()
- test_create_event()
- test_create_fight()
```

#### `test_api.py` - API Endpoint Tests
```python
# Tests all API endpoints
- test_health_check()
- test_list_fighters_empty()
- test_get_fighter_not_found()
- test_search_fighters()
```

#### `test_integration.py` - Integration Tests
```python
# Tests complete workflows
- test_complete_fighter_to_event_workflow()
- test_search_integration()
- test_pagination_integration()
```

## 📊 Monitoring Usage

### Prometheus Configuration
```yaml
# prometheus.yml
scrape_configs:
  - job_name: 'mma-fantasy-api'
    metrics_path: '/metrics'
    static_configs:
      - targets: ['localhost:8000']
```

### Grafana Dashboard
Key metrics to visualize:
- API request rate
- Response time percentiles (p50, p95, p99)
- Error rate
- Cache hit rate
- Database connection pool usage
- Circuit breaker state

### Alerting Rules
```yaml
# Example Prometheus alerting rules
groups:
  - name: mma_fantasy_alerts
    rules:
      - alert: HighErrorRate
        expr: rate(api_requests_total{status=~"5.."}[5m]) > 0.1
        for: 5m
        
      - alert: CircuitBreakerOpen
        expr: circuit_breaker_state == 1
        for: 10m
        
      - alert: CacheMissRate
        expr: rate(cache_misses_total[5m]) / rate(cache_hits_total[5m]) > 0.5
        for: 10m
```

## 🔍 Debugging

### Enable Verbose Logging
```python
# In config/settings.py
LOG_LEVEL = "DEBUG"
```

### View Metrics
```bash
# Local metrics
curl http://localhost:8000/metrics | head -20
```

### Test Specific Component
```bash
# Test database models
pytest tests/test_models.py -v

# Test API with specific endpoint
pytest tests/test_api.py::TestFighterEndpoints -v

# Test with coverage
pytest --cov=src/models --cov-report=term-missing
```

## 📈 Next Steps

1. **Add E2E Tests**: Full end-to-end scenarios with real scraping
2. **Performance Tests**: Load testing with Locust
3. **Sentry Integration**: Error tracking in production
4. **Custom Dashboards**: Business-specific metrics
5. **Alerting**: Configure PagerDuty/Slack alerts

## 🎯 Testing Checklist

- [x] Unit tests for models
- [x] Unit tests for API endpoints
- [x] Integration tests for workflows
- [x] Cache service tests
- [x] Scraper functionality tests
- [x] Circuit breaker tests
- [x] Prometheus metrics collection
- [x] Health check endpoints
- [ ] E2E tests with real data
- [ ] Load testing
- [ ] Security testing


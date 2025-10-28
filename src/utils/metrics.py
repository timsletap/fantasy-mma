"""
Prometheus metrics collection
"""
from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST
from typing import Dict, Any
import time

# API Metrics
api_requests_total = Counter(
    'api_requests_total',
    'Total API requests',
    ['method', 'endpoint', 'status']
)

api_request_duration_seconds = Histogram(
    'api_request_duration_seconds',
    'API request duration in seconds',
    ['method', 'endpoint']
)

# Scraping Metrics
scrape_attempts_total = Counter(
    'scrape_attempts_total',
    'Total scrape attempts',
    ['source', 'status']
)

scrape_duration_seconds = Histogram(
    'scrape_duration_seconds',
    'Scrape operation duration in seconds',
    ['source', 'operation']
)

# Database Metrics
db_queries_total = Counter(
    'db_queries_total',
    'Total database queries',
    ['table', 'operation']
)

db_query_duration_seconds = Histogram(
    'db_query_duration_seconds',
    'Database query duration in seconds',
    ['table', 'operation']
)

db_connections_active = Gauge(
    'db_connections_active',
    'Active database connections'
)

# Cache Metrics
cache_hits_total = Counter(
    'cache_hits_total',
    'Total cache hits',
    ['cache_type']
)

cache_misses_total = Counter(
    'cache_misses_total',
    'Total cache misses',
    ['cache_type']
)

cache_size = Gauge(
    'cache_size_bytes',
    'Cache size in bytes',
    ['cache_type']
)

# Data Quality Metrics
data_quality_issues = Counter(
    'data_quality_issues_total',
    'Data quality issues detected',
    ['issue_type', 'severity']
)

# Business Metrics
fighters_total = Gauge(
    'fighters_total',
    'Total fighters in database'
)

events_total = Gauge(
    'events_total',
    'Total events in database'
)

circuit_breaker_state = Gauge(
    'circuit_breaker_state',
    'Circuit breaker state (0=closed, 1=open, 2=half-open)',
    ['service']
)


def get_metrics_output():
    """Get Prometheus metrics output"""
    return generate_latest(), CONTENT_TYPE_LATEST


class MetricsMiddleware:
    """Middleware for collecting FastAPI metrics"""
    
    def __init__(self, app):
        self.app = app
    
    async def __call__(self, scope, receive, send):
        if scope["type"] == "http":
            method = scope["method"]
            path = scope["path"]
            
            # Track request
            start_time = time.time()
            
            async def send_wrapper(message):
                if message["type"] == "http.response.start":
                    status_code = message["status"]
                    
                    # Record metrics
                    api_requests_total.labels(
                        method=method,
                        endpoint=path,
                        status=status_code
                    ).inc()
                    
                    api_request_duration_seconds.labels(
                        method=method,
                        endpoint=path
                    ).observe(time.time() - start_time)
                
                await send(message)
            
            await self.app(scope, receive, send_wrapper)
        else:
            await self.app(scope, receive, send)


def record_cache_hit(cache_type: str):
    """Record a cache hit"""
    cache_hits_total.labels(cache_type=cache_type).inc()


def record_cache_miss(cache_type: str):
    """Record a cache miss"""
    cache_misses_total.labels(cache_type=cache_type).inc()


def record_scrape_attempt(source: str, status: str):
    """Record a scrape attempt"""
    scrape_attempts_total.labels(source=source, status=status).inc()


def record_data_quality_issue(issue_type: str, severity: str):
    """Record a data quality issue"""
    data_quality_issues.labels(issue_type=issue_type, severity=severity).inc()


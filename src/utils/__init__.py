"""
Utilities package with graceful fallback for optional dependencies
"""

# Core utilities (always required)
from src.utils.logger import setup_logging, get_logger
from src.utils.http_client import ResilientHTTPClient, CircuitBreakerOpen

# Optional utilities (graceful failures)
try:
    from src.utils.redis_client import get_redis_client, close_redis_client
    REDIS_AVAILABLE = True
except ImportError:
    REDIS_AVAILABLE = False
    get_redis_client = None
    close_redis_client = None

try:
    from src.utils.cache import CacheService, cache_service
    CACHE_AVAILABLE = True
except ImportError:
    CACHE_AVAILABLE = False
    CacheService = None
    cache_service = None

try:
    from src.utils.cache_warming import warm_all_caches, warm_fighter_cache, warm_event_cache
    CACHE_WARMING_AVAILABLE = True
except ImportError:
    CACHE_WARMING_AVAILABLE = False
    warm_all_caches = None
    warm_fighter_cache = None
    warm_event_cache = None

try:
    from src.utils.metrics import (
        record_cache_hit, record_cache_miss, record_scrape_attempt,
        record_data_quality_issue, get_metrics_output
    )
    METRICS_AVAILABLE = True
except ImportError:
    METRICS_AVAILABLE = False
    record_cache_hit = None
    record_cache_miss = None
    record_scrape_attempt = None
    record_data_quality_issue = None
    get_metrics_output = None

__all__ = [
    "get_redis_client",
    "close_redis_client",
    "setup_logging",
    "get_logger",
    "ResilientHTTPClient",
    "CircuitBreakerOpen",
    "CacheService",
    "cache_service",
    "warm_all_caches",
    "warm_fighter_cache",
    "warm_event_cache",
    "record_cache_hit",
    "record_cache_miss",
    "record_scrape_attempt",
    "record_data_quality_issue",
    "get_metrics_output",
    "REDIS_AVAILABLE",
    "CACHE_AVAILABLE",
    "CACHE_WARMING_AVAILABLE",
    "METRICS_AVAILABLE",
]

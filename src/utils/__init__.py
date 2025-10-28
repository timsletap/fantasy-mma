"""
Utilities package
"""
from src.utils.redis_client import get_redis_client, close_redis_client
from src.utils.logger import setup_logging, get_logger
from src.utils.http_client import ResilientHTTPClient, CircuitBreakerOpen
from src.utils.cache import CacheService, cache_service
from src.utils.cache_warming import warm_all_caches, warm_fighter_cache, warm_event_cache
from src.utils.metrics import (
    record_cache_hit, record_cache_miss, record_scrape_attempt,
    record_data_quality_issue, get_metrics_output
)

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
    "get_metrics_output"
]


"""
Redis client configuration and utilities
"""
import redis.asyncio as redis
from config.settings import settings
from typing import Optional

_redis_client: Optional[redis.Redis] = None


async def get_redis_client() -> Optional[redis.Redis]:
    """Get or create Redis client singleton (optional for local dev)"""
    global _redis_client
    
    if not settings.REDIS_URL:
        # Redis not configured, return None
        return None
    
    if _redis_client is None:
        try:
            _redis_client = redis.from_url(
                settings.REDIS_URL,
                encoding="utf-8",
                decode_responses=True
            )
        except Exception:
            # Redis unavailable, return None
            return None
    
    return _redis_client


async def close_redis_client():
    """Close Redis connection"""
    global _redis_client
    
    if _redis_client:
        await _redis_client.close()
        _redis_client = None


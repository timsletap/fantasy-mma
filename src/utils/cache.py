"""
Redis caching utilities with TTL management
"""
import json
import asyncio
from typing import Optional, Any, Callable
from datetime import timedelta
from src.utils.redis_client import get_redis_client
from src.utils.logger import get_logger
from config.settings import settings

logger = get_logger()


class CacheService:
    """Centralized caching service with TTL management"""
    
    # Cache key templates
    KEY_TEMPLATES = {
        'fighter_detail': 'fighter:detail:{fighter_id}',
        'fighter_list': 'fighter:list:{page}:{filters}',
        'event_detail': 'event:detail:{event_id}',
        'event_list': 'event:list:{status}:{page}',
        'upcoming_events': 'events:upcoming',
        'search_results': 'search:{query}:{type}'
    }
    
    # Cache TTLs (in seconds)
    TTLS = {
        'fighter_detail': 21600,      # 6 hours
        'fighter_list': 3600,          # 1 hour
        'event_detail': 14400,         # 4 hours
        'event_list': 1800,            # 30 minutes
        'upcoming_events': 900,        # 15 minutes
        'search_results': 1800         # 30 minutes
    }
    
    async def get(self, key: str) -> Optional[Any]:
        """Get value from cache"""
        try:
            redis = await get_redis_client()
            
            # No Redis available - return None (no caching)
            if redis is None:
                return None
            
            value = await redis.get(key)
            
            if value:
                logger.debug(f"Cache HIT: {key}")
                return json.loads(value)
            
            logger.debug(f"Cache MISS: {key}")
            return None
            
        except Exception as e:
            logger.error(f"Cache GET error for {key}: {e}")
            return None
    
    async def set(
        self, 
        key: str, 
        value: Any, 
        ttl: Optional[int] = None
    ) -> bool:
        """Set value in cache with optional TTL"""
        try:
            redis = await get_redis_client()
            
            # No Redis available - gracefully degrade
            if redis is None:
                return False
            
            serialized = json.dumps(value)
            
            if ttl:
                await redis.setex(key, ttl, serialized)
            else:
                await redis.set(key, serialized)
            
            logger.debug(f"Cache SET: {key}")
            return True
            
        except Exception as e:
            logger.error(f"Cache SET error for {key}: {e}")
            return False
    
    async def delete(self, key: str) -> bool:
        """Delete key from cache"""
        try:
            redis = await get_redis_client()
            await redis.delete(key)
            logger.debug(f"Cache DELETE: {key}")
            return True
            
        except Exception as e:
            logger.error(f"Cache DELETE error for {key}: {e}")
            return False
    
    async def get_or_set(
        self,
        key: str,
        fetch_func: Callable,
        ttl: Optional[int] = None
    ) -> Any:
        """Get from cache or fetch and cache"""
        # Try to get from cache
        cached = await self.get(key)
        if cached is not None:
            return cached
        
        # Cache miss - fetch data
        if asyncio.iscoroutinefunction(fetch_func):
            data = await fetch_func()
        else:
            data = fetch_func()
        
        # Store in cache
        if data is not None:
            await self.set(key, data, ttl)
        
        return data
    
    async def invalidate_pattern(self, pattern: str):
        """Invalidate all keys matching a pattern"""
        try:
            redis = await get_redis_client()
            keys = await redis.keys(pattern)
            
            if keys:
                await redis.delete(*keys)
                logger.info(f"Invalidated {len(keys)} keys matching pattern: {pattern}")
                return len(keys)
            
            return 0
            
        except Exception as e:
            logger.error(f"Cache invalidation error for pattern {pattern}: {e}")
            return 0
    
    def build_key(self, template: str, **kwargs) -> str:
        """Build cache key from template"""
        return template.format(**kwargs)


# Global cache service instance
cache_service = CacheService()


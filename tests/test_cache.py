"""
Tests for caching functionality
"""
import pytest
import json
from unittest.mock import AsyncMock, patch
from src.utils.cache import CacheService


class TestCacheService:
    """Tests for cache service"""
    
    @pytest.mark.asyncio
    async def test_cache_get_miss(self):
        """Test cache miss"""
        with patch('src.utils.cache.get_redis_client') as mock_redis:
            mock_redis_instance = AsyncMock()
            mock_redis_instance.get.return_value = None
            mock_redis.return_value = mock_redis_instance
            
            cache = CacheService()
            result = await cache.get("nonexistent_key")
            
            assert result is None
    
    @pytest.mark.asyncio
    async def test_cache_get_hit(self):
        """Test cache hit"""
        test_data = {"test": "data"}
        
        with patch('src.utils.cache.get_redis_client') as mock_redis:
            mock_redis_instance = AsyncMock()
            mock_redis_instance.get.return_value = json.dumps(test_data)
            mock_redis.return_value = mock_redis_instance
            
            cache = CacheService()
            result = await cache.get("test_key")
            
            assert result == test_data
    
    @pytest.mark.asyncio
    async def test_cache_set(self):
        """Test setting cache"""
        test_data = {"test": "data"}
        
        with patch('src.utils.cache.get_redis_client') as mock_redis:
            mock_redis_instance = AsyncMock()
            mock_redis.return_value = mock_redis_instance
            
            cache = CacheService()
            result = await cache.set("test_key", test_data, ttl=3600)
            
            assert result is True
            mock_redis_instance.setex.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_cache_delete(self):
        """Test deleting from cache"""
        with patch('src.utils.cache.get_redis_client') as mock_redis:
            mock_redis_instance = AsyncMock()
            mock_redis.return_value = mock_redis_instance
            
            cache = CacheService()
            result = await cache.delete("test_key")
            
            assert result is True
            mock_redis_instance.delete.assert_called_once_with("test_key")
    
    @pytest.mark.asyncio
    async def test_cache_get_or_set_fetch(self):
        """Test cache get_or_set when cache miss"""
        test_data = {"test": "data"}
        fetch_func = AsyncMock(return_value=test_data)
        
        with patch('src.utils.cache.get_redis_client') as mock_redis:
            mock_redis_instance = AsyncMock()
            mock_redis_instance.get.return_value = None
            mock_redis.return_value = mock_redis_instance
            
            cache = CacheService()
            result = await cache.get_or_set("test_key", fetch_func, ttl=3600)
            
            assert result == test_data
            fetch_func.assert_called_once()
            mock_redis_instance.setex.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_cache_invalidate_pattern(self):
        """Test cache pattern invalidation"""
        with patch('src.utils.cache.get_redis_client') as mock_redis:
            mock_redis_instance = AsyncMock()
            mock_redis_instance.keys.return_value = ["key1", "key2", "key3"]
            mock_redis.return_value = mock_redis_instance
            
            cache = CacheService()
            result = await cache.invalidate_pattern("prefix:*")
            
            assert result == 3
            mock_redis_instance.delete.assert_called_once()


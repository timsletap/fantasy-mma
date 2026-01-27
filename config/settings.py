"""
Application configuration and settings
"""
from pydantic_settings import BaseSettings
from typing import List, Optional
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # Application
    APP_NAME: str = "MMA Fantasy API"
    DEBUG: bool = False
    ENVIRONMENT: str = "production"
    
    # Database (SQLite for local development)
    DATABASE_URL: str = "sqlite:///./mma_fantasy.db"
    DB_POOL_SIZE: int = 5
    DB_MAX_OVERFLOW: int = 0
    DB_POOL_TIMEOUT: int = 30
    
    # Redis (Optional for local dev)
    REDIS_URL: Optional[str] = None
    REDIS_CACHE_TTL: int = 3600
    
    # Scraping
    SCRAPE_DELAY_SECONDS: float = 2.0
    MAX_RETRIES: int = 5
    SCRAPE_TIMEOUT: int = 30
    
    # API
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    CORS_ORIGINS: List[str] = ["http://localhost:3000"]
    
    # Rate Limiting
    RATE_LIMIT_PER_HOUR: int = 1000
    RATE_LIMIT_BURST: int = 50
    
    # Monitoring
    LOG_LEVEL: str = "INFO"
    SENTRY_DSN: Optional[str] = None
    
    # External APIs
    WIKIPEDIA_API_BASE: str = "https://en.wikipedia.org/api/rest_v1"
    UFC_STATS_BASE: str = "http://ufcstats.com"
    
    model_config = {
        "env_file": ".env",
        "case_sensitive": True,
        "extra": "ignore"  # Ignore extra fields from .env
    }


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance"""
    return Settings()

settings = get_settings()


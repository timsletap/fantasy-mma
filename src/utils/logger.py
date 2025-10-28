"""
Logging configuration with structured JSON logging
"""
import logging
import sys
from config.settings import settings

_logger: logging.Logger = None


def setup_logging():
    """Configure structured JSON logging"""
    global _logger
    
    if _logger:
        return _logger
    
    _logger = logging.getLogger("mma_fantasy")
    _logger.setLevel(getattr(logging, settings.LOG_LEVEL))
    
    # Console handler with formatting
    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(getattr(logging, settings.LOG_LEVEL))
    
    # Simple format for development
    if settings.ENVIRONMENT == "development":
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
    else:
        # Use JSON formatter for production
        from pythonjsonlogger import jsonlogger
        formatter = jsonlogger.JsonFormatter(
            '%(timestamp)s %(level)s %(name)s %(message)s'
        )
    
    handler.setFormatter(formatter)
    _logger.addHandler(handler)
    
    return _logger


def get_logger():
    """Get configured logger"""
    if _logger is None:
        return setup_logging()
    return _logger


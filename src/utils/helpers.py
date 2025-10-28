import time
import random
from bs4 import BeautifulSoup
from typing import Optional
from src.utils.http_client import ResilientHTTPClient, CircuitBreakerOpen
from src.utils.logger import get_logger
from config.settings import settings

logger = get_logger()


class HTTPHelper:
    """
    Enhanced HTTP helper with resilient client and circuit breakers
    """
    def __init__(self, delay_range=(1.5, 3.0)):
        self.delay_range = delay_range
        self.client = ResilientHTTPClient(
            max_retries=settings.MAX_RETRIES,
            timeout=settings.SCRAPE_TIMEOUT,
            circuit_breaker_threshold=5
        )
    
    def get_soup(self, url: str) -> Optional[BeautifulSoup]:
        """Get BeautifulSoup object from URL with rate limiting and circuit breakers"""
        try:
            # Random delay to be respectful
            delay = random.uniform(*self.delay_range)
            time.sleep(delay)
            
            content = self.client.get(url)
            
            if content:
                return BeautifulSoup(content, 'html.parser')
            
            return None
            
        except CircuitBreakerOpen as e:
            logger.error(f"Circuit breaker OPEN for {url}: {e}")
            return None
        except Exception as e:
            logger.error(f"Error fetching {url}: {e}")
            return None
    
    def get_json(self, url: str) -> Optional[dict]:
        """Get JSON from API endpoint with circuit breakers"""
        import json
        try:
            delay = random.uniform(*self.delay_range) 
            time.sleep(delay)
            
            content = self.client.get(url)
            
            if content:
                return json.loads(content)
            
            return None
            
        except CircuitBreakerOpen as e:
            logger.error(f"Circuit breaker OPEN for {url}: {e}")
            return None
        except Exception as e:
            logger.error(f"Error fetching JSON from {url}: {e}")
            return None

def clean_text(text: str) -> str:
    """Clean and normalize text"""
    if not text:
        return ""
    return text.strip().replace('\n', ' ').replace('\r', ' ')

def extract_fighter_id_from_url(url: str) -> str:
    """Extract fighter ID from UFCStats URL"""
    return url.split('/')[-1] if '/' in url else url

def parse_time_to_seconds(time_str: str) -> Optional[int]:
    """Convert MM:SS to total seconds"""
    try:
        if ':' in time_str:
            minutes, seconds = map(int, time_str.split(':'))
            return minutes * 60 + seconds
        return int(time_str)
    except:
        return None
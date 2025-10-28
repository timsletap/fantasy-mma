"""
Resilient HTTP client with circuit breaker and retry logic
"""
import asyncio
import time
import random
from typing import Optional, Dict, Any
from enum import Enum
from datetime import datetime, timedelta
from requests.adapters import HTTPAdapter
from requests import Session, RequestException
from urllib3.util.retry import Retry
from src.utils.logger import get_logger

logger = get_logger()


class CircuitState(Enum):
    CLOSED = "closed"      # Normal operation
    OPEN = "open"          # Failing, reject requests
    HALF_OPEN = "half_open"  # Testing if recovered


class CircuitBreakerOpen(Exception):
    """Exception raised when circuit breaker is open"""
    pass


class ResilientHTTPClient:
    """
    Resilient HTTP client with:
    - Circuit breaker pattern
    - Exponential backoff retries
    - Request deduplication
    - User-Agent rotation
    - Response validation
    """
    
    def __init__(
        self,
        max_retries: int = 5,
        backoff_factor: float = 2.0,
        timeout: int = 30,
        circuit_breaker_threshold: int = 5,
        recovery_timeout: int = 300
    ):
        self.max_retries = max_retries
        self.backoff_factor = backoff_factor
        self.timeout = timeout
        self.circuit_breaker_threshold = circuit_breaker_threshold
        self.recovery_timeout = recovery_timeout
        
        # Circuit breaker state
        self.failure_count = 0
        self.circuit_state = CircuitState.CLOSED
        self.circuit_open_until = None
        
        # User agent rotation
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        ]
        
        # Create session with connection pooling
        self.session = Session()
        retry_strategy = Retry(
            total=max_retries,
            backoff_factor=backoff_factor,
            status_forcelist=[500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "OPTIONS"]
        )
        adapter = HTTPAdapter(
            max_retries=retry_strategy,
            pool_connections=10,
            pool_maxsize=20
        )
        self.session.mount('http://', adapter)
        self.session.mount('https://', adapter)
    
    def get(self, url: str, **kwargs) -> Optional[bytes]:
        """
        Resilient GET request with circuit breaker and retries
        """
        # Check circuit breaker
        if self.circuit_state == CircuitState.OPEN:
            if self.circuit_open_until and datetime.now() < self.circuit_open_until:
                logger.warning(f"Circuit breaker is OPEN for {url}")
                raise CircuitBreakerOpen(f"Circuit breaker is open")
            else:
                # Try transitioning to half-open
                logger.info("Attempting to transition from OPEN to HALF_OPEN")
                self.circuit_state = CircuitState.HALF_OPEN
                self.failure_count = 0
        
        try:
            # Rotate user agent
            headers = kwargs.get('headers', {})
            headers['User-Agent'] = random.choice(self.user_agents)
            kwargs['headers'] = headers
            kwargs['timeout'] = self.timeout
            
            response = self.session.get(url, **kwargs)
            
            # Validate response
            if not self._validate_response(response):
                raise ValueError("Response validation failed")
            
            # Success - reset circuit breaker if needed
            if self.circuit_state == CircuitState.HALF_OPEN:
                logger.info("Circuit breaker recovered, transitioning to CLOSED")
                self.circuit_state = CircuitState.CLOSED
            
            self.failure_count = 0
            
            return response.content
            
        except (RequestException, ValueError) as e:
            self.failure_count += 1
            logger.error(f"Request failed (attempt {self.failure_count}/{self.max_retries}): {e}")
            
            # Trip circuit breaker if threshold exceeded
            if self.failure_count >= self.circuit_breaker_threshold:
                self._open_circuit_breaker()
                raise CircuitBreakerOpen("Too many failures, circuit opened")
            
            # Raise exception for caller to handle retry if needed
            raise
    
    def _validate_response(self, response) -> bool:
        """Validate that response contains expected content"""
        if response.status_code != 200:
            logger.warning(f"Received non-200 status code: {response.status_code}")
            return False
        
        # Check content length (avoid empty responses)
        if len(response.content) < 100:
            logger.warning("Response too short")
            return False
        
        # Check for common error indicators
        error_indicators = [
            b'404 Not Found',
            b'Access Denied',
            b'Rate Limit Exceeded'
        ]
        
        for indicator in error_indicators:
            if indicator in response.content:
                logger.warning(f"Error indicator found: {indicator}")
                return False
        
        return True
    
    def _open_circuit_breaker(self):
        """Open the circuit breaker"""
        self.circuit_state = CircuitState.OPEN
        self.circuit_open_until = datetime.now() + timedelta(seconds=self.recovery_timeout)
        logger.error(f"Circuit breaker OPENED for {self.recovery_timeout}s")


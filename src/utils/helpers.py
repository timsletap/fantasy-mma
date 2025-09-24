import requests
import time
import random
from bs4 import BeautifulSoup
from typing import Optional

class HTTPHelper:
    def __init__(self, delay_range=(1.5, 3.0)):
        self.delay_range = delay_range
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
    
    def get_soup(self, url: str) -> Optional[BeautifulSoup]:
        """Get BeautifulSoup object from URL with rate limiting"""
        try:
            # Random delay to be respectful
            delay = random.uniform(*self.delay_range)
            time.sleep(delay)
            
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            return BeautifulSoup(response.content, 'html.parser')
            
        except requests.RequestException as e:
            print(f"Error fetching {url}: {e}")
            return None
    
    def get_json(self, url: str) -> Optional[dict]:
        """Get JSON from API endpoint"""
        try:
            delay = random.uniform(*self.delay_range) 
            time.sleep(delay)
            
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            return response.json()
            
        except requests.RequestException as e:
            print(f"Error fetching {url}: {e}")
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
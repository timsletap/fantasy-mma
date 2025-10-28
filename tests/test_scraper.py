"""
Tests for scraping functionality
"""
import pytest
from unittest.mock import Mock, patch, MagicMock
from bs4 import BeautifulSoup
from src.extractors.ufc_stats_scraper import UFCStatsScraper
from src.utils.http_client import CircuitBreakerOpen


class TestUFCStatsScraper:
    """Tests for UFCStats scraper"""
    
    def test_scraper_initialization(self):
        """Test scraper initialization"""
        scraper = UFCStatsScraper()
        assert scraper.base_url == "http://ufcstats.com"
        assert scraper.http is not None
    
    @patch('src.utils.helpers.HTTPHelper.get_soup')
    def test_get_recent_events_success(self, mock_get_soup):
        """Test successfully getting recent events"""
        # Mock HTML response
        html = """
        <html>
            <table>
                <tr><th>Event</th><th>Date</th><th>Location</th></tr>
                <tr>
                    <td><a href="/event-details/abc123">UFC 300</a></td>
                    <td>2024-04-13</td>
                    <td>Las Vegas, NV</td>
                </tr>
            </table>
        </html>
        """
        mock_soup = BeautifulSoup(html, 'html.parser')
        mock_get_soup.return_value = mock_soup
        
        scraper = UFCStatsScraper()
        events = scraper.get_recent_events(limit=1)
        
        assert len(events) == 1
        assert events[0].event_id == "abc123"
        assert events[0].event_name == "UFC 300"
    
    @patch('src.utils.helpers.HTTPHelper.get_soup')
    def test_get_recent_events_empty(self, mock_get_soup):
        """Test getting events when no data"""
        mock_get_soup.return_value = None
        
        scraper = UFCStatsScraper()
        events = scraper.get_recent_events()
        
        assert len(events) == 0
    
    @patch('src.utils.helpers.HTTPHelper.get_soup')
    def test_circuit_breaker_handling(self, mock_get_soup):
        """Test circuit breaker handling"""
        # Mock circuit breaker exception
        mock_get_soup.side_effect = CircuitBreakerOpen("Circuit breaker is open")
        
        scraper = UFCStatsScraper()
        events = scraper.get_recent_events()
        
        assert len(events) == 0
    
    def test_get_fighter_details_empty(self):
        """Test getting fighter details when page is empty"""
        scraper = UFCStatsScraper()
        
        with patch.object(scraper.http, 'get_soup', return_value=None):
            fighter = scraper.get_fighter_details("test123")
            assert fighter is None
    
    @patch('src.utils.helpers.HTTPHelper.get_soup')
    def test_get_fighter_details_success(self, mock_get_soup):
        """Test successfully getting fighter details"""
        html = """
        <html>
            <span class="b-content__title-highlight">Jon Jones</span>
            <ul>
                <li class="b-list__box-list-item">Height: 6'4"</li>
                <li class="b-list__box-list-item">Reach: 84"</li>
                <li class="b-list__box-list-item">Stance: Orthodox</li>
            </ul>
        </html>
        """
        mock_soup = BeautifulSoup(html, 'html.parser')
        mock_get_soup.return_value = mock_soup
        
        scraper = UFCStatsScraper()
        fighter = scraper.get_fighter_details("jon-jones")
        
        assert fighter is not None
        assert fighter.full_name == "Jon Jones"
        # Height and reach would be parsed correctly


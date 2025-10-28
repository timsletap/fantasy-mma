"""
Tests for API endpoints
"""
import pytest
from fastapi import status


class TestHealthEndpoints:
    """Tests for health check endpoints"""
    
    def test_health_check(self, client):
        """Test basic health check"""
        response = client.get("/health")
        assert response.status_code == status.HTTP_200_OK
        assert response.json()["status"] == "healthy"
    
    def test_liveness_check(self, client):
        """Test liveness check"""
        response = client.get("/health/live")
        assert response.status_code == status.HTTP_200_OK
        assert response.json()["status"] == "alive"


class TestFighterEndpoints:
    """Tests for fighter endpoints"""
    
    def test_list_fighters_empty(self, client):
        """Test listing fighters when database is empty"""
        response = client.get("/v1/fighters")
        assert response.status_code == status.HTTP_200_OK
        assert len(response.json()["data"]) == 0
    
    def test_list_fighters_with_data(self, client, db_session, sample_fighter_data):
        """Test listing fighters with data"""
        from src.models.fighter import Fighter
        
        fighter = Fighter(**sample_fighter_data)
        db_session.add(fighter)
        db_session.commit()
        
        response = client.get("/v1/fighters")
        assert response.status_code == status.HTTP_200_OK
        assert len(response.json()["data"]) >= 1
        assert response.json()["data"][0]["fighter_id"] == "test_fighter_123"
    
    def test_get_fighter_not_found(self, client):
        """Test getting non-existent fighter"""
        response = client.get("/v1/fighters/nonexistent")
        assert response.status_code == status.HTTP_404_NOT_FOUND
    
    def test_get_fighter_success(self, client, db_session, sample_fighter_data):
        """Test getting fighter successfully"""
        from src.models.fighter import Fighter
        
        fighter = Fighter(**sample_fighter_data)
        db_session.add(fighter)
        db_session.commit()
        
        response = client.get(f"/v1/fighters/{sample_fighter_data['fighter_id']}")
        assert response.status_code == status.HTTP_200_OK
        assert response.json()["fighter_id"] == "test_fighter_123"
        assert response.json()["full_name"] == "Test Fighter"
    
    def test_list_fighters_with_filter(self, client, db_session, sample_fighter_data):
        """Test filtering fighters by weight class"""
        from src.models.fighter import Fighter
        
        fighter = Fighter(**sample_fighter_data)
        db_session.add(fighter)
        db_session.commit()
        
        response = client.get("/v1/fighters?weight_class=Lightweight")
        assert response.status_code == status.HTTP_200_OK
        assert len(response.json()["data"]) >= 1


class TestEventEndpoints:
    """Tests for event endpoints"""
    
    def test_list_events_empty(self, client):
        """Test listing events when database is empty"""
        response = client.get("/v1/events")
        assert response.status_code == status.HTTP_200_OK
        assert len(response.json()["data"]) == 0
    
    def test_list_events_with_data(self, client, db_session, sample_event_data):
        """Test listing events with data"""
        from src.models.event import Event
        
        event = Event(**sample_event_data)
        db_session.add(event)
        db_session.commit()
        
        response = client.get("/v1/events")
        assert response.status_code == status.HTTP_200_OK
        assert len(response.json()["data"]) >= 1
    
    def test_get_event_not_found(self, client):
        """Test getting non-existent event"""
        response = client.get("/v1/events/nonexistent")
        assert response.status_code == status.HTTP_404_NOT_FOUND
    
    def test_get_event_success(self, client, db_session, sample_event_data):
        """Test getting event successfully"""
        from src.models.event import Event
        
        event = Event(**sample_event_data)
        db_session.add(event)
        db_session.commit()
        
        response = client.get(f"/v1/events/{sample_event_data['event_id']}")
        assert response.status_code == status.HTTP_200_OK
        assert response.json()["event_id"] == "test_event_123"


class TestSearchEndpoint:
    """Tests for search endpoint"""
    
    def test_search_fighters(self, client, db_session, sample_fighter_data):
        """Test searching fighters"""
        from src.models.fighter import Fighter
        
        fighter = Fighter(**sample_fighter_data)
        db_session.add(fighter)
        db_session.commit()
        
        response = client.get("/v1/search?q=Test&type=fighters")
        assert response.status_code == status.HTTP_200_OK
        assert len(response.json()["fighters"]) >= 1
    
    def test_search_events(self, client, db_session, sample_event_data):
        """Test searching events"""
        from src.models.event import Event
        
        event = Event(**sample_event_data)
        db_session.add(event)
        db_session.commit()
        
        response = client.get("/v1/search?q=Test&type=events")
        assert response.status_code == status.HTTP_200_OK
        assert len(response.json()["events"]) >= 1


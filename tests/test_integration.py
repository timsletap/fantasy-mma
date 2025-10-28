"""
Integration tests for the complete system
"""
import pytest
from datetime import date
from src.models.fighter import Fighter
from src.models.event import Event
from src.models.fight import Fight


class TestFullWorkflow:
    """Integration tests for full workflows"""
    
    def test_complete_fighter_to_event_workflow(self, client, db_session):
        """Test complete workflow from creating fighters to events to fights"""
        # 1. Create fighters
        fighter_a = Fighter(
            fighter_id="fighter_a",
            full_name="Fighter A",
            wins=10,
            losses=2
        )
        fighter_b = Fighter(
            fighter_id="fighter_b",
            full_name="Fighter B",
            wins=8,
            losses=4
        )
        db_session.add(fighter_a)
        db_session.add(fighter_b)
        
        # 2. Create event
        event = Event(
            event_id="test_event",
            event_name="UFC Test Event",
            event_date=date(2024, 12, 31),
            promotion="UFC"
        )
        db_session.add(event)
        db_session.commit()
        
        # 3. Create fight
        fight = Fight(
            fight_id="test_fight",
            event_id="test_event",
            fighter_a_id="fighter_a",
            fighter_b_id="fighter_b",
            winner_id="fighter_a",
            method="KO/TKO",
            round_num=2,
            time_seconds=180
        )
        db_session.add(fight)
        db_session.commit()
        
        # 4. Verify via API
        # Get event
        response = client.get("/v1/events/test_event")
        assert response.status_code == 200
        
        # Get fighters
        response = client.get("/v1/fighters/fighter_a")
        assert response.status_code == 200
        assert response.json()["wins"] == 10
        
        response = client.get("/v1/fighters/fighter_b")
        assert response.status_code == 200
        assert response.json()["wins"] == 8
    
    def test_search_integration(self, client, db_session):
        """Test search across fighters and events"""
        # Create test data
        fighter = Fighter(
            fighter_id="search_test",
            full_name="Search Fighter",
            weight_class="Lightweight"
        )
        event = Event(
            event_id="search_event",
            event_name="UFC Search Test Event"
        )
        db_session.add(fighter)
        db_session.add(event)
        db_session.commit()
        
        # Search for fighter
        response = client.get("/v1/search?q=Search")
        assert response.status_code == 200
        assert len(response.json()["fighters"]) >= 1
        assert len(response.json()["events"]) >= 1
    
    def test_pagination_integration(self, client, db_session):
        """Test pagination works correctly"""
        # Create multiple fighters
        for i in range(25):
            fighter = Fighter(
                fighter_id=f"fighter_{i}",
                full_name=f"Fighter {i}"
            )
            db_session.add(fighter)
        db_session.commit()
        
        # Get first page
        response = client.get("/v1/fighters?page=1&page_size=20")
        assert response.status_code == 200
        assert len(response.json()["data"]) == 20
        assert response.json()["page"] == 1
        assert response.json()["total"] == 25
        
        # Get second page
        response = client.get("/v1/fighters?page=2&page_size=20")
        assert response.status_code == 200
        assert len(response.json()["data"]) == 5
        assert response.json()["page"] == 2


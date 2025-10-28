"""
Tests for database models
"""
import pytest
from datetime import date, datetime
from src.models.fighter import Fighter
from src.models.event import Event
from src.models.fight import Fight, FightStats


class TestFighterModel:
    """Tests for Fighter model"""
    
    def test_create_fighter(self, db_session, sample_fighter_data):
        """Test creating a fighter"""
        fighter = Fighter(**sample_fighter_data)
        db_session.add(fighter)
        db_session.commit()
        
        assert fighter.fighter_id == "test_fighter_123"
        assert fighter.full_name == "Test Fighter"
        assert fighter.height_cm == 180
    
    def test_fighter_constraints(self, db_session):
        """Test fighter model constraints"""
        # Test invalid height
        fighter = Fighter(
            fighter_id="test_1",
            full_name="Test",
            height_cm=300  # Invalid
        )
        db_session.add(fighter)
        
        # Should raise error on commit
        with pytest.raises(Exception):
            db_session.commit()
        
        db_session.rollback()
    
    def test_fighter_timestamps(self, db_session, sample_fighter_data):
        """Test that timestamps are automatically set"""
        fighter = Fighter(**sample_fighter_data)
        db_session.add(fighter)
        db_session.commit()
        
        assert fighter.created_at is not None
        assert fighter.updated_at is not None


class TestEventModel:
    """Tests for Event model"""
    
    def test_create_event(self, db_session, sample_event_data):
        """Test creating an event"""
        event = Event(**sample_event_data)
        db_session.add(event)
        db_session.commit()
        
        assert event.event_id == "test_event_123"
        assert event.event_name == "UFC Test Event"
        assert event.promotion == "UFC"


class TestFightModel:
    """Tests for Fight model"""
    
    def test_create_fight(self, db_session):
        """Test creating a fight"""
        from src.models.fight import Fight
        
        # Create fighters first
        fighter_a = Fighter(
            fighter_id="fighter_a",
            full_name="Fighter A"
        )
        fighter_b = Fighter(
            fighter_id="fighter_b",
            full_name="Fighter B"
        )
        db_session.add(fighter_a)
        db_session.add(fighter_b)
        db_session.commit()
        
        # Create event
        event = Event(
            event_id="test_event",
            event_name="Test Event"
        )
        db_session.add(event)
        db_session.commit()
        
        # Create fight
        fight = Fight(
            fight_id="test_fight",
            event_id="test_event",
            fighter_a_id="fighter_a",
            fighter_b_id="fighter_b",
            winner_id="fighter_a",
            method="KO/TKO",
            round_num=3,
            time_seconds=180
        )
        db_session.add(fight)
        db_session.commit()
        
        assert fight.fight_id == "test_fight"
        assert fight.winner_id == "fighter_a"
    
    def test_fight_constraints(self, db_session):
        """Test fight model constraints"""
        # Create minimum required data
        fighter = Fighter(fighter_id="test", full_name="Test")
        db_session.add(fighter)
        event = Event(event_id="test_event", event_name="Test")
        db_session.add(event)
        db_session.commit()
        
        # Test: Fighter A cannot be same as Fighter B
        fight = Fight(
            fight_id="test",
            event_id="test_event",
            fighter_a_id="test",
            fighter_b_id="test",  # Same as fighter A
            winner_id="test"
        )
        db_session.add(fight)
        
        with pytest.raises(Exception):
            db_session.commit()
        
        db_session.rollback()


"""
Pytest configuration and fixtures
"""
import pytest
import asyncio
from typing import AsyncGenerator
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from src.models.database import Base, get_db
from src.api.main import app
from config.settings import settings


# Test database URL (in-memory SQLite)
TEST_DATABASE_URL = "sqlite:///:memory:"

# Create test engine
test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

# Create test session
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


@pytest.fixture(scope="function")
def db_session():
    """Create database session for each test"""
    # Create tables
    Base.metadata.create_all(bind=test_engine)
    
    # Create session
    session = TestingSessionLocal()
    
    try:
        yield session
    finally:
        session.close()
        # Drop tables
        Base.metadata.drop_all(bind=test_engine)


@pytest.fixture(scope="function")
def client(db_session):
    """Create test client with database dependency override"""
    def override_get_db():
        try:
            yield db_session
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db
    
    with TestClient(app) as test_client:
        yield test_client
    
    app.dependency_overrides.clear()


@pytest.fixture
def sample_fighter_data():
    """Sample fighter data for testing"""
    return {
        "fighter_id": "test_fighter_123",
        "full_name": "Test Fighter",
        "nickname": "Test Man",
        "height_cm": 180,
        "reach_cm": 190,
        "weight_class": "Lightweight",
        "country": "United States",
        "stance": "Orthodox",
        "wins": 10,
        "losses": 5,
        "draws": 0
    }


@pytest.fixture
def sample_event_data():
    """Sample event data for testing"""
    from datetime import date
    return {
        "event_id": "test_event_123",
        "event_name": "UFC Test Event",
        "event_date": date(2024, 12, 31),
        "location": "Las Vegas, Nevada",
        "venue": "T-Mobile Arena",
        "city": "Las Vegas",
        "state": "Nevada",
        "country": "United States",
        "promotion": "UFC"
    }


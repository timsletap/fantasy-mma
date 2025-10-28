"""
Event model with SQLAlchemy ORM
"""
from sqlalchemy import Column, String, Integer, Date, DateTime, Index
from src.models.database import Base
from datetime import datetime


class Event(Base):
    """Event model for MMA events"""
    
    __tablename__ = "events"
    
    # Primary fields
    event_id = Column(String(100), primary_key=True)
    event_name = Column(String(200), nullable=False)
    event_date = Column(Date)
    
    # Location
    location = Column(String(200))
    venue = Column(String(200))
    city = Column(String(100))
    state = Column(String(100))
    country = Column(String(100))
    promotion = Column(String(50), default='UFC', nullable=False)
    
    # Metadata
    source = Column(String(50), default='ufcstats')
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Note: Full-text search handled via PostgreSQL functions in queries
    
    # Indexes
    __table_args__ = (
        Index('idx_events_date', 'event_date'),
        Index('idx_events_promotion', 'promotion'),
    )
    
    def __repr__(self):
        return f"<Event(event_id='{self.event_id}', name='{self.event_name}')>"


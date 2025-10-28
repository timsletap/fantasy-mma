"""
Fighter model with SQLAlchemy ORM
"""
from sqlalchemy import Column, String, Integer, Date, DateTime, CheckConstraint, Index, Text
from src.models.database import Base
from datetime import datetime


class Fighter(Base):
    """Fighter model with physical stats and record"""
    
    __tablename__ = "fighters"
    
    # Primary fields
    fighter_id = Column(String(100), primary_key=True)
    full_name = Column(String(200), nullable=False)
    nickname = Column(String(100))
    
    # Physical stats
    height_cm = Column(Integer, CheckConstraint('height_cm >= 140 AND height_cm <= 230'))
    reach_cm = Column(Integer, CheckConstraint('reach_cm >= 150 AND reach_cm <= 250'))
    weight_class = Column(String(50))
    country = Column(String(100))
    stance = Column(String(20))
    birth_date = Column(Date)
    
    # Record
    wins = Column(Integer, default=0, CheckConstraint('wins >= 0'))
    losses = Column(Integer, default=0, CheckConstraint('losses >= 0'))
    draws = Column(Integer, default=0, CheckConstraint('draws >= 0'))
    
    # Metadata
    source = Column(String(50), default='ufcstats')
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Note: Full-text search will be handled via PostgreSQL functions in queries
    # The search_vector column will be created via database migration/triggers
    
    # Indexes
    __table_args__ = (
        Index('idx_fighters_name', 'full_name'),
        Index('idx_fighters_weight_class', 'weight_class'),
        Index('idx_fighters_country', 'country'),
        Index('idx_fighters_updated', 'updated_at'),
    )
    
    def __repr__(self):
        return f"<Fighter(fighter_id='{self.fighter_id}', name='{self.full_name}')>"


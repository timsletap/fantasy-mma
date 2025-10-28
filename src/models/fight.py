"""
Fight and FightStats models with SQLAlchemy ORM
"""
from sqlalchemy import Column, String, Integer, Boolean, DateTime, ForeignKey, CheckConstraint, Index
from sqlalchemy.orm import relationship, Mapped, mapped_column
from src.models.database import Base
from datetime import datetime
from typing import Optional


class Fight(Base):
    """Fight model linking fighters and events"""
    
    __tablename__ = "fights"
    
    # Primary fields
    fight_id = Column(String(100), primary_key=True)
    event_id = Column(String(100), ForeignKey('events.event_id', ondelete='CASCADE'), nullable=False)
    
    # Fighters
    fighter_a_id = Column(String(100), ForeignKey('fighters.fighter_id'), nullable=False)
    fighter_b_id = Column(String(100), ForeignKey('fighters.fighter_id'), nullable=False)
    winner_id = Column(String(100), ForeignKey('fighters.fighter_id'))
    
    # Fight details
    weight_class = Column(String(50))
    is_title_fight = Column(Boolean, default=False)
    is_main_event = Column(Boolean, default=False)  
    fight_order = Column(Integer)  # 1 = main event
    
    # Result
    method = Column(String(100))
    method_detail = Column(String(200))
    round_num = Column(Integer, CheckConstraint('round_num IS NULL OR (round_num >= 1 AND round_num <= 5)'))
    time_seconds = Column(Integer, CheckConstraint('time_seconds IS NULL OR (time_seconds >= 0 AND time_seconds <= 1500)'))
    
    # Metadata
    source = Column(String(50), default='ufcstats')
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    event = relationship("Event", backref="fights")
    fighter_a = relationship("Fighter", foreign_keys=[fighter_a_id], backref="fights_as_fighter_a")
    fighter_b = relationship("Fighter", foreign_keys=[fighter_b_id], backref="fights_as_fighter_b")
    winner = relationship("Fighter", foreign_keys=[winner_id])
    
    # Constraints and Indexes combined
    __table_args__ = (
        Index('idx_fights_event', 'event_id'),
        Index('idx_fights_fighter_a', 'fighter_a_id'),
        Index('idx_fights_fighter_b', 'fighter_b_id'),
        Index('idx_fights_winner', 'winner_id'),
        Index('idx_fights_title', 'is_title_fight'),
        Index('idx_fights_updated', 'updated_at'),
    )
    
    def __repr__(self):
        return f"<Fight(fight_id='{self.fight_id}')>"


class FightStats(Base):
    """Detailed fight statistics for each fighter"""
    
    __tablename__ = "fight_stats"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    fight_id = Column(String(100), ForeignKey('fights.fight_id', ondelete='CASCADE'), nullable=False)
    fighter_id = Column(String(100), ForeignKey('fighters.fighter_id'), nullable=False)
    
    # Striking stats
    knockdowns = Column(Integer, default=0)
    sig_strikes_landed = Column(Integer, default=0)
    sig_strikes_attempted = Column(Integer, default=0)
    total_strikes_landed = Column(Integer, default=0)
    total_strikes_attempted = Column(Integer, default=0)
    
    # Strikes by position
    head_strikes_landed = Column(Integer, default=0)
    head_strikes_attempted = Column(Integer, default=0)
    body_strikes_landed = Column(Integer, default=0)
    body_strikes_attempted = Column(Integer, default=0)
    leg_strikes_landed = Column(Integer, default=0)
    leg_strikes_attempted = Column(Integer, default=0)
    
    # Strikes by distance
    distance_strikes_landed = Column(Integer, default=0)
    distance_strikes_attempted = Column(Integer, default=0)
    clinch_strikes_landed = Column(Integer, default=0)
    clinch_strikes_attempted = Column(Integer, default=0)
    ground_strikes_landed = Column(Integer, default=0)
    ground_strikes_attempted = Column(Integer, default=0)
    
    # Grappling stats
    takedowns_landed = Column(Integer, default=0)
    takedowns_attempted = Column(Integer, default=0)
    takedowns_defended = Column(Integer, default=0)
    submission_attempts = Column(Integer, default=0)
    reversals = Column(Integer, default=0)
    control_time_seconds = Column(Integer, default=0)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Constraints and Indexes
    __table_args__ = (
        Index('fight_stats_unique', 'fight_id', 'fighter_id', unique=True),
        Index('idx_fight_stats_fight', 'fight_id'),
        Index('idx_fight_stats_fighter', 'fighter_id'),
    )
    
    def __repr__(self):
        return f"<FightStats(fight_id='{self.fight_id}', fighter_id='{self.fighter_id}')>"


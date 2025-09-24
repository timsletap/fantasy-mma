from dataclasses import dataclass
from typing import Optional, List
from datetime import date

@dataclass
class Fighter:
    fighter_id: str
    full_name: str
    nickname: Optional[str] = None
    height_cm: Optional[int] = None
    reach_cm: Optional[int] = None
    weight_class: Optional[str] = None
    country: Optional[str] = None
    stance: Optional[str] = None
    wins: Optional[int] = None
    losses: Optional[int] = None
    
@dataclass
class Event:
    event_id: str
    event_name: str
    event_date: Optional[date] = None
    location: Optional[str] = None
    promotion: str = "UFC"

@dataclass 
class Fight:
    fight_id: str
    event_id: str
    fighter_a_id: str
    fighter_b_id: str
    winner_id: Optional[str] = None
    method: Optional[str] = None
    method_detail: Optional[str] = None
    round_num: Optional[int] = None
    time_seconds: Optional[int] = None

@dataclass
class FightStats:
    fight_id: str
    fighter_id: str
    knockdowns: int = 0
    sig_strikes_landed: int = 0
    sig_strikes_attempted: int = 0
    takedowns_landed: int = 0
    takedowns_attempted: int = 0
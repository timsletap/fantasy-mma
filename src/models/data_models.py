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
    draws: Optional[int] = None

    # Career statistics
    record: Optional[str] = None  # "W-L-D" format
    dob: Optional[str] = None

    # Striking statistics
    slpm: Optional[float] = None  # Significant Strikes Landed per Minute
    str_acc: Optional[float] = None  # Significant Strike Accuracy (%)
    sapm: Optional[float] = None  # Significant Strikes Absorbed per Minute
    str_def: Optional[float] = None  # Significant Strike Defense (%)

    # Grappling statistics
    td_avg: Optional[float] = None  # Average Takedowns Landed per 15 minutes
    td_acc: Optional[float] = None  # Takedown Accuracy (%)
    td_def: Optional[float] = None  # Takedown Defense (%)
    sub_avg: Optional[float] = None  # Average Submissions Attempted per 15 minutes
    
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
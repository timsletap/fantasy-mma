"""
Search API endpoints
"""
from fastapi import APIRouter, Query
from sqlalchemy.orm import Session
from sqlalchemy import select, or_
from typing import Optional, List
from datetime import date
from src.models.database import get_db
from src.models.fighter import Fighter
from src.models.event import Event
from pydantic import BaseModel

router = APIRouter()


class FighterResponse(BaseModel):
    """Fighter response model"""
    fighter_id: str
    full_name: str
    nickname: Optional[str]
    weight_class: Optional[str]
    country: Optional[str]

    class Config:
        from_attributes = True


class EventResponse(BaseModel):
    """Event response model"""
    event_id: str
    event_name: str
    event_date: Optional[date]

    class Config:
        from_attributes = True


class SearchResponse(BaseModel):
    """Search results response"""
    fighters: List[FighterResponse]
    events: List[EventResponse]


@router.get("/search", response_model=SearchResponse)
async def search(
    q: str = Query(..., min_length=2, description="Search query"),
    type: Optional[str] = Query(None, description="Filter: fighters, events, all"),
    limit: int = Query(10, ge=1, le=50)
):
    """
    Global search endpoint
    
    Searches fighters and events using PostgreSQL full-text search.
    """
    db: Session = next(get_db())
    
    results = {
        'fighters': [],
        'events': []
    }
    
    search_term = f"%{q}%"
    
    # Search fighters
    if type in [None, 'fighters', 'all']:
        fighter_query = select(Fighter).where(
            Fighter.full_name.ilike(search_term)
        ).limit(limit)
        
        fighter_result = db.execute(fighter_query)
        results['fighters'] = [FighterResponse.from_orm(f) for f in fighter_result.scalars().all()]
    
    # Search events
    if type in [None, 'events', 'all']:
        event_query = select(Event).where(
            Event.event_name.ilike(search_term)
        ).order_by(Event.event_date.desc()).limit(limit)
        
        event_result = db.execute(event_query)
        results['events'] = [EventResponse.from_orm(e) for e in event_result.scalars().all()]
    
    return SearchResponse(**results)


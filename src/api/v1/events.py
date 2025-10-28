"""
Events API endpoints with Redis caching
"""
from fastapi import APIRouter, Query, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select, func, and_
from typing import Optional, List
from datetime import datetime, date, timedelta
from src.models.database import get_db
from src.models.event import Event
from src.models.fight import Fight
from src.models.fighter import Fighter
from src.utils.cache import cache_service
from pydantic import BaseModel

router = APIRouter()


class EventResponse(BaseModel):
    """Event response model"""
    event_id: str
    event_name: str
    event_date: Optional[date]
    location: Optional[str]
    venue: Optional[str]
    city: Optional[str]
    state: Optional[str]
    country: Optional[str]
    promotion: str

    class Config:
        from_attributes = True


class EventListResponse(BaseModel):
    """Paginated event list response"""
    data: List[EventResponse]
    page: int
    page_size: int
    total: int
    total_pages: int


@router.get("/events", response_model=EventListResponse)
async def list_events(
    status: str = Query("all", description="Filter: upcoming, recent, all"),
    promotion: str = Query("UFC", description="Filter by promotion"),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100)
):
    """
    Get list of MMA events
    
    Status options:
    - upcoming: Events scheduled for future
    - recent: Events in past 30 days
    - all: All events
    Cached for 30 minutes.
    """
    # Build cache key
    cache_key = f"event:list:{status}:{promotion}:{page}:{page_size}"
    
    # Try cache
    cached = await cache_service.get(cache_key)
    if cached:
        return EventListResponse(**cached)
    
    db: Session = next(get_db())
    
    # Build query
    query = select(Event).where(Event.promotion == promotion)
    
    # Apply status filter
    if status == "upcoming":
        query = query.where(Event.event_date > date.today())
        query = query.order_by(Event.event_date.asc())
    elif status == "recent":
        thirty_days_ago = datetime.now().date() - timedelta(days=30)
        query = query.where(Event.event_date >= thirty_days_ago)
        query = query.order_by(Event.event_date.desc())
    else:
        query = query.order_by(Event.event_date.desc())
    
    # Get total count
    count_query = select(func.count(Event.event_id)).where(Event.promotion == promotion)
    total = db.scalar(count_query)
    
    # Paginate
    offset = (page - 1) * page_size
    query = query.offset(offset).limit(page_size)
    
    # Execute query
    result = db.execute(query)
    events = result.scalars().all()
    
    total_pages = (total + page_size - 1) // page_size if total > 0 else 0
    
    response = EventListResponse(
        data=[EventResponse.from_orm(e) for e in events],
        page=page,
        page_size=page_size,
        total=total,
        total_pages=total_pages
    )
    
    # Cache response
    await cache_service.set(
        cache_key,
        response.dict(),
        ttl=cache_service.TTLS['event_list']
    )
    
    return response


@router.get("/events/{event_id}", response_model=EventResponse)
async def get_event(event_id: str):
    """
    Get detailed event information by ID
    Cached for 4 hours.
    """
    # Try cache
    cache_key = f"event:detail:{event_id}"
    cached = await cache_service.get(cache_key)
    if cached:
        return EventResponse(**cached)
    
    db: Session = next(get_db())
    
    event = db.get(Event, event_id)
    
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    
    response = EventResponse.from_orm(event)
    
    # Cache response
    await cache_service.set(
        cache_key,
        response.dict(),
        ttl=cache_service.TTLS['event_detail']
    )
    
    return response


@router.get("/events/upcoming/next", response_model=EventResponse)
async def get_next_event():
    """
    Get the next upcoming UFC event
    Cached for 15 minutes.
    """
    # Try cache
    cache_key = "events:upcoming:next"
    cached = await cache_service.get(cache_key)
    if cached:
        return EventResponse(**cached)
    
    db: Session = next(get_db())
    
    query = select(Event).where(
        and_(
            Event.event_date > date.today(),
            Event.promotion == "UFC"
        )
    ).order_by(Event.event_date.asc()).limit(1)
    
    result = db.execute(query)
    event = result.scalar_one_or_none()
    
    if not event:
        raise HTTPException(status_code=404, detail="No upcoming events found")
    
    response = EventResponse.from_orm(event)
    
    # Cache response
    await cache_service.set(
        cache_key,
        response.dict(),
        ttl=cache_service.TTLS['upcoming_events']
    )
    
    return response


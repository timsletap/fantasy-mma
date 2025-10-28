"""
Fighters API endpoints with Redis caching
"""
from fastapi import APIRouter, Query, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select, func, or_
from typing import Optional, List
from src.models.database import get_db
from src.models.fighter import Fighter
from src.models.fight import Fight
from src.utils.cache import cache_service
from pydantic import BaseModel
import hashlib

router = APIRouter()


class FighterResponse(BaseModel):
    """Fighter response model"""
    fighter_id: str
    full_name: str
    nickname: Optional[str]
    height_cm: Optional[int]
    reach_cm: Optional[int]
    weight_class: Optional[str]
    country: Optional[str]
    stance: Optional[str]
    wins: int
    losses: int
    draws: int

    class Config:
        from_attributes = True


class FighterListResponse(BaseModel):
    """Paginated fighter list response"""
    data: List[FighterResponse]
    page: int
    page_size: int
    total: int
    total_pages: int


@router.get("/fighters", response_model=FighterListResponse)
async def list_fighters(
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(20, ge=1, le=100, description="Items per page"),
    weight_class: Optional[str] = Query(None, description="Filter by weight class"),
    country: Optional[str] = Query(None, description="Filter by country"),
    search: Optional[str] = Query(None, description="Search by name"),
    sort_by: str = Query("full_name", description="Sort field"),
    sort_order: str = Query("asc", description="Sort order: asc or desc")
):
    """
    Get paginated list of fighters
    
    Supports filtering by weight class and country, search by name,
    and various sorting options.
    Cached for 1 hour.
    """
    # Build cache key from filters
    filter_str = f"{weight_class or ''}:{country or ''}:{search or ''}:{sort_by}:{sort_order}"
    cache_key = f"fighter:list:{page}:{page_size}:{filter_str}"
    
    # Try to get from cache
    cached = await cache_service.get(cache_key)
    if cached:
        return FighterListResponse(**cached)
    
    db: Session = next(get_db())
    
    # Build query
    query = select(Fighter)
    
    # Apply filters
    if weight_class:
        query = query.where(Fighter.weight_class == weight_class)
    if country:
        query = query.where(Fighter.country == country)
    if search:
        query = query.where(Fighter.full_name.ilike(f"%{search}%"))
    
    # Apply sorting
    if sort_by == "wins":
        query = query.order_by(Fighter.wins.desc() if sort_order == "desc" else Fighter.wins.asc())
    elif sort_by == "losses":
        query = query.order_by(Fighter.losses.desc() if sort_order == "desc" else Fighter.losses.asc())
    elif sort_by == "full_name":
        query = query.order_by(Fighter.full_name.asc() if sort_order == "asc" else Fighter.full_name.desc())
    
    # Get total count
    count_query = select(func.count(Fighter.fighter_id))
    if weight_class:
        count_query = count_query.where(Fighter.weight_class == weight_class)
    if country:
        count_query = count_query.where(Fighter.country == country)
    if search:
        count_query = count_query.where(Fighter.full_name.ilike(f"%{search}%"))
    
    total = db.scalar(count_query)
    
    # Paginate
    offset = (page - 1) * page_size
    query = query.offset(offset).limit(page_size)
    
    # Execute query
    result = db.execute(query)
    fighters = result.scalars().all()
    
    total_pages = (total + page_size - 1) // page_size if total > 0 else 0
    
    response = FighterListResponse(
        data=[FighterResponse.from_orm(f) for f in fighters],
        page=page,
        page_size=page_size,
        total=total,
        total_pages=total_pages
    )
    
    # Cache response
    await cache_service.set(
        cache_key, 
        response.dict(), 
        ttl=cache_service.TTLS['fighter_list']
    )
    
    return response


@router.get("/fighters/{fighter_id}", response_model=FighterResponse)
async def get_fighter(fighter_id: str):
    """
    Get detailed fighter information by ID
    Cached for 6 hours.
    """
    # Try cache first
    cache_key = f"fighter:detail:{fighter_id}"
    cached = await cache_service.get(cache_key)
    if cached:
        return FighterResponse(**cached)
    
    db: Session = next(get_db())
    
    fighter = db.get(Fighter, fighter_id)
    
    if not fighter:
        raise HTTPException(status_code=404, detail="Fighter not found")
    
    response = FighterResponse.from_orm(fighter)
    
    # Cache response
    await cache_service.set(
        cache_key,
        response.dict(),
        ttl=cache_service.TTLS['fighter_detail']
    )
    
    return response


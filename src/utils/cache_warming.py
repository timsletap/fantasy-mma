"""
Cache warming utilities for startup
"""
from typing import List
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import select, and_
from src.models.database import SessionLocal
from src.models.fighter import Fighter
from src.models.event import Event
from src.utils.cache import cache_service
from src.utils.logger import get_logger
from config.settings import settings

logger = get_logger()


async def warm_fighter_cache(limit: int = 20):
    """
    Warm cache with popular fighters by weight class
    
    Args:
        limit: Number of fighters to cache per weight class
    """
    logger.info("Starting fighter cache warming...")
    
    db: Session = SessionLocal()
    try:
        # Get all weight classes
        weight_classes = ['Strawweight', 'Flyweight', 'Bantamweight', 
                         'Featherweight', 'Lightweight', 'Welterweight',
                         'Middleweight', 'Light Heavyweight', 'Heavyweight']
        
        total_cached = 0
        
        for weight_class in weight_classes:
            # Get top fighters by wins
            query = select(Fighter).where(
                Fighter.weight_class == weight_class
            ).order_by(Fighter.wins.desc()).limit(limit)
            
            result = db.execute(query)
            fighters = result.scalars().all()
            
            for fighter in fighters:
                cache_key = f"fighter:detail:{fighter.fighter_id}"
                cache_data = {
                    'fighter_id': fighter.fighter_id,
                    'full_name': fighter.full_name,
                    'nickname': fighter.nickname,
                    'height_cm': fighter.height_cm,
                    'reach_cm': fighter.reach_cm,
                    'weight_class': fighter.weight_class,
                    'country': fighter.country,
                    'stance': fighter.stance,
                    'wins': fighter.wins or 0,
                    'losses': fighter.losses or 0,
                    'draws': fighter.draws or 0
                }
                
                await cache_service.set(
                    cache_key,
                    cache_data,
                    ttl=cache_service.TTLS['fighter_detail']
                )
                total_cached += 1
        
        logger.info(f"Cache warming complete: {total_cached} fighters cached")
        
    except Exception as e:
        logger.error(f"Error warming fighter cache: {e}")
    finally:
        db.close()


async def warm_event_cache():
    """Warm cache with upcoming events and recent events"""
    logger.info("Starting event cache warming...")
    
    db: Session = SessionLocal()
    try:
        # Warm upcoming events
        query = select(Event).where(
            and_(
                Event.event_date > datetime.now().date(),
                Event.promotion == 'UFC'
            )
        ).order_by(Event.event_date.asc()).limit(10)
        
        result = db.execute(query)
        events = result.scalars().all()
        
        for event in events:
            cache_key = f"event:detail:{event.event_id}"
            cache_data = {
                'event_id': event.event_id,
                'event_name': event.event_name,
                'event_date': event.event_date.isoformat() if event.event_date else None,
                'location': event.location,
                'venue': event.venue,
                'city': event.city,
                'state': event.state,
                'country': event.country,
                'promotion': event.promotion
            }
            
            await cache_service.set(
                cache_key,
                cache_data,
                ttl=cache_service.TTLS['event_detail']
            )
        
        logger.info(f"Cache warming complete: {len(events)} upcoming events cached")
        
        # Warm next upcoming event
        next_event = events[0] if events else None
        if next_event:
            cache_key = "events:upcoming:next"
            next_event_data = {
                'event_id': next_event.event_id,
                'event_name': next_event.event_name,
                'event_date': next_event.event_date.isoformat() if next_event.event_date else None,
                'location': next_event.location,
                'venue': next_event.venue,
                'city': next_event.city,
                'state': next_event.state,
                'country': next_event.country,
                'promotion': next_event.promotion
            }
            
            await cache_service.set(
                cache_key,
                next_event_data,
                ttl=cache_service.TTLS['upcoming_events']
            )
            logger.info("Next upcoming event cached")
        
    except Exception as e:
        logger.error(f"Error warming event cache: {e}")
    finally:
        db.close()


async def warm_all_caches():
    """
    Warm all caches on application startup
    
    Call this function when the API starts up
    """
    logger.info("="*50)
    logger.info("Starting cache warming process...")
    logger.info("="*50)
    
    try:
        # Warm fighter cache
        await warm_fighter_cache(limit=20)
        
        # Warm event cache
        await warm_event_cache()
        
        logger.info("="*50)
        logger.info("Cache warming complete!")
        logger.info("="*50)
        
    except Exception as e:
        logger.error(f"Error during cache warming: {e}")
        logger.error("API will continue to run, but cache may be empty")


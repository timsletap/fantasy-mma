"""
Health check endpoints for monitoring
"""
from fastapi import APIRouter, status, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session
from datetime import datetime
from src.models.database import get_db
from src.utils.redis_client import get_redis_client

router = APIRouter()


@router.get("/health")
async def health_check():
    """
    Basic health check - API is running

    Returns:
    - 200 OK if service is up
    """
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }


@router.get("/health/ready")
async def readiness_check(db: Session = Depends(get_db)):
    """
    Readiness check - all dependencies available
    
    Checks:
    - Database connection
    - Redis connection
    """
    checks = {
        "database": False,
        "redis": False,
        "timestamp": datetime.now().isoformat()
    }
    
    # Check database
    try:
        db.execute(text("SELECT 1"))
        checks["database"] = True
    except Exception as e:
        checks["database_error"] = str(e)
    
    # Check Redis (optional)
    try:
        redis_client = await get_redis_client()
        if redis_client:
            await redis_client.ping()
            checks["redis"] = True
        else:
            checks["redis"] = None  # Not configured
    except Exception as e:
        checks["redis_error"] = str(e)
    
    # Determine overall status (database is required, Redis is optional)
    all_healthy = checks["database"]
    
    status_code = status.HTTP_200_OK if all_healthy else status.HTTP_503_SERVICE_UNAVAILABLE
    checks["status"] = "ready" if all_healthy else "unhealthy"
    
    return checks


@router.get("/health/live")
async def liveness_check():
    """
    Liveness check - API process is alive
    """
    return {"status": "alive", "timestamp": datetime.now().isoformat()}


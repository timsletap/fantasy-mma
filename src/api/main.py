"""
Main FastAPI application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import asyncio
from config.settings import settings
from src.api.v1 import fighters, events, search
from src.api.health import router as health_router
from src.utils.logger import get_logger
from fastapi.responses import Response

# Optional imports
try:
    from src.utils.cache_warming import warm_all_caches
    CACHE_WARMING_AVAILABLE = True
except ImportError:
    CACHE_WARMING_AVAILABLE = False

try:
    from src.utils.metrics import get_metrics_output, MetricsMiddleware
    METRICS_AVAILABLE = True
except ImportError:
    METRICS_AVAILABLE = False

logger = get_logger()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for startup and shutdown events
    """
    # Startup
    logger.info("Starting MMA Fantasy API...")

    # Warm caches in background
    if CACHE_WARMING_AVAILABLE and settings.ENVIRONMENT != "development":
        logger.info("Warming caches in background...")
        asyncio.create_task(warm_all_caches())

    yield

    # Shutdown
    logger.info("Shutting down MMA Fantasy API...")

# Initialize FastAPI app with lifespan
app = FastAPI(
    title="MMA Fantasy API",
    description="""
    ## MMA Fantasy Data API
    
    Access comprehensive MMA fighter statistics, event information, and fight data.
    
    ### Features
    - 🥊 Fighter profiles with detailed stats
    - 📅 Event calendar (upcoming and historical)
    - 🔍 Powerful search across fighters and events
    - 📊 Fight statistics and analytics
    
    ### Rate Limits
    - Free tier: 1,000 requests per hour
    - No authentication required for read-only endpoints
    
    ### Data Sources
    Data aggregated from publicly available sources including UFCStats.com, Wikipedia, and official promotion websites.
    """,
    version="1.0.0",
    terms_of_service="https://mmafantasy.com/terms",
    contact={
        "name": "MMA Fantasy API Support",
        "email": "support@mmafantasy.com"
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT"
    },
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health_router, tags=["health"])
app.include_router(fighters.router, prefix="/v1", tags=["fighters"])
app.include_router(events.router, prefix="/v1", tags=["events"])
app.include_router(search.router, prefix="/v1", tags=["search"])


# Prometheus metrics endpoint (optional)
if METRICS_AVAILABLE:
    @app.get("/metrics")
    async def metrics():
        """Prometheus metrics endpoint"""
        output, content_type = get_metrics_output()
        return Response(content=output, media_type=content_type)


@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "name": "MMA Fantasy API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }


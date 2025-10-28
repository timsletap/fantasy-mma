"""
Simple startup script for local development
"""
import uvicorn
from pathlib import Path

if __name__ == "__main__":
    # Ensure database file exists
    db_file = Path("mma_fantasy.db")
    if not db_file.exists():
        print("⚠️  Database not found. Run migrations first:")
        print("   alembic upgrade head")
        print("   Or run: python setup_db.py")
    
    # Start the API server
    print("🚀 Starting MMA Fantasy API...")
    print("📚 API Docs: http://localhost:8000/docs")
    print("🏥 Health Check: http://localhost:8000/health")
    print("")
    
    uvicorn.run(
        "src.api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )


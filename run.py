"""
Simple startup script for local development
"""
import uvicorn
from pathlib import Path
import sys
import platform

if __name__ == "__main__":
    # Ensure database file exists
    db_file = Path("mma_fantasy.db")
    if not db_file.exists():
        print("⚠️  Database not found. Creating database...")
        try:
            import setup_db
            setup_db.setup_database()
        except Exception as e:
            print(f"   Error: {e}")
            print("   Try running: python setup_db.py")

    # Start the API server
    print("🚀 Starting MMA Fantasy API...")
    print("📚 API Docs: http://localhost:8000/docs")
    print("🏥 Health Check: http://localhost:8000/health")
    print("")

    # Disable reload on Windows to avoid multiprocessing issues
    use_reload = platform.system() != "Windows"

    if not use_reload:
        print("ℹ️  Auto-reload disabled on Windows (restart manually to see changes)")
        print("")

    uvicorn.run(
        "src.api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=use_reload,
        log_level="info"
    )


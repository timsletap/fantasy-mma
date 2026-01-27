"""
Quick database setup script for local development
"""
from pathlib import Path
from src.models.database import Base, engine

def setup_database():
    """Create database tables"""
    print("[DB] Creating database tables...")

    # Import all models to ensure they're registered
    from src.models.fighter import Fighter
    from src.models.event import Event
    from src.models.fight import Fight, FightStats

    # Create all tables
    Base.metadata.create_all(bind=engine)

    print("[OK] Database tables created successfully!")
    print(f"[DB] Database file: mma_fantasy.db")
    print("")
    print("Next steps:")
    print("  1. Run: python src/main.py (to scrape some data)")
    print("  2. Run: python run.py (to start the API)")
    print("  3. Visit: http://localhost:8000/docs")

if __name__ == "__main__":
    setup_database()


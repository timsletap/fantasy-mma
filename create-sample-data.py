#!/usr/bin/env python3
"""
Create sample UFC data for development/testing when scraper is unavailable
"""
import json
from pathlib import Path
from datetime import datetime, timedelta

print("Creating sample UFC data...")

# Create data directory
Path("data/raw").mkdir(parents=True, exist_ok=True)

# Sample Events
events = [
    {
        "event_id": "ufc-310-pantoja-vs-asakura",
        "event_name": "UFC 310: Pantoja vs. Asakura",
        "event_date": "2024-12-07",
        "location": "Las Vegas, Nevada, USA",
        "promotion": "UFC"
    },
    {
        "event_id": "ufc-309-jones-vs-miocic",
        "event_name": "UFC 309: Jones vs. Miocic",
        "event_date": "2024-11-16",
        "location": "New York, New York, USA",
        "promotion": "UFC"
    },
    {
        "event_id": "ufc-308-topuria-vs-holloway",
        "event_name": "UFC 308: Topuria vs. Holloway",
        "event_date": "2024-10-26",
        "location": "Abu Dhabi, United Arab Emirates",
        "promotion": "UFC"
    }
]

# Sample Fighters
fighters = [
    {
        "fighter_id": "alexandre-pantoja-000001",
        "full_name": "Alexandre Pantoja",
        "nickname": "The Cannibal",
        "height_cm": 165,
        "reach_cm": 170,
        "weight_class": "Flyweight",
        "country": "Brazil",
        "stance": "Orthodox",
        "record": "28-5-0",
        "wins": 28,
        "losses": 5,
        "draws": 0,
        "slpm": 4.12,
        "str_acc": 45.0,
        "sapm": 3.89,
        "str_def": 58.0,
        "td_avg": 3.15,
        "td_acc": 42.0,
        "td_def": 71.0,
        "sub_avg": 1.2
    },
    {
        "fighter_id": "kai-asakura-000002",
        "full_name": "Kai Asakura",
        "nickname": "",
        "height_cm": 173,
        "reach_cm": 175,
        "weight_class": "Flyweight",
        "country": "Japan",
        "stance": "Orthodox",
        "record": "21-4-0",
        "wins": 21,
        "losses": 4,
        "draws": 0,
        "slpm": 5.23,
        "str_acc": 52.0,
        "sapm": 4.12,
        "str_def": 54.0,
        "td_avg": 1.85,
        "td_acc": 38.0,
        "td_def": 65.0,
        "sub_avg": 0.8
    },
    {
        "fighter_id": "jon-jones-000003",
        "full_name": "Jon Jones",
        "nickname": "Bones",
        "height_cm": 193,
        "reach_cm": 215,
        "weight_class": "Heavyweight",
        "country": "USA",
        "stance": "Orthodox",
        "record": "28-1-0",
        "wins": 28,
        "losses": 1,
        "draws": 0,
        "slpm": 4.58,
        "str_acc": 58.0,
        "sapm": 2.12,
        "str_def": 65.0,
        "td_avg": 2.45,
        "td_acc": 43.0,
        "td_def": 95.0,
        "sub_avg": 0.9
    },
    {
        "fighter_id": "stipe-miocic-000004",
        "full_name": "Stipe Miocic",
        "nickname": "",
        "height_cm": 193,
        "reach_cm": 203,
        "weight_class": "Heavyweight",
        "country": "USA",
        "stance": "Orthodox",
        "record": "20-4-0",
        "wins": 20,
        "losses": 4,
        "draws": 0,
        "slpm": 5.12,
        "str_acc": 51.0,
        "sapm": 3.45,
        "str_def": 56.0,
        "td_avg": 3.23,
        "td_acc": 45.0,
        "td_def": 82.0,
        "sub_avg": 0.3
    },
    {
        "fighter_id": "ilia-topuria-000005",
        "full_name": "Ilia Topuria",
        "nickname": "El Matador",
        "height_cm": 170,
        "reach_cm": 178,
        "weight_class": "Featherweight",
        "country": "Georgia",
        "stance": "Orthodox",
        "record": "15-0-0",
        "wins": 15,
        "losses": 0,
        "draws": 0,
        "slpm": 5.89,
        "str_acc": 56.0,
        "sapm": 2.98,
        "str_def": 62.0,
        "td_avg": 2.87,
        "td_acc": 48.0,
        "td_def": 75.0,
        "sub_avg": 1.5
    },
    {
        "fighter_id": "max-holloway-000006",
        "full_name": "Max Holloway",
        "nickname": "Blessed",
        "height_cm": 180,
        "reach_cm": 175,
        "weight_class": "Featherweight",
        "country": "USA",
        "stance": "Orthodox",
        "record": "26-7-0",
        "wins": 26,
        "losses": 7,
        "draws": 0,
        "slpm": 6.78,
        "str_acc": 47.0,
        "sapm": 4.23,
        "str_def": 59.0,
        "td_avg": 0.95,
        "td_acc": 35.0,
        "td_def": 83.0,
        "sub_avg": 0.6
    }
]

# Sample Fights
fights = [
    {
        "fight_id": "ufc-310-pantoja-vs-asakura_0",
        "event_id": "ufc-310-pantoja-vs-asakura",
        "fighter_a_id": "alexandre-pantoja-000001",
        "fighter_b_id": "kai-asakura-000002",
        "winner_id": "alexandre-pantoja-000001",
        "method": "Decision - Unanimous",
        "round_num": 5,
        "time_seconds": 300
    },
    {
        "fight_id": "ufc-309-jones-vs-miocic_0",
        "event_id": "ufc-309-jones-vs-miocic",
        "fighter_a_id": "jon-jones-000003",
        "fighter_b_id": "stipe-miocic-000004",
        "winner_id": "jon-jones-000003",
        "method": "TKO - Spinning Back Kick to Body",
        "round_num": 3,
        "time_seconds": 202
    },
    {
        "fight_id": "ufc-308-topuria-vs-holloway_0",
        "event_id": "ufc-308-topuria-vs-holloway",
        "fighter_a_id": "ilia-topuria-000005",
        "fighter_b_id": "max-holloway-000006",
        "winner_id": "ilia-topuria-000005",
        "method": "KO - Punches",
        "round_num": 3,
        "time_seconds": 96
    }
]

# Save to files
with open('data/raw/events.json', 'w') as f:
    json.dump(events, f, indent=2)
print(f"[OK] Created events.json ({len(events)} events)")

with open('data/raw/fighters.json', 'w') as f:
    json.dump(fighters, f, indent=2)
print(f"[OK] Created fighters.json ({len(fighters)} fighters)")

with open('data/raw/fights.json', 'w') as f:
    json.dump(fights, f, indent=2)
print(f"[OK] Created fights.json ({len(fights)} fights)")

print("\n[SUCCESS] Sample data created successfully!")
print("\nYou can now:")
print("  1. Run: python run.py")
print("  2. Visit: http://localhost:8000/docs")
print("  3. Test API endpoints with sample data")

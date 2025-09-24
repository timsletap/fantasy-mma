import json
from pathlib import Path
from src.extractors.ufc_stats_scraper import UFCStatsScraper
from src.models.data_models import Event, Fight, Fighter
from typing import List, Dict

def main():
    """Main extraction pipeline"""
    scraper = UFCStatsScraper()
    
    # Create data directory
    Path("data/raw").mkdir(parents=True, exist_ok=True)
    
    print(" Starting MMA data extraction...")
    
    # Step 1: Get recent events (start small)
    print(" Fetching recent events...")
    events = scraper.get_recent_events(limit=3)
    print(f"Found {len(events)} recent events")
    # Step 2: Get fights from each event  
    all_fights: List[Fight] = []
    all_fighters: Dict[str, Fighter] = {}  # Use dict to avoid duplicates
    all_fighters = {}  # Use dict to avoid duplicates
    
    for event in events:
        print(f" Processing event: {event.event_name}")
        
        fights = scraper.get_fights_from_event(event.event_id)
        all_fights.extend(fights)
        
        print(f"   Found {len(fights)} fights")
        
        # Step 3: Get fighter details for unique fighters
        unique_fighter_ids = set()
        for fight in fights:
            unique_fighter_ids.add(fight.fighter_a_id)
            unique_fighter_ids.add(fight.fighter_b_id)
        
        print(f"   Getting details for {len(unique_fighter_ids)} unique fighters...")
        
        for fighter_id in unique_fighter_ids:
            if fighter_id not in all_fighters:
                fighter = scraper.get_fighter_details(fighter_id)
                if fighter:
                    all_fighters[fighter_id] = fighter
                    print(f"    {fighter.full_name}")
    
    # Step 4: Save extracted data
    print(" Saving data...")
    
    # Convert to JSON-serializable format
    events_data = [
        {
            'event_id': e.event_id,
            'event_name': e.event_name,
            'location': e.location,
            'promotion': e.promotion
        } for e in events
    ]
    
    fights_data = [
        {
            'fight_id': f.fight_id,
            'event_id': f.event_id,
            'fighter_a_id': f.fighter_a_id,
            'fighter_b_id': f.fighter_b_id,
            'winner_id': f.winner_id,
            'method': f.method,
            'round_num': f.round_num,
            'time_seconds': f.time_seconds
        } for f in all_fights
    ]
    
    fighters_data = [
        {
            'fighter_id': f.fighter_id,
            'full_name': f.full_name,
            'height_cm': f.height_cm,
            'reach_cm': f.reach_cm,
            'stance': f.stance,
            'weight_class': f.weight_class
        } for f in all_fighters.values()
    ]
    
    # Save to JSON files
    with open('data/raw/events.json', 'w') as f:
        json.dump(events_data, f, indent=2)
    
    with open('data/raw/fights.json', 'w') as f:
        json.dump(fights_data, f, indent=2)
        
    with open('data/raw/fighters.json', 'w') as f:
        json.dump(fighters_data, f, indent=2)
    
    print(" Data extraction complete!")
    print(f" Extracted: {len(events)} events, {len(all_fights)} fights, {len(all_fighters)} fighters")

if __name__ == "__main__":
    main()
import re
from typing import List, Optional
from urllib.parse import urljoin
from src.models.data_models import Event, Fight, Fighter, FightStats
from src.utils.helpers import HTTPHelper, clean_text, extract_fighter_id_from_url, parse_time_to_seconds

class UFCStatsScraper:
    def __init__(self):
        self.base_url = "http://ufcstats.com"
        self.http = HTTPHelper()
    
    def get_recent_events(self, limit: int = 10) -> List[Event]:
        """Get list of recent UFC events"""
        events_url = f"{self.base_url}/statistics/events/completed?page=all"
        soup = self.http.get_soup(events_url)
        
        if not soup:
            return []
        
        events = []
        event_rows = soup.find_all('tr')[1:limit+1]  # Skip header row
        
        for row in event_rows:
            cols = row.find_all('td')
            if len(cols) >= 3:
                # Extract event link and details
                event_link = cols[0].find('a')
                if event_link:
                    event_url = event_link.get('href')
                    event_id = event_url.split('/')[-1]
                    event_name = clean_text(event_link.text)
                    
                    # Parse date and location
                    date_text = clean_text(cols[1].text) if len(cols) > 1 else ""
                    location = clean_text(cols[2].text) if len(cols) > 2 else ""
                    
                    events.append(Event(
                        event_id=event_id,
                        event_name=event_name,
                        location=location
                    ))
        
        return events
    
    def get_fights_from_event(self, event_id: str) -> List[Fight]:
        """Extract all fights from an event"""
        event_url = f"{self.base_url}/event-details/{event_id}"
        soup = self.http.get_soup(event_url)
        
        if not soup:
            return []
        
        fights = []
        
        # Look for fight rows in the stats table
        fight_rows = soup.select('tbody tr')
        
        for i, row in enumerate(fight_rows):
            try:
                cols = row.find_all('td')
                if len(cols) < 8:
                    continue
                
                # Extract basic fight info
                fight_id = f"{event_id}_{i}"
                
                # Fighter names and links
                fighter_links = row.find_all('a')
                if len(fighter_links) >= 2:
                    fighter_a_url = fighter_links[0].get('href', '')
                    fighter_b_url = fighter_links[1].get('href', '')
                    
                    fighter_a_id = extract_fighter_id_from_url(fighter_a_url)
                    fighter_b_id = extract_fighter_id_from_url(fighter_b_url)
                    
                    # Determine winner (first fighter listed won if W/L shows W)
                    wl_text = clean_text(cols[0].text)
                    winner_id = fighter_a_id if 'W' in wl_text else fighter_b_id
                    
                    # Extract method, round, time
                    method = clean_text(cols[6].text)
                    round_num = int(cols[7].text) if cols[7].text.isdigit() else None
                    time_str = clean_text(cols[8].text)
                    time_seconds = parse_time_to_seconds(time_str)
                    
                    fights.append(Fight(
                        fight_id=fight_id,
                        event_id=event_id,
                        fighter_a_id=fighter_a_id,
                        fighter_b_id=fighter_b_id,
                        winner_id=winner_id,
                        method=method,
                        round_num=round_num,
                        time_seconds=time_seconds
                    ))
            
            except Exception as e:
                print(f"Error parsing fight row: {e}")
                continue
        
        return fights
    
    def get_fighter_details(self, fighter_id: str) -> Optional[Fighter]:
        """Get detailed fighter information"""
        fighter_url = f"{self.base_url}/fighter-details/{fighter_id}"
        soup = self.http.get_soup(fighter_url)
        
        if not soup:
            return None
        
        try:
            # Extract fighter name
            name_elem = soup.find('span', class_='b-content__title-highlight')
            full_name = clean_text(name_elem.text) if name_elem else "Unknown"
            
            # Extract stats from the details section
            height_cm = None
            reach_cm = None
            stance = None
            weight_class = None
            
            # Look for stats in the fighter details list
            stats_list = soup.find_all('li', class_='b-list__box-list-item')
            
            for stat in stats_list:
                stat_text = stat.text.lower()
                if 'height' in stat_text:
                    # Extract height and convert to cm
                    height_match = re.search(r"(\d+)'\s*(\d+)\"", stat.text)
                    if height_match:
                        feet, inches = map(int, height_match.groups())
                        height_cm = int((feet * 12 + inches) * 2.54)
                
                elif 'reach' in stat_text:
                    # Extract reach and convert to cm
                    reach_match = re.search(r'(\d+)"', stat.text)
                    if reach_match:
                        reach_inches = int(reach_match.group(1))
                        reach_cm = int(reach_inches * 2.54)
                
                elif 'stance' in stat_text:
                    stance = stat.text.split(':')[-1].strip()
            
            return Fighter(
                fighter_id=fighter_id,
                full_name=full_name,
                height_cm=height_cm,
                reach_cm=reach_cm,
                stance=stance,
                weight_class=weight_class
            )
            
        except Exception as e:
            print(f"Error parsing fighter {fighter_id}: {e}")
            return None
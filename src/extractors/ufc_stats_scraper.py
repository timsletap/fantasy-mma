import re
from typing import List, Optional
from urllib.parse import urljoin
from src.models.data_models import Event, Fight, Fighter, FightStats
from src.utils.helpers import HTTPHelper, clean_text, extract_fighter_id_from_url, parse_time_to_seconds

class UFCStatsScraper:
    def __init__(self):
        self.base_url = "http://www.ufcstats.com"
        self.http = HTTPHelper()
    
    def get_recent_events(self, limit: int = 10) -> List[Event]:
        """Get list of recent UFC events"""
        events_url = f"{self.base_url}/statistics/events/completed?page=all"
        soup = self.http.get_soup(events_url)

        if not soup:
            return []

        events = []

        # Find the main events table using the specific class
        events_table = soup.find('table', class_='b-statistics__table-events')

        if not events_table:
            print("Could not find events table with class 'b-statistics__table-events'")
            return []

        # Find the tbody and get rows
        tbody = events_table.find('tbody')
        if not tbody:
            print("Could not find tbody in events table")
            return []

        event_rows = tbody.find_all('tr', class_='b-statistics__table-row')[:limit]

        for row in event_rows:
            try:
                cols = row.find_all('td', class_='b-statistics__table-col')
                if len(cols) >= 2:
                    # Extract event link and details
                    event_link = cols[0].find('a', class_='b-link b-link_style_black')
                    if event_link:
                        event_url = event_link.get('href')
                        event_id = event_url.split('/')[-1]
                        event_name = clean_text(event_link.text)

                        # Parse date and location
                        date_text = clean_text(cols[0].find('span', class_='b-statistics__date').text) if cols[0].find('span', class_='b-statistics__date') else ""
                        location = clean_text(cols[1].text) if len(cols) > 1 else ""

                        events.append(Event(
                            event_id=event_id,
                            event_name=event_name,
                            location=location
                        ))
            except Exception as e:
                print(f"Error parsing event row: {e}")
                continue

        return events
    
    def get_fights_from_event(self, event_id: str) -> List[Fight]:
        """Extract all fights from an event"""
        event_url = f"{self.base_url}/event-details/{event_id}"
        soup = self.http.get_soup(event_url)

        if not soup:
            return []

        fights = []

        # Find the fight table using the specific class
        fight_table = soup.find('table', class_='b-fight-details__table')

        if not fight_table:
            print(f"Could not find fight table for event {event_id}")
            return []

        # Find the tbody and get rows
        tbody = fight_table.find('tbody')
        if not tbody:
            return []

        fight_rows = tbody.find_all('tr', class_='b-fight-details__table-row')

        for i, row in enumerate(fight_rows):
            try:
                cols = row.find_all('td', class_='b-fight-details__table-col')
                if len(cols) < 7:
                    continue

                # Extract basic fight info
                fight_id = f"{event_id}_{i}"

                # Fighter names and links - they are in the second column (index 1)
                fighter_links = cols[1].find_all('a', class_='b-link b-link_style_black')
                if len(fighter_links) >= 2:
                    fighter_a_url = fighter_links[0].get('href', '')
                    fighter_b_url = fighter_links[1].get('href', '')

                    fighter_a_id = extract_fighter_id_from_url(fighter_a_url)
                    fighter_b_id = extract_fighter_id_from_url(fighter_b_url)

                    # Determine winner - look for the win/loss indicator in column 0
                    result_icons = cols[0].find_all('i')
                    winner_id = fighter_a_id  # default to fighter A
                    if result_icons:
                        # If first icon is win icon, fighter A won
                        if 'b-flag_style_green' in result_icons[0].get('class', []):
                            winner_id = fighter_a_id
                        else:
                            winner_id = fighter_b_id

                    # Extract weight class (column 6), method (column 7), round (column 8), time (column 9)
                    # Note: indices may vary, let's use safe extraction
                    method = clean_text(cols[7].text) if len(cols) > 7 else ""
                    round_text = clean_text(cols[8].text) if len(cols) > 8 else "0"
                    round_num = int(round_text) if round_text.isdigit() else None
                    time_str = clean_text(cols[9].text) if len(cols) > 9 else "0:00"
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
        """Get detailed fighter information with comprehensive stats"""
        fighter_url = f"{self.base_url}/fighter-details/{fighter_id}"
        soup = self.http.get_soup(fighter_url)

        if not soup:
            return None

        try:
            # Extract fighter name
            name_elem = soup.find('span', class_='b-content__title-highlight')
            full_name = clean_text(name_elem.text) if name_elem else "Unknown"

            # Extract record (W-L-D)
            record_elem = soup.find('span', class_='b-content__title-record')
            record = clean_text(record_elem.text).replace('Record:', '').strip() if record_elem else None

            # Initialize stats
            height_cm = None
            reach_cm = None
            stance = None
            weight_class = None
            dob = None
            slpm = None  # Significant Strikes Landed per Minute
            str_acc = None  # Significant Strike Accuracy
            sapm = None  # Significant Strikes Absorbed per Minute
            str_def = None  # Significant Strike Defense
            td_avg = None  # Average Takedowns per 15 minutes
            td_acc = None  # Takedown Accuracy
            td_def = None  # Takedown Defense
            sub_avg = None  # Average Submissions per 15 minutes

            # Look for stats in the fighter details list
            stats_list = soup.find_all('li', class_='b-list__box-list-item')

            for stat in stats_list:
                stat_text = clean_text(stat.text)
                stat_lower = stat_text.lower()

                if 'height:' in stat_lower:
                    height_match = re.search(r"(\d+)'\s*(\d+)\"", stat_text)
                    if height_match:
                        feet, inches = map(int, height_match.groups())
                        height_cm = int((feet * 12 + inches) * 2.54)

                elif 'reach:' in stat_lower:
                    reach_match = re.search(r'(\d+)"', stat_text)
                    if reach_match:
                        reach_inches = int(reach_match.group(1))
                        reach_cm = int(reach_inches * 2.54)

                elif 'stance:' in stat_lower:
                    stance = stat_text.split(':')[-1].strip()

                elif 'dob:' in stat_lower or 'date of birth' in stat_lower:
                    dob = stat_text.split(':')[-1].strip()

                elif 'slpm:' in stat_lower:
                    slpm_match = re.search(r'([\d.]+)', stat_text)
                    if slpm_match:
                        slpm = float(slpm_match.group(1))

                elif 'str. acc.' in stat_lower:
                    acc_match = re.search(r'([\d.]+)%', stat_text)
                    if acc_match:
                        str_acc = float(acc_match.group(1))

                elif 'sapm:' in stat_lower:
                    sapm_match = re.search(r'([\d.]+)', stat_text)
                    if sapm_match:
                        sapm = float(sapm_match.group(1))

                elif 'str. def' in stat_lower:
                    def_match = re.search(r'([\d.]+)%', stat_text)
                    if def_match:
                        str_def = float(def_match.group(1))

                elif 'td avg.' in stat_lower:
                    td_match = re.search(r'([\d.]+)', stat_text)
                    if td_match:
                        td_avg = float(td_match.group(1))

                elif 'td acc.' in stat_lower:
                    td_acc_match = re.search(r'([\d.]+)%', stat_text)
                    if td_acc_match:
                        td_acc = float(td_acc_match.group(1))

                elif 'td def.' in stat_lower:
                    td_def_match = re.search(r'([\d.]+)%', stat_text)
                    if td_def_match:
                        td_def = float(td_def_match.group(1))

                elif 'sub. avg.' in stat_lower:
                    sub_match = re.search(r'([\d.]+)', stat_text)
                    if sub_match:
                        sub_avg = float(sub_match.group(1))

            return Fighter(
                fighter_id=fighter_id,
                full_name=full_name,
                height_cm=height_cm,
                reach_cm=reach_cm,
                stance=stance,
                weight_class=weight_class,
                record=record,
                dob=dob,
                slpm=slpm,
                str_acc=str_acc,
                sapm=sapm,
                str_def=str_def,
                td_avg=td_avg,
                td_acc=td_acc,
                td_def=td_def,
                sub_avg=sub_avg
            )

        except Exception as e:
            print(f"Error parsing fighter {fighter_id}: {e}")
            return None

    def get_fighter_fight_history(self, fighter_id: str) -> List[Fight]:
        """Get complete fight history for a fighter"""
        fighter_url = f"{self.base_url}/fighter-details/{fighter_id}"
        soup = self.http.get_soup(fighter_url)

        if not soup:
            return []

        fights = []

        # Find the fight history table
        fight_table = soup.find('table', class_='b-fight-details__table')

        if not fight_table:
            return []

        tbody = fight_table.find('tbody')
        if not tbody:
            return []

        fight_rows = tbody.find_all('tr', class_='b-fight-details__table-row')

        for i, row in enumerate(fight_rows):
            try:
                cols = row.find_all('td', class_='b-fight-details__table-col')
                if len(cols) < 7:
                    continue

                # Get fight details link
                fight_link = cols[0].find('a', class_='b-flag b-flag_style_green') or cols[0].find('a')
                if not fight_link:
                    continue

                fight_url = fight_link.get('href', '')
                fight_id = extract_fighter_id_from_url(fight_url)

                # Result (W/L/D/NC)
                result = clean_text(cols[0].text)

                # Opponent
                opponent_link = cols[1].find('a')
                opponent_id = extract_fighter_id_from_url(opponent_link.get('href', '')) if opponent_link else None
                opponent_name = clean_text(opponent_link.text) if opponent_link else None

                # Determine winner
                winner_id = fighter_id if 'W' in result else opponent_id

                # Method
                method = clean_text(cols[7].text) if len(cols) > 7 else ""

                # Round
                round_text = clean_text(cols[8].text) if len(cols) > 8 else "0"
                round_num = int(round_text) if round_text.isdigit() else None

                # Time
                time_str = clean_text(cols[9].text) if len(cols) > 9 else "0:00"
                time_seconds = parse_time_to_seconds(time_str)

                # Event
                event_link = cols[6].find('a') if len(cols) > 6 else None
                event_id = extract_fighter_id_from_url(event_link.get('href', '')) if event_link else None

                fights.append(Fight(
                    fight_id=fight_id,
                    event_id=event_id or f"event_{i}",
                    fighter_a_id=fighter_id,
                    fighter_b_id=opponent_id or f"opponent_{i}",
                    winner_id=winner_id,
                    method=method,
                    round_num=round_num,
                    time_seconds=time_seconds
                ))

            except Exception as e:
                print(f"Error parsing fight history row: {e}")
                continue

        return fights

    def get_fight_details(self, fight_id: str) -> Optional[List[FightStats]]:
        """Get detailed statistics for a specific fight"""
        fight_url = f"{self.base_url}/fight-details/{fight_id}"
        soup = self.http.get_soup(fight_url)

        if not soup:
            return None

        fight_stats = []

        try:
            # Find the totals table
            totals_table = soup.find('table', class_='b-fight-details__table')

            if not totals_table:
                return None

            tbody = totals_table.find('tbody')
            if not tbody:
                return None

            # Get both fighters' stats (should be 2 rows)
            stat_rows = tbody.find_all('tr')

            for row in stat_rows:
                cols = row.find_all('td', class_='b-fight-details__table-col')
                if len(cols) < 9:
                    continue

                # Fighter link is in first column
                fighter_link = cols[0].find('a')
                if not fighter_link:
                    continue

                fighter_id = extract_fighter_id_from_url(fighter_link.get('href', ''))

                # Parse statistics
                # Knockdowns
                knockdowns = int(clean_text(cols[1].text)) if len(cols) > 1 and clean_text(cols[1].text).isdigit() else 0

                # Significant strikes (format: "landed of attempted")
                sig_strikes_text = clean_text(cols[2].text) if len(cols) > 2 else "0 of 0"
                sig_strikes_match = re.search(r'(\d+)\s+of\s+(\d+)', sig_strikes_text)
                sig_strikes_landed = int(sig_strikes_match.group(1)) if sig_strikes_match else 0
                sig_strikes_attempted = int(sig_strikes_match.group(2)) if sig_strikes_match else 0

                # Takedowns (format: "landed of attempted")
                takedowns_text = clean_text(cols[4].text) if len(cols) > 4 else "0 of 0"
                takedowns_match = re.search(r'(\d+)\s+of\s+(\d+)', takedowns_text)
                takedowns_landed = int(takedowns_match.group(1)) if takedowns_match else 0
                takedowns_attempted = int(takedowns_match.group(2)) if takedowns_match else 0

                fight_stats.append(FightStats(
                    fight_id=fight_id,
                    fighter_id=fighter_id,
                    knockdowns=knockdowns,
                    sig_strikes_landed=sig_strikes_landed,
                    sig_strikes_attempted=sig_strikes_attempted,
                    takedowns_landed=takedowns_landed,
                    takedowns_attempted=takedowns_attempted
                ))

            return fight_stats

        except Exception as e:
            print(f"Error parsing fight details {fight_id}: {e}")
            return None
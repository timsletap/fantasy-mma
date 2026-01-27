#!/usr/bin/env python3
"""
Minimal scraper test - works without full project dependencies
"""
import sys
print("Testing minimal UFC Stats scraper...")
print()

# Test imports
try:
    import requests
    from bs4 import BeautifulSoup
    print("✅ Required packages installed")
except ImportError as e:
    print(f"❌ Missing package: {e}")
    print("\nInstall with:")
    print("   pip install requests beautifulsoup4 lxml")
    sys.exit(1)

print()
print("Fetching UFC Stats events page...")

try:
    # Fetch the events page
    url = "https://www.ufcstats.com/statistics/events/completed?page=all"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }

    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()

    print(f"✅ Successfully fetched page (status: {response.status_code})")
    print()

    # Parse HTML
    soup = BeautifulSoup(response.content, 'lxml')

    # Find events table
    events_table = soup.find('table', class_='b-statistics__table-events')

    if not events_table:
        print("❌ Could not find events table!")
        print("   The website structure may have changed.")
        sys.exit(1)

    print("✅ Found events table")
    print()

    # Get event rows
    tbody = events_table.find('tbody')
    if tbody:
        rows = tbody.find_all('tr', class_='b-statistics__table-row')
        print(f"✅ Found {len(rows)} events")
        print()

        # Show first 3 events
        print("Recent events:")
        print("-" * 60)
        for i, row in enumerate(rows[:3], 1):
            cols = row.find_all('td', class_='b-statistics__table-col')
            if len(cols) >= 2:
                event_link = cols[0].find('a', class_='b-link')
                if event_link:
                    event_name = event_link.text.strip()
                    location = cols[1].text.strip()
                    print(f"{i}. {event_name}")
                    print(f"   Location: {location}")
                    print()

        print("-" * 60)
        print()
        print("✅ SCRAPER WORKING!")
        print()
        print("Next steps:")
        print("   1. Run: python test-setup.py (to check full setup)")
        print("   2. Run: python -m src.main (to scrape full data)")

    else:
        print("❌ Could not find table body")

except requests.exceptions.RequestException as e:
    print(f"❌ Network error: {e}")
    print("\nPossible issues:")
    print("   - No internet connection")
    print("   - UFC Stats website is down")
    print("   - Firewall blocking the request")

except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()

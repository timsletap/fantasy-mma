#!/usr/bin/env python3
"""
Network diagnostic tool to test UFC Stats connection
"""
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import time

def test_connection(url, description, headers=None, timeout=10):
    """Test a connection with retries"""
    print(f"\nTesting: {description}")
    print(f"URL: {url}")

    try:
        # Create session with retry strategy
        session = requests.Session()
        retry = Retry(
            total=3,
            backoff_factor=1,
            status_forcelist=[500, 502, 503, 504]
        )
        adapter = HTTPAdapter(max_retries=retry)
        session.mount('http://', adapter)
        session.mount('https://', adapter)

        # Make request
        response = session.get(url, headers=headers, timeout=timeout)

        print(f"✅ SUCCESS - Status: {response.status_code}")
        print(f"   Content length: {len(response.content)} bytes")
        return True

    except requests.exceptions.SSLError as e:
        print(f"❌ SSL Error: {e}")
        print("   Try: Use HTTP instead of HTTPS")
        return False

    except requests.exceptions.ConnectionError as e:
        print(f"❌ Connection Error: {e}")
        print("   Possible causes:")
        print("   - Firewall blocking")
        print("   - VPN/Proxy interference")
        print("   - Website blocking your IP")
        return False

    except requests.exceptions.Timeout as e:
        print(f"❌ Timeout: {e}")
        return False

    except Exception as e:
        print(f"❌ Error: {e}")
        return False

print("=" * 70)
print("UFC Stats Network Diagnostic Tool")
print("=" * 70)

# Test 1: Basic internet connectivity
test_connection(
    "https://www.google.com",
    "Basic internet connectivity (Google)",
    timeout=5
)

# Test 2: Another sports stats site
test_connection(
    "https://www.espn.com",
    "Sports website (ESPN)",
    timeout=5
)

# Test 3: UFC Stats with HTTP (not HTTPS)
test_connection(
    "http://ufcstats.com/statistics/events/completed",
    "UFC Stats - HTTP (port 80)",
    headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'
    },
    timeout=15
)

# Test 4: UFC Stats with HTTPS
test_connection(
    "https://www.ufcstats.com/statistics/events/completed",
    "UFC Stats - HTTPS (port 443)",
    headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'
    },
    timeout=15
)

# Test 5: UFC official site
test_connection(
    "https://www.ufc.com",
    "UFC Official Website",
    timeout=10
)

print("\n" + "=" * 70)
print("RECOMMENDATIONS:")
print("=" * 70)

print("""
If Google/ESPN worked but UFC Stats failed:
   1. Check if antivirus/firewall is blocking ufcstats.com
   2. Try disabling VPN temporarily
   3. Check if your network has restrictions on sports betting sites
   4. Try accessing http://ufcstats.com in your browser first

If nothing worked:
   1. Check your internet connection
   2. Check proxy settings
   3. Try: Settings > Network & Internet > Proxy

Alternative:
   - Use sample/mock data for development
   - Access UFC Stats from a different network
   - Use a different data source temporarily
""")

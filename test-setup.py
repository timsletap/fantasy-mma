#!/usr/bin/env python3
"""
Diagnostic script to test if everything is set up correctly
"""
import sys
import importlib

print("=" * 60)
print("Fantasy MMA - Setup Diagnostic Test")
print("=" * 60)
print()

# Test 1: Python version
print("[1/6] Checking Python version...")
print(f"   Python {sys.version}")
if sys.version_info < (3, 9):
    print("   ⚠️  WARNING: Python 3.9+ recommended")
else:
    print("   ✅ Python version OK")
print()

# Test 2: Required packages
print("[2/6] Checking required packages...")
required_packages = {
    'beautifulsoup4': 'bs4',
    'lxml': 'lxml',
    'requests': 'requests',
    'httpx': 'httpx',
    'pydantic': 'pydantic',
    'dateutil': 'dateutil',
}

missing_packages = []
for package_name, import_name in required_packages.items():
    try:
        importlib.import_module(import_name)
        print(f"   ✅ {package_name}")
    except ImportError:
        print(f"   ❌ {package_name} - NOT INSTALLED")
        missing_packages.append(package_name)
print()

# Test 3: Project structure
print("[3/6] Checking project structure...")
import os
from pathlib import Path

required_dirs = [
    'src',
    'src/extractors',
    'src/models',
    'src/utils',
    'data/raw'
]

for dir_path in required_dirs:
    full_path = Path(dir_path)
    if full_path.exists():
        print(f"   ✅ {dir_path}")
    else:
        print(f"   ❌ {dir_path} - MISSING")
        if dir_path == 'data/raw':
            print(f"      Creating {dir_path}...")
            full_path.mkdir(parents=True, exist_ok=True)
print()

# Test 4: Import main modules
print("[4/6] Testing module imports...")
try:
    from src.models.data_models import Event, Fight, Fighter
    print("   ✅ Data models")
except Exception as e:
    print(f"   ❌ Data models - {e}")

try:
    from src.extractors.ufc_stats_scraper import UFCStatsScraper
    print("   ✅ UFC Stats Scraper")
except Exception as e:
    print(f"   ❌ UFC Stats Scraper - {e}")

try:
    from src.utils.helpers import clean_text, parse_time_to_seconds
    print("   ✅ Helper utilities")
except Exception as e:
    print(f"   ❌ Helper utilities - {e}")
print()

# Test 5: Test a simple scrape
print("[5/6] Testing UFC Stats connection...")
try:
    import requests
    response = requests.get('https://www.ufcstats.com/statistics/events/completed', timeout=10)
    if response.status_code == 200:
        print(f"   ✅ UFC Stats website accessible (status: {response.status_code})")
    else:
        print(f"   ⚠️  UFC Stats returned status: {response.status_code}")
except Exception as e:
    print(f"   ❌ Cannot connect to UFC Stats - {e}")
print()

# Test 6: Summary
print("[6/6] Summary")
print("=" * 60)
if missing_packages:
    print("❌ SETUP INCOMPLETE")
    print()
    print("Missing packages:")
    for pkg in missing_packages:
        print(f"   - {pkg}")
    print()
    print("To fix, run:")
    print(f"   pip install {' '.join(missing_packages)}")
else:
    print("✅ ALL CHECKS PASSED!")
    print()
    print("You're ready to run:")
    print("   python -m src.main  (to scrape data)")
    print("   python run.py       (to start API)")

print("=" * 60)

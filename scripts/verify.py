#!/usr/bin/env python3
"""Verify game bank integrity."""

import os
import re
import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).parent.parent
IMAGES_DIR = PROJECT_ROOT / "shared" / "images"
PEOPLE_DIR = IMAGES_DIR / "people"
EVENTS_DIR = IMAGES_DIR / "events"
GAME_BANK = PROJECT_ROOT / "shared" / "game-banks.js"

def main():
    print("=" * 60)
    print("QULTURE Game Bank Verification")
    print("=" * 60)
    
    # Read game-banks.js
    with open(GAME_BANK, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extract PEOPLE array
    people_match = re.search(r'const PEOPLE = \[(.*?)\];', content, re.DOTALL)
    if people_match:
        people_str = people_match.group(1)
        people_items = re.findall(r'\{\s*name:\s*"([^"]+)"', people_str)
        people_with_images = len(re.findall(r'image:\s*"people/', people_str))
    else:
        people_items = []
        people_with_images = 0
    
    # Extract EVENTS array
    events_match = re.search(r'const EVENTS = \[(.*?)\];', content, re.DOTALL)
    if events_match:
        events_str = events_match.group(1)
        events_items = re.findall(r'\{\s*name:\s*"([^"]+)"', events_str)
        events_with_images = len(re.findall(r'image:\s*"events/', events_str))
    else:
        events_items = []
        events_with_images = 0
    
    # Count duplicates
    people_dupes = [name for name, count in Counter(people_items).items() if count > 1]
    events_dupes = [name for name, count in Counter(events_items).items() if count > 1]
    
    # Count actual image files
    people_files = len([f for f in PEOPLE_DIR.glob('*.*') if f.stat().st_size > 500])
    events_files = len([f for f in EVENTS_DIR.glob('*.*') if f.stat().st_size > 500])
    
    # Calculate total size
    people_size = sum(f.stat().st_size for f in PEOPLE_DIR.glob('*.*'))
    events_size = sum(f.stat().st_size for f in EVENTS_DIR.glob('*.*'))
    
    print(f"\n=== GAME BANK COUNTS ===")
    print(f"PEOPLE: {len(people_items)}/250 (expected)")
    print(f"  - With images: {people_with_images}")
    print(f"  - Duplicates: {len(people_dupes)}")
    if people_dupes:
        print(f"    {people_dupes[:5]}")
    
    print(f"\nEVENTS: {len(events_items)}/70 (expected)")
    print(f"  - With images: {events_with_images}")
    print(f"  - Duplicates: {len(events_dupes)}")
    if events_dupes:
        print(f"    {events_dupes[:5]}")
    
    print(f"\n=== IMAGE FILES ===")
    print(f"People folder: {people_files} files ({people_size / 1024 / 1024:.1f} MB)")
    print(f"Events folder: {events_files} files ({events_size / 1024 / 1024:.1f} MB)")
    print(f"Total: {people_files + events_files} files ({(people_size + events_size) / 1024 / 1024:.1f} MB)")
    
    print(f"\n=== COVERAGE ===")
    total_items = len(people_items) + len(events_items)
    total_with_images = people_with_images + events_with_images
    print(f"Items with images: {total_with_images}/{total_items} ({100*total_with_images/total_items:.1f}%)")
    
    # Verification results
    print(f"\n=== VERIFICATION ===")
    errors = []
    
    if len(people_items) != 250:
        errors.append(f"PEOPLE count mismatch: {len(people_items)} != 250")
    if len(events_items) != 70:
        errors.append(f"EVENTS count mismatch: {len(events_items)} != 70")
    if people_dupes:
        errors.append(f"PEOPLE has duplicates: {people_dupes}")
    if events_dupes:
        errors.append(f"EVENTS has duplicates: {events_dupes}")
    
    if errors:
        print("ERRORS:")
        for e in errors:
            print(f"  ✗ {e}")
    else:
        print("✓ All checks passed!")
    
    # List items without images
    print(f"\n=== ITEMS WITHOUT IMAGES ===")
    no_image_people = [name for name in people_items if f'name: "{name}", image: null' in content or f"name: \"{name}\", image: null" in content]
    no_image_events = [name for name in events_items if f'name: "{name}", image: null' in content or f"name: \"{name}\", image: null" in content]
    
    if no_image_people:
        print(f"People ({len(no_image_people)}):")
        for name in no_image_people:
            print(f"  - {name}")
    else:
        print("All people have images!")
    
    if no_image_events:
        print(f"\nEvents ({len(no_image_events)}):")
        for name in no_image_events:
            print(f"  - {name}")
    else:
        print("All events have images!")
    
    return 0 if not errors else 1

if __name__ == "__main__":
    exit(main())

#!/usr/bin/env python3
"""Final retry for remaining failed images using alternative search terms."""

import os
import sys
import json
import time
import urllib.request
import urllib.parse
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
PROJECT_ROOT = SCRIPT_DIR.parent
IMAGES_DIR = PROJECT_ROOT / "shared" / "images"
PEOPLE_DIR = IMAGES_DIR / "people"
EVENTS_DIR = IMAGES_DIR / "events"

USER_AGENT = "QultureGameBot/1.0 (https://github.com/qulture; contact@qulture.com) Python/3"
WIKI_API = "https://en.wikipedia.org/w/api.php"

REQUEST_DELAY = 1.5

# Alternative search terms for difficult items
ALTERNATIVES = {
    # People
    "Gypsy Rose Blanchard": ["Gypsy_Rose_Blanchard", "Gypsy Rose Blanchard (criminal)"],
    "Shrek": ["Shrek (franchise)", "Shrek film"],
    "Homer Simpson": ["The Simpsons", "Homer J. Simpson"],
    "Peter Griffin": ["Family Guy", "Peter Griffin Family Guy"],
    "Eric Cartman": ["South Park", "Eric Theodore Cartman"],
    "Bugs Bunny": ["Looney Tunes", "Bugs Bunny character"],
    "Darth Vader": ["Anakin Skywalker", "Darth Vader Star Wars"],
    "Yoda": ["Yoda Star Wars", "Yoda character"],
    "Voldemort": ["Tom Riddle", "Lord Voldemort Harry Potter"],
    "Gandalf": ["Gandalf Lord of the Rings", "Gandalf character"],
    "Batman": ["Bruce Wayne", "Batman DC Comics"],
    "The Joker": ["Joker DC Comics", "Joker villain"],
    "Spider-Man": ["Peter Parker", "Spider-Man Marvel"],
    "Superman": ["Clark Kent", "Superman DC Comics", "Kal-El"],
    "Iron Man": ["Tony Stark", "Iron Man Marvel"],
    "Thanos": ["Thanos Marvel", "Thanos Avengers"],
    "Deadpool": ["Wade Wilson", "Deadpool Marvel"],
    "Walter White": ["Breaking Bad", "Walter White Heisenberg"],
    "Michael Scott": ["The Office", "Michael Scott character"],
    "Forrest Gump": ["Forrest Gump film", "Forrest Gump character"],
    "James Bond": ["James Bond 007", "James Bond character", "007"],
    "Indiana Jones": ["Indiana Jones character", "Harrison Ford Indiana Jones"],
    # Events
    "Roe v Wade": ["Roe v. Wade", "Roe versus Wade"],
    "End of Apartheid": ["End of apartheid in South Africa", "South African apartheid"],
    "Live Aid": ["Live Aid 1985", "Live Aid concert"],
    "Launch of TikTok": ["TikTok app", "TikTok social media"],
    "Pokémon GO Summer": ["Pokemon Go", "Pokemon Go launch"],
    "GameStop Short Squeeze": ["GameStop stock", "GME short squeeze"],
    "Michael Jordan's \"Flu Game\"": ["1997 NBA Finals Game 5", "Jordan Flu Game"],
    "Mike Tyson Bites Holyfield's Ear": ["Tyson Holyfield ear", "Tyson bites ear"],
    "Janet Jackson Super Bowl Wardrobe Malfunction": ["Janet Jackson Super Bowl", "Super Bowl XXXVIII halftime"],
}

def slugify(name):
    slug = name.lower()
    slug = slug.replace('"', '').replace("'", "")
    slug = slug.replace(' ', '-').replace('/', '-').replace('.', '')
    slug = ''.join(c for c in slug if c.isalnum() or c == '-')
    slug = '-'.join(filter(None, slug.split('-')))
    return slug[:60]

def file_exists(output_dir, slug):
    for ext in ['.jpg', '.webp', '.png', '.gif']:
        filepath = output_dir / f"{slug}{ext}"
        if filepath.exists() and filepath.stat().st_size > 500:
            return True
    return False

def fetch_image_url(wiki_title):
    try:
        params = {
            'action': 'query',
            'titles': wiki_title,
            'prop': 'pageimages',
            'pithumbsize': 500,
            'format': 'json',
            'redirects': 1,
        }
        url = f"{WIKI_API}?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
        with urllib.request.urlopen(req, timeout=20) as response:
            data = json.loads(response.read().decode('utf-8'))
            pages = data.get('query', {}).get('pages', {})
            for page_id, page_data in pages.items():
                if page_id != '-1' and 'thumbnail' in page_data:
                    return page_data['thumbnail'].get('source')
    except Exception as e:
        pass
    return None

def download_image(url, filepath):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
        with urllib.request.urlopen(req, timeout=30) as response:
            data = response.read()
            if len(data) < 500:
                return False
            with open(filepath, 'wb') as f:
                f.write(data)
            return True
    except Exception:
        return False

def process_with_alternatives(name, output_dir):
    slug = slugify(name)
    
    if file_exists(output_dir, slug):
        return name, True, "cached"
    
    # Try alternatives
    alternatives = ALTERNATIVES.get(name, [name])
    if name not in alternatives:
        alternatives = [name] + alternatives
    
    for alt in alternatives:
        img_url = fetch_image_url(alt)
        if img_url:
            url_lower = img_url.lower()
            if '.png' in url_lower:
                ext = '.png'
            elif '.webp' in url_lower:
                ext = '.webp'
            else:
                ext = '.jpg'
            
            filepath = output_dir / f"{slug}{ext}"
            if download_image(img_url, filepath):
                return name, True, f"via '{alt}'"
        time.sleep(0.5)
    
    return name, False, "no image"

STILL_FAILED_PEOPLE = [
    "Gypsy Rose Blanchard", "Shrek", "Homer Simpson", "Peter Griffin", "Eric Cartman",
    "Bugs Bunny", "Darth Vader", "Yoda", "Voldemort", "Gandalf",
    "Batman", "The Joker", "Spider-Man", "Superman", "Iron Man",
    "Thanos", "Deadpool", "Walter White", "Michael Scott", "Forrest Gump",
    "James Bond", "Indiana Jones",
]

STILL_FAILED_EVENTS = [
    "Roe v Wade", "End of Apartheid", "Live Aid", "Launch of TikTok",
    "Pokémon GO Summer", "GameStop Short Squeeze", "Michael Jordan's \"Flu Game\"",
    "Mike Tyson Bites Holyfield's Ear", "Janet Jackson Super Bowl Wardrobe Malfunction",
]

def main():
    print("Final retry with alternative search terms...\n")
    
    print("--- PEOPLE ---")
    for i, name in enumerate(STILL_FAILED_PEOPLE, 1):
        slug = slugify(name)
        if file_exists(PEOPLE_DIR, slug):
            print(f"[{i:2d}] {name}... ✓ cached")
            continue
        print(f"[{i:2d}] {name}...", end=" ", flush=True)
        name, success, msg = process_with_alternatives(name, PEOPLE_DIR)
        status = "✓" if success else "✗"
        print(f"{status} {msg}")
        time.sleep(REQUEST_DELAY)
    
    print("\n--- EVENTS ---")
    for i, name in enumerate(STILL_FAILED_EVENTS, 1):
        slug = slugify(name)
        if file_exists(EVENTS_DIR, slug):
            print(f"[{i:2d}] {name}... ✓ cached")
            continue
        print(f"[{i:2d}] {name}...", end=" ", flush=True)
        name, success, msg = process_with_alternatives(name, EVENTS_DIR)
        status = "✓" if success else "✗"
        print(f"{status} {msg}")
        time.sleep(REQUEST_DELAY)
    
    # Count totals
    total_people = len(list(PEOPLE_DIR.glob('*.*')))
    total_events = len(list(EVENTS_DIR.glob('*.*')))
    print(f"\n=== FINAL COUNTS ===")
    print(f"People: {total_people}/250")
    print(f"Events: {total_events}/70")
    print(f"Total:  {total_people + total_events}/320")

if __name__ == "__main__":
    main()

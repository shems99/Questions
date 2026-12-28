#!/usr/bin/env python3
"""Retry failed image downloads with longer delays."""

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

REQUEST_DELAY = 1.0  # Longer delay for retry

PEOPLE_MAPPINGS = {
    "Gypsy Rose Blanchard": "Gypsy Rose Blanchard",
    "Shrek": "Shrek (character)",
    "Homer Simpson": "Homer Simpson",
    "Peter Griffin": "Peter Griffin",
    "Eric Cartman": "Eric Cartman",
    "Bugs Bunny": "Bugs Bunny",
    "Darth Vader": "Darth Vader",
    "Yoda": "Yoda",
    "Luke Skywalker": "Luke Skywalker",
    "Harry Potter": "Harry Potter (character)",
    "Voldemort": "Lord Voldemort",
    "Gandalf": "Gandalf",
    "Gollum": "Gollum",
    "Batman": "Batman",
    "The Joker": "Joker (character)",
    "Spider-Man": "Spider-Man",
    "Superman": "Superman",
    "Iron Man": "Iron Man",
    "Thanos": "Thanos",
    "Deadpool": "Deadpool",
    "Walter White": "Walter White (Breaking Bad)",
    "Michael Scott": "Michael Scott (The Office)",
    "Tony Soprano": "Tony Soprano",
    "Forrest Gump": "Forrest Gump",
    "Jack Sparrow": "Jack Sparrow",
    "Rocky Balboa": "Rocky Balboa",
    "James Bond": "James Bond",
    "Indiana Jones": "Indiana Jones",
    "Godzilla": "Godzilla",
    "Santa Claus": "Santa Claus",
}

EVENT_MAPPINGS = {
    "The Great Depression": "Great Depression",
    "Roe v Wade": "Roe v. Wade",
    "Moon Landing": "Moon landing",
    "Fall of the Berlin Wall": "Fall of the Berlin Wall",
    "Signing of the Declaration of Independence": "United States Declaration of Independence",
    "Civil Rights March on Washington": "March on Washington for Jobs and Freedom",
    "Pearl Harbor": "Attack on Pearl Harbor",
    "D-Day": "Normandy landings",
    "The Cold War": "Cold War",
    "Cuban Missile Crisis": "Cuban Missile Crisis",
    "Watergate Scandal": "Watergate scandal",
    "Prohibition": "Prohibition in the United States",
    "The California Gold Rush": "California Gold Rush",
    "The Boston Tea Party": "Boston Tea Party",
    "The French Revolution": "French Revolution",
    "The Industrial Revolution": "Industrial Revolution",
    "Women's Suffrage (19th Amendment)": "Nineteenth Amendment to the United States Constitution",
    "End of Apartheid": "Apartheid",
    "Obama's 2008 Election": "2008 United States presidential election",
    "January 6 Capitol Riot": "January 6 United States Capitol attack",
    "9/11": "September 11 attacks",
    "Hiroshima": "Atomic bombings of Hiroshima and Nagasaki",
    "Sinking of the Titanic": "Sinking of the Titanic",
    "Chernobyl Nuclear Disaster": "Chernobyl disaster",
    "COVID-19 Pandemic": "COVID-19 pandemic",
    "Hurricane Katrina": "Hurricane Katrina",
    "Pompeii Eruption": "Eruption of Mount Vesuvius in 79 AD",
    "The Black Death": "Black Death",
    "The Holocaust": "The Holocaust",
    "Challenger Space Shuttle Disaster": "Space Shuttle Challenger disaster",
    "Hindenburg Disaster": "Hindenburg disaster",
    "Oklahoma City Bombing": "Oklahoma City bombing",
    "Boston Marathon Bombing": "Boston Marathon bombing",
    "Deepwater Horizon Oil Spill": "Deepwater Horizon oil spill",
    "Fukushima Nuclear Disaster": "Fukushima nuclear accident",
    "Titan Submersible Implosion": "Titan submersible implosion",
    "Maui Wildfires": "2023 Hawaii wildfires",
    "2008 Financial Crisis": "2007–2008 financial crisis",
    "iPhone Launch": "IPhone (1st generation)",
    "Woodstock": "Woodstock",
    "Live Aid": "Live Aid",
    "Y2K Panic": "Year 2000 problem",
    "Launch of YouTube": "YouTube",
    "Launch of TikTok": "TikTok",
    "Launch of ChatGPT": "ChatGPT",
    "Pokémon GO Summer": "Pokémon Go",
    "GameStop Short Squeeze": "GameStop short squeeze",
    "Bitcoin Hits $100,000": "Bitcoin",
    "First Super Bowl": "Super Bowl I",
    "Miracle on Ice": "Miracle on Ice",
    "Michael Jordan's \"Flu Game\"": "1997 NBA Finals",
    "The \"Malice at the Palace\"": "Pacers–Pistons brawl",
    "Mike Tyson Bites Holyfield's Ear": "Evander Holyfield vs. Mike Tyson II",
    "Janet Jackson Super Bowl Wardrobe Malfunction": "Super Bowl XXXVIII halftime show controversy",
}

FAILED_PEOPLE = [
    "Gypsy Rose Blanchard", "Shrek", "Homer Simpson", "Peter Griffin", "Eric Cartman",
    "Bugs Bunny", "Darth Vader", "Yoda", "Luke Skywalker", "Harry Potter",
    "Voldemort", "Gandalf", "Gollum", "Batman", "The Joker",
    "Spider-Man", "Superman", "Iron Man", "Thanos", "Deadpool",
    "Walter White", "Michael Scott", "Tony Soprano", "Forrest Gump", "Jack Sparrow",
    "Rocky Balboa", "James Bond", "Indiana Jones", "Godzilla", "Santa Claus",
]

FAILED_EVENTS = [
    "The Great Depression", "Roe v Wade", "Moon Landing", "Fall of the Berlin Wall",
    "Signing of the Declaration of Independence", "Civil Rights March on Washington",
    "Pearl Harbor", "D-Day", "The Cold War", "Cuban Missile Crisis",
    "Watergate Scandal", "Prohibition", "The California Gold Rush", "The Boston Tea Party",
    "The French Revolution", "The Industrial Revolution", "Women's Suffrage (19th Amendment)",
    "End of Apartheid", "Obama's 2008 Election", "January 6 Capitol Riot",
    "9/11", "Hiroshima", "Sinking of the Titanic", "Chernobyl Nuclear Disaster",
    "COVID-19 Pandemic", "Hurricane Katrina", "Pompeii Eruption", "The Black Death",
    "The Holocaust", "Challenger Space Shuttle Disaster", "Hindenburg Disaster",
    "Oklahoma City Bombing", "Boston Marathon Bombing", "Deepwater Horizon Oil Spill",
    "Fukushima Nuclear Disaster", "Titan Submersible Implosion", "Maui Wildfires",
    "2008 Financial Crisis", "iPhone Launch", "Woodstock", "Live Aid", "Y2K Panic",
    "Launch of YouTube", "Launch of TikTok", "Launch of ChatGPT", "Pokémon GO Summer",
    "GameStop Short Squeeze", "Bitcoin Hits $100,000", "First Super Bowl", "Miracle on Ice",
    "Michael Jordan's \"Flu Game\"", "The \"Malice at the Palace\"",
    "Mike Tyson Bites Holyfield's Ear", "Janet Jackson Super Bowl Wardrobe Malfunction",
]

def slugify(name):
    slug = name.lower()
    slug = slug.replace('"', '').replace("'", "")
    slug = slug.replace(' ', '-').replace('/', '-').replace('.', '')
    slug = ''.join(c for c in slug if c.isalnum() or c == '-')
    slug = '-'.join(filter(None, slug.split('-')))
    return slug[:60]

def fetch_image_url(wiki_title, retries=3):
    for attempt in range(retries):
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
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < retries - 1:
                wait = (attempt + 1) * 5
                print(f"  Rate limited, waiting {wait}s...", end=" ", flush=True)
                time.sleep(wait)
                continue
            print(f"  HTTP {e.code}", end=" ")
        except Exception as e:
            print(f"  Error: {e}", end=" ")
        if attempt < retries - 1:
            time.sleep(1)
    return None

def download_image(url, filepath, retries=3):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
            with urllib.request.urlopen(req, timeout=30) as response:
                data = response.read()
                if len(data) < 500:
                    return False
                with open(filepath, 'wb') as f:
                    f.write(data)
                return True
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < retries - 1:
                wait = (attempt + 1) * 5
                time.sleep(wait)
                continue
        except Exception:
            pass
        if attempt < retries - 1:
            time.sleep(1)
    return False

def process_item(name, mappings, output_dir):
    slug = slugify(name)
    
    # Check if exists
    for ext in ['.jpg', '.webp', '.png', '.gif']:
        filepath = output_dir / f"{slug}{ext}"
        if filepath.exists() and filepath.stat().st_size > 500:
            return name, True, "cached"
    
    wiki_title = mappings.get(name, name)
    img_url = fetch_image_url(wiki_title)
    
    if not img_url:
        return name, False, "no image"
    
    url_lower = img_url.lower()
    if '.png' in url_lower:
        ext = '.png'
    elif '.webp' in url_lower:
        ext = '.webp'
    elif '.gif' in url_lower:
        ext = '.gif'
    else:
        ext = '.jpg'
    
    filepath = output_dir / f"{slug}{ext}"
    
    if download_image(img_url, filepath):
        return name, True, ext
    
    return name, False, "download failed"

def main():
    print("Retrying failed images with longer delays...\n")
    
    print("--- PEOPLE ---")
    people_success = 0
    for i, name in enumerate(FAILED_PEOPLE, 1):
        print(f"[{i:2d}/{len(FAILED_PEOPLE)}] {name}...", end=" ", flush=True)
        name, success, msg = process_item(name, PEOPLE_MAPPINGS, PEOPLE_DIR)
        status = "✓" if success else "✗"
        print(f"{status} {msg}")
        if success:
            people_success += 1
        time.sleep(REQUEST_DELAY)
    
    print("\n--- EVENTS ---")
    events_success = 0
    for i, name in enumerate(FAILED_EVENTS, 1):
        print(f"[{i:2d}/{len(FAILED_EVENTS)}] {name}...", end=" ", flush=True)
        name, success, msg = process_item(name, EVENT_MAPPINGS, EVENTS_DIR)
        status = "✓" if success else "✗"
        print(f"{status} {msg}")
        if success:
            events_success += 1
        time.sleep(REQUEST_DELAY)
    
    print(f"\n=== RETRY RESULTS ===")
    print(f"PEOPLE: {people_success}/{len(FAILED_PEOPLE)}")
    print(f"EVENTS: {events_success}/{len(FAILED_EVENTS)}")
    
    # Count total
    total_people = len(list(PEOPLE_DIR.glob('*.*')))
    total_events = len(list(EVENTS_DIR.glob('*.*')))
    print(f"\nTOTAL FILES: People={total_people}, Events={total_events}")

if __name__ == "__main__":
    main()

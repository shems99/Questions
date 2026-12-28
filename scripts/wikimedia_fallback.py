#!/usr/bin/env python3
"""Try Wikimedia Commons for remaining difficult items."""

import os
import sys
import json
import time
import urllib.request
import urllib.parse
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
PROJECT_ROOT = SCRIPT_DIR.parent
PEOPLE_DIR = PROJECT_ROOT / "shared" / "images" / "people"
EVENTS_DIR = PROJECT_ROOT / "shared" / "images" / "events"

USER_AGENT = "QultureGameBot/1.0 (https://github.com/qulture; contact@qulture.com) Python/3"
COMMONS_API = "https://commons.wikimedia.org/w/api.php"

REQUEST_DELAY = 1.5

# Specific searches for difficult items
COMMONS_SEARCHES = {
    # People
    "Gypsy Rose Blanchard": "Gypsy Rose Blanchard mugshot",
    "Shrek": "Shrek character ogre",
    "Eric Cartman": "South Park Cartman",
    "Darth Vader": "Darth Vader costume helmet",
    "Yoda": "Yoda puppet",
    "Voldemort": "Voldemort",
    "Gandalf": "Gandalf",
    "Batman": "Batman cosplay costume",
    "The Joker": "Joker cosplay",
    "Spider-Man": "Spider-Man cosplay",
    "Superman": "Superman cosplay statue",
    "Iron Man": "Iron Man armor",
    "Thanos": "Thanos",
    "Deadpool": "Deadpool cosplay",
    "Michael Scott": "Steve Carell",
    "Forrest Gump": "Tom Hanks Forrest Gump",
    "James Bond": "Daniel Craig Bond",
    "Indiana Jones": "Indiana Jones Harrison Ford",
    # Events
    "Roe v Wade": "Roe v Wade protest",
    "Live Aid": "Live Aid 1985 Wembley",
    "Launch of TikTok": "TikTok logo",
    "Pokémon GO Summer": "Pokemon Go phone",
    "GameStop Short Squeeze": "GameStop logo store",
    "Michael Jordan's \"Flu Game\"": "Michael Jordan Bulls",
    "Mike Tyson Bites Holyfield's Ear": "Tyson Holyfield",
    "Janet Jackson Super Bowl Wardrobe Malfunction": "Janet Jackson",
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

def search_commons(query):
    """Search Wikimedia Commons for images."""
    try:
        params = {
            'action': 'query',
            'generator': 'search',
            'gsrsearch': f'filetype:bitmap {query}',
            'gsrlimit': 5,
            'prop': 'imageinfo',
            'iiprop': 'url|size',
            'iiurlwidth': 500,
            'format': 'json',
        }
        url = f"{COMMONS_API}?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
        with urllib.request.urlopen(req, timeout=20) as response:
            data = json.loads(response.read().decode('utf-8'))
            pages = data.get('query', {}).get('pages', {})
            for page_id, page_data in pages.items():
                if 'imageinfo' in page_data:
                    for info in page_data['imageinfo']:
                        # Prefer thumbnail URL
                        if 'thumburl' in info:
                            return info['thumburl']
                        elif 'url' in info:
                            return info['url']
    except Exception as e:
        print(f"  Error: {e}")
    return None

def download_image(url, filepath):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
        with urllib.request.urlopen(req, timeout=30) as response:
            data = response.read()
            if len(data) < 500:
                return False
            # Check magic bytes
            is_valid = (data[:2] == b'\xff\xd8' or  # JPEG
                       data[:8] == b'\x89PNG\r\n\x1a\n' or  # PNG
                       data[:6] in (b'GIF87a', b'GIF89a') or  # GIF
                       (len(data) > 12 and data[8:12] == b'WEBP'))  # WEBP
            if not is_valid:
                return False
            with open(filepath, 'wb') as f:
                f.write(data)
            return True
    except Exception as e:
        print(f"  Download error: {e}")
    return False

def main():
    print("Trying Wikimedia Commons for remaining items...\n")
    
    successes = 0
    for name, search_query in COMMONS_SEARCHES.items():
        # Determine output directory
        is_event = name in [
            "Roe v Wade", "Live Aid", "Launch of TikTok", "Pokémon GO Summer",
            "GameStop Short Squeeze", "Michael Jordan's \"Flu Game\"",
            "Mike Tyson Bites Holyfield's Ear", "Janet Jackson Super Bowl Wardrobe Malfunction"
        ]
        output_dir = EVENTS_DIR if is_event else PEOPLE_DIR
        slug = slugify(name)
        
        if file_exists(output_dir, slug):
            print(f"{name}... ✓ cached")
            successes += 1
            continue
        
        print(f"{name}...", end=" ", flush=True)
        img_url = search_commons(search_query)
        
        if img_url:
            url_lower = img_url.lower()
            ext = '.png' if '.png' in url_lower else '.jpg'
            filepath = output_dir / f"{slug}{ext}"
            
            if download_image(img_url, filepath):
                print(f"✓ commons")
                successes += 1
            else:
                print("✗ download failed")
        else:
            print("✗ not found")
        
        time.sleep(REQUEST_DELAY)
    
    # Final counts
    total_people = len([f for f in PEOPLE_DIR.glob('*.*') if f.stat().st_size > 500])
    total_events = len([f for f in EVENTS_DIR.glob('*.*') if f.stat().st_size > 500])
    print(f"\n=== FINAL COUNTS ===")
    print(f"People: {total_people}/250")
    print(f"Events: {total_events}/70")
    print(f"Total:  {total_people + total_events}/320")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Fetch images for QULTURE game bank from Wikipedia.
Downloads images for 250 People/Characters and 70 Events.
"""

import os
import sys
import json
import time
import urllib.request
import urllib.parse
from pathlib import Path

# Base paths
SCRIPT_DIR = Path(__file__).parent
PROJECT_ROOT = SCRIPT_DIR.parent
IMAGES_DIR = PROJECT_ROOT / "shared" / "images"
PEOPLE_DIR = IMAGES_DIR / "people"
EVENTS_DIR = IMAGES_DIR / "events"

# Create directories
PEOPLE_DIR.mkdir(parents=True, exist_ok=True)
EVENTS_DIR.mkdir(parents=True, exist_ok=True)

# Wikipedia API settings
USER_AGENT = "QultureGameBot/1.0 (https://github.com/qulture; contact@qulture.com) Python/3"
WIKI_API = "https://en.wikipedia.org/w/api.php"

# Rate limiting
REQUEST_DELAY = 0.15

# Name to Wikipedia title mappings
PEOPLE_MAPPINGS = {
    "Obama": "Barack Obama",
    "Diddy": "Sean Combs",
    "The Notorious B.I.G.": "The Notorious B.I.G.",
    "Dwayne \"The Rock\" Johnson": "Dwayne Johnson",
    "Tupac Shakur": "Tupac Shakur",
    "El Chapo": "Joaquín Guzmán",
    "Luigi Mangione": "Luigi Mangione",
    "The Weeknd": "The Weeknd",
    "Tekashi 6ix9ine": "6ix9ine",
    "MrBeast": "MrBeast",
    "PewDiePie": "PewDiePie",
    "IShowSpeed": "IShowSpeed",
    "Kai Cenat": "Kai Cenat",
    "Bad Bunny": "Bad Bunny",
    "Stone Cold Steve Austin": "Stone Cold Steve Austin",
    "The Undertaker": "The Undertaker (wrestler)",
    "The Joker": "Joker (character)",
    "Spider-Man": "Spider-Man",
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
    "Shrek": "Shrek (character)",
    "SpongeBob SquarePants": "SpongeBob SquarePants (character)",
    "Patrick Star": "Patrick Star",
    "Homer Simpson": "Homer Simpson",
    "Peter Griffin": "Peter Griffin",
    "Eric Cartman": "Eric Cartman",
    "Mickey Mouse": "Mickey Mouse",
    "Bugs Bunny": "Bugs Bunny",
    "Scooby-Doo": "Scooby-Doo (character)",
    "Garfield": "Garfield",
    "Winnie the Pooh": "Winnie-the-Pooh",
    "Barbie": "Barbie",
    "Mario": "Mario",
    "Luigi": "Luigi",
    "Pikachu": "Pikachu",
    "Sonic the Hedgehog": "Sonic the Hedgehog",
    "Darth Vader": "Darth Vader",
    "Yoda": "Yoda",
    "Luke Skywalker": "Luke Skywalker",
    "Harry Potter": "Harry Potter (character)",
    "Voldemort": "Lord Voldemort",
    "Gandalf": "Gandalf",
    "Gollum": "Gollum",
    "Batman": "Batman",
    "Superman": "Superman",
    "Drake": "Drake (musician)",
    "Prince": "Prince (musician)",
}

EVENT_MAPPINGS = {
    "9/11": "September 11 attacks",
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
    "The Beatles on The Ed Sullivan Show": "The Beatles on The Ed Sullivan Show",
    "Taylor Swift's Eras Tour": "The Eras Tour",
    "Barbenheimer": "Barbenheimer",
    "Area 51 Raid": "Storm Area 51",
    "Fyre Festival": "Fyre Festival",
    "Will Smith Slaps Chris Rock": "Will Smith–Chris Rock slapping incident",
    "O.J. Simpson Bronco Chase": "O. J. Simpson murder case",
    "Kanye Interrupts Taylor Swift": "2009 MTV Video Music Awards",
    "Harambe Incident": "Killing of Harambe",
    "The Dress (Blue/Black vs White/Gold)": "The dress",
    "Johnny Depp vs. Amber Heard Trial": "Depp v. Heard",
    "Assassination of JFK": "Assassination of John F. Kennedy",
    "Death of Princess Diana": "Death of Diana, Princess of Wales",
    "Death of Michael Jackson": "Death of Michael Jackson",
    "Death of Kobe Bryant": "Death of Kobe Bryant",
    "Death of Queen Elizabeth II": "Death and state funeral of Elizabeth II",
    "The Great Depression": "Great Depression",
}

PEOPLE = [
    "Johnny Depp", "Denzel Washington", "Leonardo DiCaprio", "Tom Cruise", "Morgan Freeman",
    "Keanu Reeves", "Will Smith", "Brad Pitt", "Angelina Jolie", "Robert Downey Jr.",
    "Samuel L. Jackson", "Nicolas Cage", "Jim Carrey", "Adam Sandler", "Danny DeVito",
    "Jack Black", "Arnold Schwarzenegger", "Dwayne \"The Rock\" Johnson", "Ryan Reynolds", "Margot Robbie",
    "Scarlett Johansson", "Meryl Streep", "Tom Hanks", "Robin Williams", "Heath Ledger",
    "Al Pacino", "Robert De Niro", "Jackie Chan", "Bruce Lee", "Clint Eastwood",
    "Marilyn Monroe", "Audrey Hepburn", "Charlie Chaplin", "Eddie Murphy", "Steve Carell",
    "Pedro Pascal", "Zendaya", "Timothée Chalamet", "Sydney Sweeney", "Jennifer Aniston",
    "Kurt Cobain", "Taylor Swift", "Beyoncé", "Rihanna", "Drake",
    "Eminem", "Snoop Dogg", "Tupac Shakur", "The Notorious B.I.G.", "Jay-Z",
    "Kendrick Lamar", "Travis Scott", "Lil Wayne", "Nicki Minaj", "Cardi B",
    "Billie Eilish", "Lady Gaga", "Madonna", "Britney Spears", "Michael Jackson",
    "Elvis Presley", "Freddie Mercury", "Prince", "David Bowie", "Bob Marley",
    "Jimi Hendrix", "John Lennon", "Paul McCartney", "Elton John", "Dolly Parton",
    "Johnny Cash", "Willie Nelson", "Ozzy Osbourne", "Post Malone", "Bad Bunny",
    "The Weeknd", "Justin Bieber", "Ariana Grande", "Sabrina Carpenter", "Frank Sinatra",
    "Jeffrey Epstein", "Kanye West", "Diddy", "O.J. Simpson", "Joe Exotic",
    "Andrew Tate", "Alex Jones", "Ghislaine Maxwell", "Bill Cosby", "R. Kelly",
    "Harvey Weinstein", "Charles Manson", "Ted Bundy", "Jeffrey Dahmer", "Al Capone",
    "Pablo Escobar", "El Chapo", "Bernie Madoff", "Jordan Belfort", "Sam Bankman-Fried",
    "Elizabeth Holmes", "Martin Shkreli", "Luigi Mangione", "Casey Anthony", "Gypsy Rose Blanchard",
    "Anna Delvey", "Lance Armstrong", "Tonya Harding", "Tekashi 6ix9ine", "Logan Paul",
    "Jake Paul", "Amber Heard", "Charlie Sheen", "Mike Tyson", "Dennis Rodman",
    "Antonio Brown", "Kim Jong Un", "Vladimir Putin", "Adolf Hitler", "Saddam Hussein",
    "Obama", "Donald Trump", "Joe Biden", "Hillary Clinton", "Bill Clinton",
    "George W. Bush", "Bernie Sanders", "Abraham Lincoln", "George Washington", "John F. Kennedy",
    "Richard Nixon", "Martin Luther King Jr.", "Malcolm X", "Rosa Parks", "Mahatma Gandhi",
    "Nelson Mandela", "Queen Elizabeth II", "Princess Diana", "Napoleon Bonaparte", "Julius Caesar",
    "Cleopatra", "Genghis Khan", "Albert Einstein", "Nikola Tesla", "Isaac Newton",
    "Marie Curie", "Stephen Hawking", "Elon Musk", "Jeff Bezos", "Mark Zuckerberg",
    "Steve Jobs", "Bill Gates", "Pope Francis", "Dalai Lama", "Greta Thunberg",
    "Michael Jordan", "LeBron James", "Kobe Bryant", "Shaquille O'Neal", "Steph Curry",
    "Tom Brady", "Patrick Mahomes", "Travis Kelce", "Tiger Woods", "Serena Williams",
    "Lionel Messi", "Cristiano Ronaldo", "Usain Bolt", "Michael Phelps", "Simone Biles",
    "Caitlin Clark", "Shohei Ohtani", "Babe Ruth", "Muhammad Ali", "Conor McGregor",
    "Floyd Mayweather", "Tony Hawk", "Wayne Gretzky", "John Cena", "Hulk Hogan",
    "Stone Cold Steve Austin", "The Undertaker", "Ric Flair", "Randy Savage", "Colin Kaepernick",
    "Oprah Winfrey", "Kim Kardashian", "Kylie Jenner", "Paris Hilton", "Joe Rogan",
    "Dave Chappelle", "Kevin Hart", "Chris Rock", "Jerry Seinfeld", "Conan O'Brien",
    "Jimmy Fallon", "Ellen DeGeneres", "Gordon Ramsay", "Guy Fieri", "Martha Stewart",
    "Bob Ross", "Steve Irwin", "Bill Nye", "MrBeast", "PewDiePie",
    "Kai Cenat", "IShowSpeed", "Dr. Phil", "Judge Judy", "Howard Stern",
    "Shrek", "SpongeBob SquarePants", "Patrick Star", "Homer Simpson", "Peter Griffin",
    "Eric Cartman", "Mickey Mouse", "Bugs Bunny", "Scooby-Doo", "Garfield",
    "Winnie the Pooh", "Barbie", "Mario", "Luigi", "Pikachu",
    "Sonic the Hedgehog", "Darth Vader", "Yoda", "Luke Skywalker", "Harry Potter",
    "Voldemort", "Gandalf", "Gollum", "Batman", "The Joker",
    "Spider-Man", "Superman", "Iron Man", "Thanos", "Deadpool",
    "Walter White", "Michael Scott", "Tony Soprano", "Forrest Gump", "Jack Sparrow",
    "Rocky Balboa", "James Bond", "Indiana Jones", "Godzilla", "Santa Claus",
]

EVENTS = [
    "The Great Depression", "Roe v Wade", "Moon Landing", "Fall of the Berlin Wall",
    "Signing of the Declaration of Independence", "Civil Rights March on Washington", "Pearl Harbor", "D-Day",
    "The Cold War", "Cuban Missile Crisis", "Watergate Scandal", "Prohibition",
    "The California Gold Rush", "The Boston Tea Party", "The French Revolution", "The Industrial Revolution",
    "Women's Suffrage (19th Amendment)", "End of Apartheid", "Obama's 2008 Election", "January 6 Capitol Riot",
    "9/11", "Hiroshima", "Sinking of the Titanic", "Chernobyl Nuclear Disaster",
    "COVID-19 Pandemic", "Hurricane Katrina", "Pompeii Eruption", "The Black Death",
    "The Holocaust", "Challenger Space Shuttle Disaster", "Hindenburg Disaster", "Oklahoma City Bombing",
    "Boston Marathon Bombing", "Deepwater Horizon Oil Spill", "Fukushima Nuclear Disaster", "Titan Submersible Implosion",
    "Maui Wildfires", "2008 Financial Crisis", "iPhone Launch", "Woodstock",
    "Live Aid", "Y2K Panic", "Launch of YouTube", "Launch of TikTok",
    "Launch of ChatGPT", "Pokémon GO Summer", "GameStop Short Squeeze", "Bitcoin Hits $100,000",
    "First Super Bowl", "Miracle on Ice", "Michael Jordan's \"Flu Game\"", "The \"Malice at the Palace\"",
    "Mike Tyson Bites Holyfield's Ear", "Janet Jackson Super Bowl Wardrobe Malfunction", "The Beatles on The Ed Sullivan Show", "Taylor Swift's Eras Tour",
    "Barbenheimer", "Area 51 Raid", "Fyre Festival", "Will Smith Slaps Chris Rock",
    "O.J. Simpson Bronco Chase", "Kanye Interrupts Taylor Swift", "Harambe Incident", "The Dress (Blue/Black vs White/Gold)",
    "Johnny Depp vs. Amber Heard Trial", "Assassination of JFK", "Death of Princess Diana", "Death of Michael Jackson",
    "Death of Kobe Bryant", "Death of Queen Elizabeth II",
]

def slugify(name):
    """Convert name to filesystem-safe slug."""
    slug = name.lower()
    slug = slug.replace('"', '').replace("'", "")
    slug = slug.replace(' ', '-').replace('/', '-').replace('.', '')
    slug = ''.join(c for c in slug if c.isalnum() or c == '-')
    slug = '-'.join(filter(None, slug.split('-')))
    return slug[:60]

def get_wikipedia_title(name, mappings):
    """Get the Wikipedia article title for a name."""
    return mappings.get(name, name)

def fetch_image_url(wiki_title):
    """Fetch image URL using MediaWiki API with pageimages prop."""
    try:
        # Use pithumbsize for thumbnail - Wikipedia's supported sizes
        params = {
            'action': 'query',
            'titles': wiki_title,
            'prop': 'pageimages',
            'pithumbsize': 500,  # Standard Wikipedia thumbnail size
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
        print(f"  API error: {e}")
    
    return None

def search_and_fetch_image(search_term):
    """Search Wikipedia and get image from first result."""
    try:
        params = {
            'action': 'query',
            'list': 'search',
            'srsearch': search_term,
            'srlimit': 3,
            'format': 'json',
        }
        url = f"{WIKI_API}?" + urllib.parse.urlencode(params)
        
        req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
        with urllib.request.urlopen(req, timeout=20) as response:
            data = json.loads(response.read().decode('utf-8'))
            
            results = data.get('query', {}).get('search', [])
            for result in results:
                title = result['title']
                img_url = fetch_image_url(title)
                if img_url:
                    return img_url
                    
    except Exception as e:
        print(f"  Search error: {e}")
    
    return None

def download_image(url, filepath):
    """Download image to file."""
    try:
        req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
        with urllib.request.urlopen(req, timeout=30) as response:
            data = response.read()
            
            if len(data) < 500:
                return False
            
            # Check for image magic bytes
            is_jpeg = data[:2] == b'\xff\xd8'
            is_png = data[:8] == b'\x89PNG\r\n\x1a\n'
            is_gif = data[:6] in (b'GIF87a', b'GIF89a')
            is_webp = len(data) > 12 and data[8:12] == b'WEBP'
            
            if not (is_jpeg or is_png or is_gif or is_webp):
                if b'<svg' in data[:1000].lower():
                    return False
            
            with open(filepath, 'wb') as f:
                f.write(data)
            
            return True
            
    except Exception as e:
        print(f"  Download error: {e}")
        return False

def process_item(name, mappings, output_dir):
    """Process a single item: fetch and download its image."""
    slug = slugify(name)
    
    # Check if already exists
    for ext in ['.jpg', '.webp', '.png', '.gif']:
        filepath = output_dir / f"{slug}{ext}"
        if filepath.exists() and filepath.stat().st_size > 500:
            return name, slug, True, "cached"
    
    # Get Wikipedia title
    wiki_title = get_wikipedia_title(name, mappings)
    
    # Try direct fetch
    img_url = fetch_image_url(wiki_title)
    
    # Fallback to search
    if not img_url:
        img_url = search_and_fetch_image(name)
    
    if not img_url:
        return name, slug, False, "no image"
    
    # Determine extension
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
        return name, slug, True, ext
    
    return name, slug, False, "download failed"

def main():
    print("=" * 60)
    print("QULTURE Image Fetcher")
    print("=" * 60)
    
    print(f"\nPEOPLE: {len(PEOPLE)} | EVENTS: {len(EVENTS)}")
    
    results = {'people': {'success': [], 'failed': []}, 'events': {'success': [], 'failed': []}}
    
    # Process PEOPLE
    print("\n--- PEOPLE ---")
    for i, name in enumerate(PEOPLE, 1):
        print(f"[{i:3d}/{len(PEOPLE)}] {name}...", end=" ", flush=True)
        name, slug, success, msg = process_item(name, PEOPLE_MAPPINGS, PEOPLE_DIR)
        status = "✓" if success else "✗"
        print(f"{status} {msg}")
        (results['people']['success'] if success else results['people']['failed']).append({'name': name, 'slug': slug})
        time.sleep(REQUEST_DELAY)
    
    # Process EVENTS
    print("\n--- EVENTS ---")
    for i, name in enumerate(EVENTS, 1):
        print(f"[{i:3d}/{len(EVENTS)}] {name}...", end=" ", flush=True)
        name, slug, success, msg = process_item(name, EVENT_MAPPINGS, EVENTS_DIR)
        status = "✓" if success else "✗"
        print(f"{status} {msg}")
        (results['events']['success'] if success else results['events']['failed']).append({'name': name, 'slug': slug})
        time.sleep(REQUEST_DELAY)
    
    # Summary
    print("\n" + "=" * 60)
    ps, pf = len(results['people']['success']), len(results['people']['failed'])
    es, ef = len(results['events']['success']), len(results['events']['failed'])
    print(f"PEOPLE: {ps}/{len(PEOPLE)} | EVENTS: {es}/{len(EVENTS)} | TOTAL: {ps+es}/{len(PEOPLE)+len(EVENTS)}")
    
    if results['people']['failed']:
        print("\nFailed PEOPLE:", [x['name'] for x in results['people']['failed']])
    if results['events']['failed']:
        print("\nFailed EVENTS:", [x['name'] for x in results['events']['failed']])
    
    # Save results
    with open(SCRIPT_DIR / "fetch_results.json", 'w') as f:
        json.dump(results, f, indent=2)
    
    return 0 if (pf == 0 and ef == 0) else 1

if __name__ == "__main__":
    sys.exit(main())

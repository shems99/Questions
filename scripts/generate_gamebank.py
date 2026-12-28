#!/usr/bin/env python3
"""Generate the shared/game-banks.js file with all items and image paths."""

import os
import json
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
PROJECT_ROOT = SCRIPT_DIR.parent
IMAGES_DIR = PROJECT_ROOT / "shared" / "images"
PEOPLE_DIR = IMAGES_DIR / "people"
EVENTS_DIR = IMAGES_DIR / "events"
OUTPUT_FILE = PROJECT_ROOT / "shared" / "game-banks.js"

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
    slug = name.lower()
    slug = slug.replace('"', '').replace("'", "")
    slug = slug.replace(' ', '-').replace('/', '-').replace('.', '')
    slug = ''.join(c for c in slug if c.isalnum() or c == '-')
    slug = '-'.join(filter(None, slug.split('-')))
    return slug[:60]

def find_image(output_dir, slug):
    """Find the image file for a slug, return relative path or null."""
    for ext in ['.jpg', '.webp', '.png', '.gif']:
        filepath = output_dir / f"{slug}{ext}"
        if filepath.exists() and filepath.stat().st_size > 500:
            return f"{slug}{ext}"
    return None

def escape_js_string(s):
    """Escape string for JavaScript."""
    return s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')

def main():
    print("Generating shared/game-banks.js...")
    
    # Build PEOPLE array
    people_items = []
    people_with_images = 0
    for name in PEOPLE:
        slug = slugify(name)
        img = find_image(PEOPLE_DIR, slug)
        if img:
            people_with_images += 1
        people_items.append({
            'name': name,
            'slug': slug,
            'image': f'people/{img}' if img else None
        })
    
    # Build EVENTS array
    events_items = []
    events_with_images = 0
    for name in EVENTS:
        slug = slugify(name)
        img = find_image(EVENTS_DIR, slug)
        if img:
            events_with_images += 1
        events_items.append({
            'name': name,
            'slug': slug,
            'image': f'events/{img}' if img else None
        })
    
    print(f"PEOPLE: {people_with_images}/{len(PEOPLE)} have images")
    print(f"EVENTS: {events_with_images}/{len(EVENTS)} have images")
    
    # Generate JavaScript
    js_content = '''/**
 * QULTURE Guessing Games Bank
 * 250 People & Famous Characters + 70 Events
 * Auto-generated - DO NOT EDIT MANUALLY
 */

(function(global) {
  'use strict';

  // Base path for images (relative to the HTML file)
  const IMAGE_BASE = '../shared/images/';

  // 250 People & Famous Characters
  const PEOPLE = [
'''
    
    for i, item in enumerate(people_items):
        name_escaped = escape_js_string(item['name'])
        if item['image']:
            js_content += f'    {{ name: "{name_escaped}", image: "{item["image"]}" }}'
        else:
            js_content += f'    {{ name: "{name_escaped}", image: null }}'
        if i < len(people_items) - 1:
            js_content += ','
        js_content += '\n'
    
    js_content += '''  ];

  // 70 Events
  const EVENTS = [
'''
    
    for i, item in enumerate(events_items):
        name_escaped = escape_js_string(item['name'])
        if item['image']:
            js_content += f'    {{ name: "{name_escaped}", image: "{item["image"]}" }}'
        else:
            js_content += f'    {{ name: "{name_escaped}", image: null }}'
        if i < len(events_items) - 1:
            js_content += ','
        js_content += '\n'
    
    js_content += '''  ];

  // Helper to get a random item from an array
  function getRandomItem(arr) {
    return arr[Math.floor(Math.random() * arr.length)];
  }

  // Shuffle array (Fisher-Yates)
  function shuffleArray(arr) {
    const shuffled = [...arr];
    for (let i = shuffled.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]];
    }
    return shuffled;
  }

  // Get full image URL given relative path
  function getImageUrl(relativePath, basePath) {
    if (!relativePath) return null;
    const base = basePath || IMAGE_BASE;
    return base + relativePath;
  }

  // Export the game bank
  const QultureGameBank = {
    PEOPLE: PEOPLE,
    EVENTS: EVENTS,
    PEOPLE_COUNT: PEOPLE.length,
    EVENTS_COUNT: EVENTS.length,
    IMAGE_BASE: IMAGE_BASE,
    getRandomPerson: () => getRandomItem(PEOPLE),
    getRandomEvent: () => getRandomItem(EVENTS),
    getRandomNumber: (min = 1, max = 99) => Math.floor(Math.random() * (max - min + 1)) + min,
    shufflePeople: () => shuffleArray(PEOPLE),
    shuffleEvents: () => shuffleArray(EVENTS),
    getImageUrl: getImageUrl,
  };

  // Export for different module systems
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = QultureGameBank;
  } else if (typeof define === 'function' && define.amd) {
    define(function() { return QultureGameBank; });
  } else {
    global.QultureGameBank = QultureGameBank;
  }

})(typeof window !== 'undefined' ? window : this);
'''
    
    # Write file
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write(js_content)
    
    print(f"Written to: {OUTPUT_FILE}")
    print(f"Total items: {len(PEOPLE)} people + {len(EVENTS)} events = {len(PEOPLE) + len(EVENTS)}")
    print(f"Images: {people_with_images + events_with_images}/{len(PEOPLE) + len(EVENTS)}")

if __name__ == "__main__":
    main()

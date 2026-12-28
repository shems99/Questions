/**
 * Guessing Games Data Banks
 * 
 * Easy to expand - just add new entries to the arrays below.
 * Used by both OG (pop-punk) and Green_Orange (A24) sites.
 */

const GUESSING_GAMES_DATA = {
  PEOPLE: [
    "Johnny Depp",
    "Jeffrey Epstein"
  ],
  
  EVENTS: [
    "9/11",
    "Hiroshima"
  ],
  
  // Numbers are generated dynamically (1-99), but we store range config here
  NUMBERS: {
    min: 1,
    max: 99
  }
};

// Export for use in HTML files
if (typeof window !== 'undefined') {
  window.GUESSING_GAMES_DATA = GUESSING_GAMES_DATA;
}

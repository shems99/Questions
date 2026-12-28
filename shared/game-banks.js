/**
 * Guessing Games Data Banks
 * Easy to expand - just add items to the arrays below!
 */

const GAME_BANKS = {
  people: [
    "Johnny Depp",
    "Jeffrey Epstein",
    "Obama",
    "Denzel Washington",
    "Kurt Cobain"
  ],
  events: [
    "9/11",
    "Hiroshima",
    "The Great Depression",
    "Roe v Wade",
    "iPhone Launch"
  ]
};

// Export for use in both sites
if (typeof module !== 'undefined' && module.exports) {
  module.exports = GAME_BANKS;
}

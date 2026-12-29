/**
 * QULTURE Hot Takes Bank
 * Easy-to-edit array of hot takes/controversial opinions
 * Add new takes to the array below
 */

(function(global) {
  'use strict';

  const HOT_TAKES = [
    "Pineapple belongs on pizza.",
    "Cereal is a soup.",
    "Hot dogs are sandwiches.",
    "Pop punk peaked in 2004.",
    "Tipping culture has gone too far."
  ];

  function getRandomTake() {
    return HOT_TAKES[Math.floor(Math.random() * HOT_TAKES.length)];
  }

  const QultureHotTakes = {
    TAKES: HOT_TAKES,
    COUNT: HOT_TAKES.length,
    getRandomTake: getRandomTake,
  };

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = QultureHotTakes;
  } else if (typeof define === 'function' && define.amd) {
    define(function() { return QultureHotTakes; });
  } else {
    global.QultureHotTakes = QultureHotTakes;
  }

})(typeof window !== 'undefined' ? window : this);

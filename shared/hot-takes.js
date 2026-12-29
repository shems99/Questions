/**
 * QULTURE Hot Takes Bank
 * Easy-to-edit array of hot takes/controversial opinions
 * Add new takes to the array below
 */

(function(global) {
  'use strict';

  const HOT_TAKES = [
    "Staying friends with your ex means one of you is still hoping.",
    "If you're homophobic, you're gay.",
    "Destination weddings are a polite way to uninvite people.",
    "Most people settled for their partner, and their partner knows.",
    "Social media should cut you off at 65.",
    "There's nothing wrong with ghosting.",
    "You don't owe your parents anything for raising you. That was the job.",
    "Every boy should get a vasectomy at birth.",
    "\"Brutally honest\" people care more about the brutal part.",
    "The group chat is a form of psychological warfare.",
    "If your partner cheated once and you never found out, you're better off not knowing.",
    "Dogs don't belong in grocery stores. Your dog isn't special.",
    "Pet owners aren't mentally well.",
    "Most people aren't good. They've just never been tempted.",
    "Nobody's actually bad. The world just infects them.",
    "Splitting the bill on a first date is fine. Itemizing it is a crime.",
    "Chiropractors belong in prison.",
    "A small part of you enjoys it when your friends fail.",
    "Separate bedrooms are better for couples.",
    "You're not an introvert. You're just on your phone too much.",
    "Everyone should be required to get plastic surgery.",
    "Monogamy is something most people agree to, not something they want.",
    "If you're scanning your own groceries, the store owes you a discount.",
    "Parents have a favorite kid. The ones who deny it hardest have the most obvious one.",
    "Nobody owes you a reply to a \"happy birthday\" text.",
    "Unconditional love between adults is just having no standards.",
    "We need more ugly people in movies.",
    "If you need a \"talking stage\" longer than 3 weeks, the answer is no.",
    "Some people should need a license to have kids.",
    "Chasing happiness is overrated. Chase meaning.",
    "Most people who \"don't care what anyone thinks\" post about it daily.",
    "If you eat meat but couldn't kill the animal yourself, you're a hypocrite.",
    "A relationship ending doesn't mean it failed.",
    "Snooping through your partner's phone is wrong, but the people who do it are usually right.",
    "Automatic tips get you worse service.",
    "Pretty people get told they're funny, smart, and kind way more than they've earned.",
    "Gender reveal parties are for the parents' Instagram, not the baby.",
    "Society is falling apart because we think too much.",
    "Most friendships would end if one person stopped texting first.",
    "Dogs get more humanity from us than our own parents do.",
    "Most people don't want advice. They want a witness.",
    "Most charity would disappear if nobody was allowed to talk about it.",
    "Couples need to get comfortable farting around each other.",
    "Having kids because \"who'll take care of you when you're old\" is more selfish than not having them.",
    "If you were born 500 years ago, you'd have believed all the awful stuff too.",
    "\"Everything happens for a reason\" is only said by people it didn't happen to.",
    "Most people will be completely forgotten within 100 years, and living for a \"legacy\" is just ego.",
    "Fake-out deaths in movies are just lazy writing.",
    "Not using a bidet is gross.",
    "The R word is SO BACK.",
    "People are overmedicated.",
    "Snapchat Memories are superior to your camera roll.",
    "People who turn into self-help gurus after a breakup should just be quiet.",
    "Most faithful people just never got a good enough offer.",
    "If you stopped sleeping with your partner, you don't get to be shocked when they cheat.",
    "An emotional affair is worse than a drunk one-night stand.",
    "Most people would leave their partner if someone hotter and richer guaranteed them a yes.",
    "Marriage should expire every 5 years unless both people renew.",
    "If you have to tell your partner your body count, you should have to tell them your credit score too.",
    "Your partner has fantasized about one of your friends.",
    "A lot of parents regret having kids, and their kids can tell.",
    "Every baby should get a paternity test at birth. No exceptions.",
    "\"Staying together for the kids\" messes them up more than the divorce.",
    "If you can't afford kids, having them anyway is selfish.",
    "Most moms secretly judge their daughter's body.",
    "If your sibling wasn't related to you, you wouldn't be friends.",
    "Some people's funerals are a relief, and everyone in the room knows it.",
    "You'd let 100 strangers die to save your dog.",
    "Inheritance should be illegal. Earn your own.",
    "Everyone has a price for betraying their best friend. Yours is lower than you think.",
    "People over 75 should have to retake their driving test every year.",
    "Forgiveness is mostly for people too scared to get even.",
    "If you'd turn in a stranger for murder but not your brother, you don't have morals. You have favorites.",
    "Being ugly is a bigger disadvantage than being born poor.",
    "You've been happy about someone's breakup because it helped you.",
    "Most people post about tragedies for attention.",
    "Your friends have a group chat without you, and you're the topic.",
    "If everyone's thoughts went public for a day, no marriage would survive.",
    "Joining the military doesn't make you a hero.",
    "Half the people who say they have ADHD diagnosed themselves and are just scatterbrained.",
    "Some people blame their diagnosis when they're really just rude.",
    "You've already pictured who you'd date if your partner died.",
    "Someone in this room has lied to you this week, and you know who.",
    "Most people wouldn't date themselves.",
    "If your best friend got rich tomorrow, you'd like them less."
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

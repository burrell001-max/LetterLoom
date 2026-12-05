"""The site's tools, in one place.

Everything that lists tools is generated from `TOOLS`: the header dropdown
(seo_build.nav_html) and the home page cards (seo_build.home_cards). Adding a
tool is one entry here plus its translations in lang.js (the menu label, keyed
by href) and lang-new.js (the card copy).

    href   the page, relative to the site root
    menu   the English label in the header dropdown
    card   (title, description) for the home page card, or None for a tool
           that is only linked from the menu

The order is the menu order, and the home page cards follow it.
"""

TOOLS = [
    {'href': 'index.html', 'menu': 'Word Unscrambler', 'card': None},
    {'href': 'word-checker.html', 'menu': 'Word Checker',
     'card': ('Scrabble Word Checker',
              'Validity, points in both games, definitions, hooks and anagrams '
              'for any word.')},
    {'href': 'wordle-solver.html', 'menu': 'Wordle Solver',
     'card': ('Wordle Solver and Crossword Helper',
              'Enter green, yellow and gray letters; get matching words ranked '
              'as best guesses.')},
    {'href': 'quordle-solver.html', 'menu': 'Quordle Solver',
     'card': ('Quordle Solver',
              'Track four boards at once and get the best shared guess.')},
    {'href': 'spelling-bee-solver.html', 'menu': 'Spelling Bee Solver',
     'card': ('Spelling Bee Solver',
              'Every word and pangram for the seven letters, with scores.')},
    {'href': 'boggle-solver.html', 'menu': 'Boggle Solver',
     'card': ('Boggle Solver',
              'Type a 4\u00d74 board and see every word you can trace, '
              'with points.')},
    {'href': 'bingo-finder.html', 'menu': 'Bingo Finder',
     'card': ('Bingo Finder',
              'Find seven- and eight-letter bingos from your rack, and which '
              'tile completes one.')},
    {'href': 'daily-rack.html', 'menu': 'Daily Rack',
     'card': ('Daily Rack Puzzle',
              'A new seven-tile puzzle every day. Same rack for everyone, '
              'always a hidden bingo.')},
    {'href': 'letter-counter.html', 'menu': 'Letter Counter',
     'card': ('Letter Counter',
              'Count and value the letters on your rack in one paste.')},
    {'href': 'scrabble-score-calculator.html',
     'menu': 'Scrabble Score Calculator',
     'card': ('Score Calculator',
              'Score a play with letter and word bonuses in the right order.')},
    {'href': 'tile-bag.html', 'menu': 'Tile Bag',
     'card': ('Tile Bag Tracker',
              'Track the 100 tiles and the odds of your next draw.')},
    {'href': 'word-ladder.html', 'menu': 'Word Ladder',
     'card': ('Word Ladder Finder',
              'Walk from one word to another, one letter at a time.')},
    {'href': 'word-lists.html', 'menu': 'Word Lists', 'card': None},
]

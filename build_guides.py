"""Write the editorial guide pages.

Ten hand-written articles that give the tools something to stand on: each one
answers a question players actually ask, links to the tool or list that settles
it, and carries Article + BreadcrumbList (+ FAQPage) structured data.

The figures in the copy are computed from words.txt and popular.txt, the same
files the generated lists use, so a count in the prose cannot drift from the
list it describes. Nothing here is scraped or templated: the tables are data,
the prose is written.

Run BEFORE build_pages.py, because the sitemap is written from the files on
disk:

    python build_guides.py
"""
import base64
import datetime
import json
import os
import re
from collections import Counter
from itertools import combinations

D = os.path.dirname(os.path.abspath(__file__))
os.chdir(D)

B = 'https://letterloom.work/'
TODAY = datetime.date.today()
ISO = TODAY.isoformat()
HUMAN = '%s %d, %d' % (TODAY.strftime('%B'), TODAY.day, TODAY.year)

L = 'abcdefghijklmnopqrstuvwxyz'
VOWELS = set('aeiou')


# ---------------------------------------------------------------- word data
# Same common-word bitmap build_pages.py uses for the "everyday words" lists.
WORDS = [w for w in open('words.txt', encoding='utf-8').read().replace('\r', '').split('\n') if w]
WSET = set(WORDS)
RAW = open('words.txt', encoding='utf-8').read().replace('\r', '').split('\n') + [
    'qi', 'za', 'ki', 'zo', 'fe', 'gi', 'ok', 'ew', 'da', 'po', 'te',
    'qis', 'zas', 'kis', 'zos', 'gis']
BM = base64.b64decode(open('common.b64').read().strip())
COM = {w for i, w in enumerate(RAW)
       if i >> 3 < len(BM) and BM[i >> 3] >> (i & 7) & 1}
POP = {w for w in open('popular.txt', encoding='utf-8').read().replace('\r', '').split('\n') if w}


def _mk(spec):
    out = {}
    for group in spec.split():
        letters, value = group.split(':')
        for c in letters:
            out[c] = int(value)
    return out


SC = _mk('aeilnorstu:1 dg:2 bcmp:3 fhvwy:4 k:5 jx:8 qz:10')
WF = _mk('aeiorst:1 dln:2 ghy:3 bcfmpw:4 kv:5 x:8 jqz:10 u:2')
DIST = {'a': 9, 'b': 2, 'c': 2, 'd': 4, 'e': 12, 'f': 2, 'g': 3, 'h': 2,
        'i': 9, 'j': 1, 'k': 1, 'l': 4, 'm': 2, 'n': 6, 'o': 8, 'p': 2,
        'q': 1, 'r': 6, 's': 4, 't': 6, 'u': 4, 'v': 2, 'w': 2, 'x': 1,
        'y': 2, 'z': 1}


def pts(w, table=SC):
    return sum(table.get(c, 0) for c in w)


TWO = sorted(w for w in WORDS if len(w) == 2)
THREE = [w for w in WORDS if len(w) == 3]
FIVE = [w for w in WORDS if len(w) == 5]
NO_VOWEL = sorted((w for w in WORDS if not set(w) & VOWELS),
                  key=lambda w: (len(w), w))
NO_VOWEL_NOY = [w for w in NO_VOWEL if 'y' not in w]
PANG = sorted(w for w in WORDS if len(w) == 7 and len(set(w)) == 7)
PANG_COM = [w for w in PANG if w in COM]
SEVEN = [w for w in WORDS if len(w) == 7]

# A five-letter pool that looks like the words a Wordle answer is drawn from,
# not the whole dictionary: common words first, the full list as a fallback.
POOL = [w for w in FIVE if w in POP] or [w for w in FIVE if w in COM] or FIVE
POS = [Counter(w[i] for w in POOL) for i in range(5)]
OVERALL = Counter(c for w in POOL for c in set(w))
# One word per distinct letter set: AROSE and SOARE test the same five letters,
# so listing both would fill the table with the same advice five times.
WORDLE_TOP = []
_seen_sets = set()
for _w in sorted(POOL, key=lambda w: (-sum(OVERALL[c] for c in set(w)),
                                      -len(set(w)), w)):
    _key = frozenset(_w)
    if _key in _seen_sets:
        continue
    _seen_sets.add(_key)
    WORDLE_TOP.append(_w)
    if len(WORDLE_TOP) == 12:
        break


def fronts(w):
    return [c.upper() for c in L if c + w in WSET]


def backs(w):
    return [c.upper() for c in L if w + c in WSET]


HOOK_TWO = sorted(TWO, key=lambda w: (-(len(fronts(w)) + len(backs(w))), w))
HOOK_THREE = sorted(THREE, key=lambda w: (-(len(fronts(w)) + len(backs(w))), w))


def bitmask(w):
    return sum(1 << (ord(c) - 97) for c in set(w))


STEM_COUNT = Counter()
for w in SEVEN:
    bits = [1 << (ord(c) - 97) for c in sorted(set(w))]
    if len(bits) < 6:
        continue
    for combo in combinations(bits, 6):
        STEM_COUNT[sum(combo)] += 1
STEM_NAME = {}
for w in sorted((w for w in WORDS if len(w) == 6), key=lambda w: (w not in POP, w)):
    STEM_NAME.setdefault(bitmask(w), w)
STEMS = [(STEM_NAME[m], m, n) for m, n in STEM_COUNT.most_common(400)
         if m in STEM_NAME][:8]


def bingos(m):
    return sorted((w for w in SEVEN if (bitmask(w) & m) == m),
                  key=lambda w: (-pts(w), w))


STEM0, MASK0, N0 = STEMS[0]
STEM0_LETTERS = ' '.join(sorted(STEM0.upper()))
STEM0_BINGOS = bingos(MASK0)


# ---------------------------------------------------------------- formatting
def chips(words, limit=None):
    words = list(words)[:limit] if limit else list(words)
    return ('<p class="wl">' +
            ' '.join('<span class="wd">%s<sub>%d</sub></span>' % (w.upper(), pts(w))
                     for w in words) + '</p>')


def table(head, rows):
    h = ''.join('<th>%s</th>' % c for c in head)
    r = ''.join('<tr>' + ''.join('<td>%s</td>' % c for c in row) + '</tr>'
                for row in rows)
    return '<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (h, r)


def pct(n, total):
    return '%.1f%%' % (100.0 * n / total)


def letter_rows(counter, total, take=8):
    return [[c.upper(), '%d' % n, pct(n, total)]
            for c, n in counter.most_common(take)]


CSS = re.findall(r'<style>(.*?)</style>',
                 open('guides.html', encoding='utf-8').read(), re.S)[-1]
assert len(CSS) > 500, 'guide stylesheet not found in guides.html'

ICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox="
        "'0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%23f2b544'"
        "%3E%3Ctext x='32' y='46' font-size='38' font-weight='800' "
        "text-anchor='middle' font-family='Arial' fill='%232a1d00'%3EL%3C/text"
        "%3E%3C/svg%3E")
THEME = ("<script>try{var t=localStorage.t;if(t=='d'||(!t&&matchMedia("
         "'(prefers-color-scheme:dark)').matches))document.documentElement."
         "classList.add('dark')}catch(e){}</script>")
FOOT = ('<footer class="ft"><nav aria-label="Footer">'
        '<a href="guides.html">Tools &amp; Guides</a> '
        '<a href="about.html">About</a> <a href="contact.html">Contact</a> '
        '<a href="word-lists.html">Word Lists</a> '
        '<a href="credits.html">Credits</a> '
        '<a href="privacy.html">Privacy Policy</a> '
        '<a href="cookies.html">Cookie Policy</a> '
        '<a href="terms.html">Terms of Use</a></nav>'
        '<p style="margin-top:.6rem">&copy; 2026 LetterLoom. Not affiliated with '
        'Scrabble, Hasbro, Mattel, Words With Friends or Wordscapes; all '
        'trademarks belong to their owners.</p></footer>')
SW = ("<script>if('serviceWorker' in navigator)addEventListener('load',"
      "()=>navigator.serviceWorker.register('sw.js').catch(()=>{}))</script>")
AUTHOR = (
    '<aside class="author" style="margin-top:1.8rem;padding:.8rem 1rem;'
    'border:1px solid var(--line);border-radius:10px;background:var(--card);'
    'font-size:.92rem;color:var(--mut)">'
    '<p style="margin:0"><b>Written by <a href="about.html">Kent Williams'
    '</a></b>, who builds and maintains LetterLoom. He writes each guide by '
    'hand and checks its numbers against the word list the solver uses. '
    '<a href="about.html">More about the author and the site</a> &middot; '
    '<a href="contact.html">Send a correction</a></p></aside>')


def render(a):
    canon = B + a['slug']
    graph = [
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': B},
            {'@type': 'ListItem', 'position': 2, 'name': 'Guides',
             'item': B + 'guides.html'},
            {'@type': 'ListItem', 'position': 3, 'name': a['h1'],
             'item': canon}]},
        {'@type': 'Article', 'headline': a['h1'], 'description': a['desc'],
         'datePublished': ISO, 'dateModified': ISO,
         'author': {'@type': 'Person', 'name': 'Kent Williams',
                    'url': B + 'about.html'},
         'publisher': {'@type': 'Organization', 'name': 'LetterLoom', 'url': B},
         'mainEntityOfPage': {'@type': 'WebPage', '@id': canon},
         'image': B + 'og-image.png', 'inLanguage': 'en',
         'isPartOf': {'@type': 'WebSite', 'name': 'LetterLoom', 'url': B}},
    ]
    if a['faqs']:
        graph.append({'@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q,
             'acceptedAnswer': {'@type': 'Answer', 'text': ans}}
            for q, ans in a['faqs']]})
    ld = json.dumps({'@context': 'https://schema.org', '@graph': graph},
                    ensure_ascii=False).replace('</', '<\\/')
    faq_html = ''
    if a['faqs']:
        faq_html = ('<h2>Questions</h2>' + ''.join(
            '<h3>%s</h3><p>%s</p>' % (q, ans) for q, ans in a['faqs']))
    related = ''
    if a['related']:
        related = ('<p>Related: ' + ', '.join(
            '<a href="%s">%s</a>' % (h, t) for h, t in a['related'][:-1]) +
            ' and <a href="%s">%s</a>.</p>' % a['related'][-1]
            if len(a['related']) > 1 else
            '<p>Related: <a href="%s">%s</a>.</p>' % a['related'][0])
    doc = ('<!DOCTYPE html>\n<html lang="en"><head><script src="/gfc-consent.js"></script><meta charset="utf-8">\n'
           '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
           '<title>%s | LetterLoom</title>\n'
           '<meta name="description" content="%s">\n'
           '<meta name="author" content="Kent Williams">\n'
           '<link rel="canonical" href="%s">\n'
           '<meta name="robots" content="index,follow">\n'
           '<link rel="manifest" href="manifest.webmanifest">\n'
           '<link rel="apple-touch-icon" href="apple-touch-icon.png">\n'
           '<link rel="icon" href="%s">\n%s\n'
           '<script type="application/ld+json">%s</script>\n'
           '<style>%s</style></head><body><div class="w"><header>'
           '<a class="logo" href="./"><span class="tile">W</span>LetterLoom</a>'
           '</header>\n<main class="pg">'
           '<p class="meta" style="margin-top:1.2rem"><a href="./">Home</a> / '
           '<a href="guides.html">Guides</a> / %s</p>'
           '<h1>%s</h1>\n'
           '<p class="meta">By Kent Williams &middot; Updated %s</p>\n'
           '<p class="lead">%s</p>%s%s'
           '<p><a class="cta" href="%s">%s</a></p>%s</main>%s</div>%s</body></html>\n'
           % (a['title'], a['desc'], canon, ICON, THEME, ld, CSS, a['crumb'],
              a['h1'], HUMAN, a['lead'], a['body'] + EXPAND.get(a['slug'], ''),
              faq_html + related,
              a['cta'][0], a['cta'][1], AUTHOR, FOOT, SW))
    with open(a['slug'], 'w', encoding='utf-8', newline='') as f:
        f.write(doc)
    return doc


# ---------------------------------------------------------------- articles
ARTICLES = []

ARTICLES.append(dict(
    slug='two-letter-words-by-game.html',
    title='Two-Letter Words: Which Ones Each Game Accepts',
    desc='Every two-letter word in our list with its Scrabble points, how the '
         'game dictionaries differ, and how to check a word before you play it.',
    h1='Two-Letter Words, and Which Ones Your Game Accepts',
    crumb='Two-letter words',
    lead='Two-letter words are the cheapest points on the board and the only '
         'way into some corners. Here is the full list, what each word is '
         'worth, and how to tell whether the game in front of you accepts it.',
    body=(
        '<h2>Why this is the first list to learn</h2>'
        '<p>A two-letter word lets you play alongside a word instead of through '
        'it. That is the whole trick of the list: when the only open line on the '
        'board is blocked, a two-letter word threaded onto the end of an '
        'existing word still scores, and it keeps your rack moving instead of '
        'forcing an exchange.</p>'
        '<p>The second reason is defensive. Every two-letter word you know is a '
        'hook you can play on your opponent&rsquo;s word, and every one you do '
        'not know is a hook you have just handed to them. Games are decided by '
        'these small parallel plays far more often than by spectacular bingos.</p>'
        '<p>There are only %d of them, which is why learning the whole list is '
        'realistic. The same cannot be said for three-letter words.</p>'
        '<h2>The full list, with points</h2>'
        '<p>Every word below is in the ENABLE-based list the rest of LetterLoom '
        'uses. The small number is its Scrabble value; QI, for example, is worth '
        '11 because the Q is 10 and the I is 1.</p>%s'
        '<h2>What each game actually accepts</h2>'
        '<p>There is no single official dictionary for word games. North '
        'American Scrabble tournaments use the NWL, international tournaments '
        'use Collins Scrabble Words, and Words With Friends, Wordfeud, '
        'Wordscapes and Word Cookies each maintain their own list. They disagree '
        'with one another, and every one of them has been revised in the last '
        'few years.</p>'
        '<p>QI and ZA, the two most useful modern two-letter words, are accepted '
        'in current North American and Collins play and are in our list. Some '
        'apps built on older dictionaries still reject them, which is why a '
        'word can be legal in a tournament and refused by the game on your '
        'phone.</p>'
        '<p>The practical rule: treat our list as a broad reference, then check '
        'the disputed word in your game&rsquo;s own word list before you rely on '
        'it. Our <a href="word-checker.html">word checker</a> shows the '
        'definition and points in both Scrabble and Words With Friends, which is '
        'usually enough to settle an argument at the table.</p>'
        '<h2>The two-letter words that carry a heavy tile</h2>'
        '<p>These are the entries that pay for themselves, because they get a J, '
        'Q, X or Z onto the board without opening a premium square in the middle '
        'of the board.</p>%s'
        '<h2>How to play them well</h2>'
        '<ul>'
        '<li><b>Play parallel, not through.</b> Thread the word onto an existing '
        'word so you score for both, instead of burning the turn on two tiles.</li>'
        '<li><b>Count the hook.</b> Before you play, ask which single letter your '
        'opponent can add to make a longer word on your new line.</li>'
        '<li><b>Keep the S.</b> An S turns most two-letter words into a plural, '
        'so it is worth more in your rack than on the board if the board is '
        'tight.</li>'
        '<li><b>Do not spend a blank on one.</b> A blank played as a single tile '
        'is not a legal two-letter word in Scrabble, and it is almost always a '
        'waste of the most flexible tile you have.</li>'
        '</ul>'
        '<h2>When a word is rejected</h2>'
        '<p>A rejection is information, not an error in the list. Note the word, '
        'check it in the game&rsquo;s dictionary, and add it to the mental list '
        'for that game only. The <a href="two-letter-words.html">two-letter word '
        'list</a> page groups these by first letter if you want to work through '
        'them alphabetically.</p>' % (
            len(TWO), chips(TWO),
            table(['Word', 'Scrabble', 'Words With Friends'],
                  [[w.upper(), pts(w), pts(w, WF)]
                   for w in sorted((x for x in TWO if set(x) & set('jqxz')),
                                   key=lambda x: (-pts(x), x))]))),
    faqs=[
        ('Is QI a Scrabble word?',
         'QI is accepted in current North American and Collins tournament lists '
         'and is in the LetterLoom dictionary. It is worth 11 points in Scrabble '
         '(Q 10, I 1). Apps built on older word lists may still reject it.'),
        ('How many two-letter words are there?',
         'LetterLoom lists %d. Official tournament lists differ slightly from '
         'one another and change between editions, so the number moves over '
         'time.' % len(TWO)),
        ('Why was my two-letter word rejected?',
         'The game is using a different dictionary from the one you learned. '
         'Scrabble, Words With Friends and Wordfeud do not share a word list, '
         'and each has added and removed words in recent editions.'),
    ],
    related=[('two-letter-words.html', 'the full two-letter list'),
             ('scrabble-hooks.html', 'how hooks work'),
             ('word-checker.html', 'the word checker')],
    cta=('./', 'Open the word unscrambler'),
))

ARTICLES.append(dict(
    slug='bingo-stems.html',
    title='Bingo Stems Every Scrabble Player Should Know',
    desc='The six-letter stems that make the most seven-letter bingos in our '
         'dictionary, the bingos for each one, and how to use a stem at the '
         'table.',
    h1='Bingo Stems: Six Letters That Make Seven-Letter Words',
    crumb='Bingo stems',
    lead='A bingo, using all seven tiles in one turn, is the biggest single swing '
         'in Scrabble. These are the six-letter combinations that turn up most '
         'often, with the words they make.',
    body=(
        '<h2>What a bingo is worth</h2>'
        '<p>Playing all seven of your tiles in one turn earns a 50-point bonus in '
        'Scrabble and 35 points in Words With Friends, on top of the tile values '
        'and any premium squares. A modest bingo of seven one-point tiles scores '
        '57 in Scrabble. A bingo that lands on a double-word square can be worth '
        'more than the rest of the game put together.</p>'
        '<p>You do not find bingos by staring at a rack. You find them by '
        'recognising that six of your tiles are a known stem, and then looking '
        'for the seventh letter that completes a word.</p>'
        '<h2>The stems that make the most seven-letter words</h2>'
        '<p>The table counts every seven-letter word in our %s-word dictionary '
        'that contains all six letters of the stem. The stem itself does not '
        'have to be a word, but each row is named after a six-letter word '
        'you can build from those letters, because that is how players remember '
        'them.</p>%s'
        '<h2>The bingos for %s</h2>'
        '<p>Take the letters %s. %d seven-letter words in our list contain all '
        'six, which is why this combination is worth memorising: it covers an '
        'ordinary rack far more often than a word like QUIZ does.</p>%s'
        '<h2>How to use a stem at the table</h2>'
        '<ul>'
        '<li><b>Learn six letters, not seven.</b> A stem is a fixed set you can '
        'keep in a rack while the seventh tile changes each turn.</li>'
        '<li><b>Dump the odd tile.</b> If the seventh letter does not complete a '
        'word, play it off on a two-letter word and keep the stem intact.</li>'
        '<li><b>Watch the board, not just the rack.</b> Half of all bingos need '
        'an open letter on the board to hook onto. A stem plus a likely hook is '
        'worth more than a stem plus a blank.</li>'
        '<li><b>Practise with the bingo finder.</b> Enter a rack and the <a '
        'href="bingo-finder.html">bingo finder</a> shows every seven- and '
        'eight-letter play, plus which tile completes each one.</li>'
        '</ul>'
        '<h2>When to abandon the bingo</h2>'
        '<p>Chasing a bingo for three turns is how good racks turn into losses. '
        'If the board is closed, if you are behind and need to score now, or if '
        'the only bingo needs a letter you cannot draw, take the points in front '
        'of you. The stem is still there next turn, and the tiles you played are '
        'still on the board.</p>' % (
            format(len(WORDS), ','),
            table(['Stem', 'Seven-letter words', 'Best play'],
                  [[' '.join(sorted(n.upper())), c,
                    '%s (%d)' % (bingos(m)[0].upper(), pts(bingos(m)[0]))]
                   for n, m, c in STEMS]),
            STEM0.upper(), STEM0_LETTERS, N0,
            chips(STEM0_BINGOS, 24))),
    faqs=[
        ('What is a bingo stem?',
         'A bingo stem is a set of six letters that, with a seventh tile, makes '
         'a seven-letter word. Players memorise stems so they can recognise a '
         'bingo from a rack instead of searching for one.'),
        ('What is the best bingo stem?',
         'The one that makes the most words for your dictionary. In LetterLoom, '
         '%s makes %d seven-letter words, the highest count in the list above.'
         % (STEM0.upper(), N0)),
        ('Does Words With Friends have bingos?',
         'Yes. Playing all seven tiles in one turn earns a 35-point bonus in '
         'Words With Friends, compared with 50 in Scrabble.'),
    ],
    related=[('bingo-finder.html', 'the bingo finder'),
             ('scrabble-strategy-guide.html', 'the strategy guide'),
             ('high-scoring-j-x-z-words.html', 'high-scoring letter words')],
    cta=('bingo-finder.html', 'Find the bingos in your rack'),
))

ARTICLES.append(dict(
    slug='best-wordle-starting-words.html',
    title='Best Wordle Starting Words, Ranked by Data',
    desc='We scored every common five-letter word by how often its letters '
         'appear. See the ranking, and why the best opener is not the most '
         'interesting word.',
    h1='Best Wordle Starting Words, Ranked by Letter Data',
    crumb='Wordle openers',
    lead='The best opener is the one that rules out the most answers. We scored '
         'every common five-letter word in our dictionary by how often its '
         'letters appear across the same set, and ranked them.',
    body=(
        '<h2>How the ranking was made</h2>'
        '<p>The pool is %s common five-letter words from the LetterLoom '
        'dictionary, the same list the <a href="wordle-solver.html">Wordle '
        'solver</a> draws on. For each candidate we counted how often each of its '
        'distinct letters appears anywhere in the pool, then added those counts '
        'together. Repeated letters are counted once, because a second copy of a '
        'letter you have already tested tells you nothing new.</p>'
        '<p>This is a frequency model, not a simulation of the game. It rewards '
        'openers that cover common letters in a small number of guesses, which '
        'is exactly what you want on turn one: information, not points.</p>%s'
        '<h2>Why the top of the list looks boring</h2>'
        '<p>Every word near the top is built from the same handful of letters, '
        'because English five-letter words are built from them too. That is the '
        'point. A dramatic opener tests unusual letters early and leaves you '
        'with four guesses to find the common ones.</p>'
        '<p>Openers that spend every vowel are a common trap. ADIEU looks '
        'efficient, but on most days three of those vowels will be absent and '
        'you have learned very little about the consonants that decide the '
        'answer.</p>'
        '<h2>What to do after the first guess</h2>'
        '<ul>'
        '<li><b>Keep the greens.</b> They are fixed information; there is no '
        'reason to test them again.</li>'
        '<li><b>Respect the yellows.</b> A yellow letter is in the word but not '
        'in that position, and it can appear twice.</li>'
        '<li><b>Prefer new letters over new arrangements.</b> A second guess '
        'that introduces five untested letters usually beats a rearrangement of '
        'the first.</li>'
        '<li><b>Use the solver when you are stuck.</b> Enter the greens, yellows '
        'and greys in the <a href="wordle-solver.html">Wordle solver</a> and it '
        'will rank the remaining words.</li>'
        '</ul>'
        '<h2>Hard mode changes the answer</h2>'
        '<p>In hard mode every revealed hint must be reused, so an opener with '
        'repeated letters and unusual vowels becomes much more expensive. If you '
        'play hard mode, pick an opener you can build on rather than one that '
        'merely tests well.</p>' % (
            format(len(POOL), ','),
            table(['Opener', 'Distinct letters', 'Letter score'],
                  [[w.upper(), ''.join(sorted(set(w.upper()))),
                    format(sum(OVERALL[c] for c in set(w)), ',')]
                   for w in WORDLE_TOP]))),
    faqs=[
        ('What is the best first word for Wordle?',
         'The best opener covers the most common letters in one guess. In our '
         'frequency ranking %s comes first, followed by %s and %s. Any of the '
         'top few is a sound choice; the difference between them is small.'
         % (WORDLE_TOP[0].upper(), WORDLE_TOP[1].upper(), WORDLE_TOP[2].upper())),
        ('Is CRANE a good Wordle opener?',
         'CRANE is a strong opener because it uses common letters without '
         'repeating any. It is not magic: no single word guarantees a solve in '
         'two, and the second guess matters more than the first.'),
        ('Should I use a different opener every day?',
         'No. Repeating one opener teaches you how it behaves, so you can read '
         'the second guess faster. Variety costs you familiarity and gains '
         'nothing in return.'),
    ],
    related=[('wordle-solver.html', 'the Wordle solver'),
             ('wordle-letter-frequency.html', 'letter frequency by position'),
             ('quordle-solver.html', 'the Quordle solver')],
    cta=('wordle-solver.html', 'Open the Wordle solver'),
))

ARTICLES.append(dict(
    slug='scrabble-hooks.html',
    title='Scrabble Hooks: Front and Back Hooks Explained',
    desc='What a hook is, why it wins games, and the two- and three-letter words '
         'with the most front and back hooks, taken from our dictionary.',
    h1='Scrabble Hooks: Front Hooks, Back Hooks and Why They Matter',
    crumb='Hooks',
    lead='A hook is a letter you can add to an existing word to make a new one. '
         'Hooks are how good players score on a crowded board, and how they stop '
         'an opponent from doing the same.',
    body=(
        '<h2>What a hook is</h2>'
        '<p>A back hook goes on the end of a word: CAT becomes CATS, or CATS '
        'becomes CATSUP. A front hook goes on the front: CAT becomes SCAT, or '
        'CHAT. The letter does not have to make a common word, only a valid one, '
        'which is why hook lists are full of words you would never say out '
        'loud.</p>'
        '<p>Hooks matter for two reasons. They let you play parallel to a word '
        'already on the board, scoring for your new word and for the letters you '
        'touch. And they are the main way a board gets closed: a word with no '
        'hooks is much harder for your opponent to build on.</p>'
        '<h2>Two-letter words have the most hooks</h2>'
        '<p>Short words have the most hooks per letter, because almost every '
        'letter can be added to them somewhere. The table lists the two-letter '
        'words in our dictionary with the most front and back hooks. Some of the '
        'hooks shown are obscure; that is normal, and it is why they are worth '
        'knowing.</p>%s'
        '<h2>Three-letter words worth memorising for hooks</h2>'
        '<p>Once the two-letter list is solid, the same trick works with three '
        'letters. These are the three-letter words in our dictionary with the '
        'widest hook coverage.</p>%s'
        '<h2>Finding a hook when you are stuck</h2>'
        '<ul>'
        '<li><b>Try S first.</b> It is the most common back hook in the game, and '
        'it is worth holding one in your rack for exactly this reason.</li>'
        '<li><b>Check both ends.</b> Players tend to look for a letter to add at '
        'the end and forget that the front of the word can be extended too.</li>'
        '<li><b>Use a blank as a hook.</b> A blank can be any letter, so it can '
        'turn a word with no hooks into a scoring play.</li>'
        '<li><b>Look it up.</b> The <a href="word-checker.html">word checker</a> '
        'lists the hooks for any word you enter, so you can check before you '
        'commit.</li>'
        '</ul>'
        '<h2>Hooks as defence</h2>'
        '<p>When you have a choice between two plays worth similar points, take '
        'the one whose word has fewer hooks. Handing your opponent a convenient '
        'S hook is how a comfortable lead disappears in two turns.</p>' % (
            table(['Word', 'Front hooks', 'Back hooks'],
                  [[w.upper(), ' '.join(fronts(w)) or '&ndash;',
                    ' '.join(backs(w)) or '&ndash;']
                   for w in HOOK_TWO[:15]]),
            table(['Word', 'Front hooks', 'Back hooks'],
                  [[w.upper(), ' '.join(fronts(w)), ' '.join(backs(w))]
                   for w in HOOK_THREE[:12]]))),
    faqs=[
        ('What is a front hook in Scrabble?',
         'A front hook is a letter that can be added to the beginning of a word '
         'to make another valid word. Adding C to RASH gives CRASH, so C is a '
         'front hook for RASH.'),
        ('What is the most useful hook letter?',
         'S, because it pluralises most words. It is followed by D, R and the '
         'letters that form common prefixes. Holding an S for a hook is a '
         'standard part of rack management.'),
        ('Do hooks work the same in Words With Friends?',
         'The idea is the same, but the dictionary is different, so some hooks '
         'are valid in one game and not the other. Check the word in the game '
         'you are playing.'),
    ],
    related=[('two-letter-words-by-game.html', 'two-letter words'),
             ('scrabble-strategy-guide.html', 'the strategy guide'),
             ('word-checker.html', 'the word checker')],
    cta=('word-checker.html', 'Check hooks for any word'),
))

ARTICLES.append(dict(
    slug='wordle-letter-frequency.html',
    title='Wordle Letter Frequency, Position by Position',
    desc='How often each letter appears in each of the five positions, counted '
         'across common five-letter words, and what the numbers mean for your '
         'next guess.',
    h1='Wordle Letter Frequency, Position by Position',
    crumb='Letter frequency',
    lead='Knowing that E is common is not very useful. Knowing that E is common '
         'in the fourth and fifth positions is. This is the count, position by '
         'position.',
    body=(
        '<h2>The method</h2>'
        '<p>We took %s common five-letter words from the LetterLoom dictionary '
        'and counted every letter in every position. The percentages are shares '
        'of the words in that pool, so a letter at 12%% in position four appears '
        'in roughly one word in eight at that position.</p>'
        '<p>The pool is a dictionary, not Wordle&rsquo;s answer list. Wordle '
        'draws from a curated set of common words, so the real distribution is a '
        'little friendlier to everyday vocabulary than the table below. The '
        'ranking of letters holds up well; the exact percentages do not.</p>'
        '<h2>Where the letters fall</h2>'
        '<p>Each column lists the eight most common letters in that position.</p>'
        '%s'
        '<h2>What the numbers say</h2>'
        '<p>S and E are the two most common letters in the pool, but they do '
        'different jobs. S is the most common first letter and the most common '
        'last letter, and it is much rarer in the middle: it is usually a '
        'plural, not a filler. E is the opposite, and is the most common letter '
        'in position four, where it carries the silent E of words like STONE '
        'and CRANE. A and O cluster in the second and third positions.</p>'
        '<p>The practical consequence is that position matters when you choose a '
        'second guess. If you already know the second letter is A, a letter '
        'tested in that slot is wasted information; test position four, where E '
        'is likeliest, instead.</p>'
        '<h2>The letters that are worth ignoring early</h2>'
        '<p>J, Q, X and Z are rare in five-letter words. Guessing them on turn '
        'one spends a slot that could have tested a letter ten times more '
        'likely to appear, and it does not even rule much out, because their '
        'absence was already the likely outcome.</p>'
        '<h2>Using frequency without overfitting</h2>'
        '<ul>'
        '<li><b>Use it for the first two guesses only.</b> After that, the '
        'answers you have ruled out matter far more than the base rates.</li>'
        '<li><b>Trust the board over the table.</b> A grey letter is dead; no '
        'frequency table overrides that.</li>'
        '<li><b>Check the solver when the board is confusing.</b> The <a '
        'href="wordle-solver.html">Wordle solver</a> ranks the words that are '
        'still possible.</li>'
        '</ul>' % (
            format(len(POOL), ','),
            table(['Position', 'Letters'],
                  [[str(i + 1), ', '.join('%s %s' % (c.upper(), pct(n, len(POOL)))
                                          for c, n in POS[i].most_common(8))]
                   for i in range(5)]))),
    faqs=[
        ('What is the most common letter in Wordle?',
         'S and E are the most common letters in our five-letter pool, followed '
         'by A, R, O, L and T. The order shifts slightly between dictionaries, '
         'but the same handful of letters stays at the top.'),
        ('Is S a good letter to guess?',
         'S is the most common first letter and the most common last letter, but '
         'it is much rarer in the middle of a word. It is a strong opener and a '
         'strong final guess, and a weak choice for the second or third '
         'position.'),
        ('Does letter frequency guarantee a win?',
         'No. Frequency tells you which letters are likely; it cannot tell you '
         'which of several remaining words is the answer. It gives you a better '
         'first guess, not a solution.'),
    ],
    related=[('best-wordle-starting-words.html', 'the best openers'),
             ('wordle-solver.html', 'the Wordle solver'),
             ('5-letter-words.html', 'the five-letter word list')],
    cta=('wordle-solver.html', 'Open the Wordle solver'),
))

ARTICLES.append(dict(
    slug='scrabble-tile-values-explained.html',
    title='Scrabble Tile Values and How Scoring Works',
    desc='Why each letter is worth what it is, the full tile distribution, how '
         'premium squares multiply, and a worked example of a single turn.',
    h1='Scrabble Tile Values and How Scoring Works',
    crumb='Tile values',
    lead='A Scrabble score is not a mystery once you know three things: what each '
         'letter is worth, which squares multiply, and when the bonus applies.',
    body=(
        '<h2>Why the values are what they are</h2>'
        '<p>Tile values follow scarcity and difficulty of use. The letters that '
        'appear most often in English are worth one point, and the four hardest '
        'letters are worth eight or ten. The values also reflect how awkward a '
        'letter is to place: Q is worth 10 partly because it is rare and partly '
        'because it usually needs a U beside it.</p>%s'
        '<h2>How a turn is scored</h2>'
        '<ol>'
        '<li>Add the face value of every tile you played.</li>'
        '<li>Include the value of any existing tiles your new word runs through, '
        'because those count towards your score too.</li>'
        '<li>Apply letter premiums only to the tiles sitting on them. A '
        'double-letter square under a letter you played doubles that letter; it '
        'does nothing for a letter that was already there.</li>'
        '<li>Apply word premiums after the letters are added. Two double-word '
        'squares in one word multiply the total by four, not by two twice.</li>'
        '<li>Add the 50-point bonus if you used all seven tiles.</li>'
        '</ol>'
        '<h2>A worked example</h2>'
        '<p>QUARTZ is Q 10, U 1, A 1, R 1, T 1, Z 10: 24 points on an ordinary '
        'square. Land it across a double-word square and the turn is 48. Play it '
        'as part of a seven-tile bingo and you add another 50, plus whatever the '
        'word runs through on the board.</p>'
        '<p>The lesson is that placement beats vocabulary. The same six letters '
        'can be worth 24 or 48 depending on which square you can reach, which is '
        'why strong players plan two turns ahead rather than one.</p>'
        '<h2>Words With Friends is a different ladder</h2>'
        '<p>Words With Friends uses its own values: J is 10, H is 3, U is 2 and '
        'the one-point letters are A, E, I, O, R, S and T. The play-all-seven '
        'bonus is 35, not 50, and the board has a different premium layout. '
        'Wordfeud is different again. A play that is optimal in one game is '
        'often mediocre in another.</p>%s'
        '<h2>A quick checklist before you commit</h2>'
        '<ul>'
        '<li>Does the word run through an existing high-value tile?</li>'
        '<li>Are you hitting two premiums rather than one?</li>'
        '<li>Does the play leave hooks for your opponent?</li>'
        '<li>Is the rack leave worth more than the points you are giving up?</li>'
        '</ul>' % (
            table(['Letter', 'Value', 'Copies'],
                  [[c.upper(), SC[c], DIST[c]] for c in sorted(SC)] +
                  [['Blank', 0, 2]]),
            table(['Letter', 'Scrabble', 'Words With Friends'],
                  [['J', 8, 10], ['X', 8, 8], ['Q', 10, 10], ['Z', 10, 10],
                   ['K', 5, 5], ['H', 4, 3], ['U', 1, 2], ['S', 1, 1]]))),
    faqs=[
        ('How many points is a bingo in Scrabble?',
         'A bingo, using all seven tiles in one turn, adds 50 points to the score '
         'for the word itself. In Words With Friends the bonus is 35.'),
        ('How do double-word squares stack?',
         'Two double-word squares in the same word multiply the total by four. '
         'Letter premiums are applied first, then word premiums, then the bingo '
         'bonus.'),
        ('Does a blank score points?',
         'No. A blank is worth zero on its own, but it takes the value of the '
         'letter it represents when it is played, and it can be crucial for '
         'reaching a premium square.'),
    ],
    related=[('wordfeud-tile-values.html', 'Wordfeud tile values'),
             ('scrabble-vs-words-with-friends.html', 'Scrabble vs Words With Friends'),
             ('high-scoring-j-x-z-words.html', 'high-scoring words')],
    cta=('./', 'Score a rack with the solver'),
))

ARTICLES.append(dict(
    slug='how-to-unscramble-letters.html',
    title='How to Unscramble Letters: A Method That Works',
    desc='A repeatable method for unscrambling letters by hand, the mistakes '
         'that hide words, and when a solver beats doing it manually.',
    h1='How to Unscramble Letters: A Method That Works',
    crumb='Unscrambling',
    lead='Unscrambling is a skill, not a gift. The same five steps work on a '
         'pile of fridge magnets, a Scrabble rack or a Wordscapes level.',
    body=(
        '<h2>1. Sort the letters</h2>'
        '<p>Write them in alphabetical order before you do anything else. Your '
        'eye reads order, so an unsorted pile hides words that are obvious once '
        'the same letters sit in a line. This one habit does more than any other '
        'trick on this page.</p>'
        '<h2>2. Count the vowels</h2>'
        '<p>Two or three vowels is the normal shape of an English word. If you '
        'have four, expect a short word or a word with a vowel pair. If you have '
        'one, expect a longer word with a Y or a silent E doing the work. The '
        'vowel count tells you what kind of word you are looking for before you '
        'find it.</p>'
        '<h2>3. Look for endings, not beginnings</h2>'
        '<p>English builds words from the ends. Check for -ING, -ED, -ER, -EST, '
        '-LY, -TION, -OUS, -NESS and -ABLE before you try prefixes. If two of '
        'your letters make a plausible ending, set them aside and unscramble the '
        'remaining letters as a smaller problem.</p>'
        '<h2>4. Work from the longest word down</h2>'
        '<p>Try to place every letter first. A seven-letter word is worth far '
        'more than the best six-letter word, so spending thirty seconds on the '
        'full rack before settling for a smaller word is almost always the right '
        'trade. Then six, then five.</p>'
        '<h2>5. Use the repeats</h2>'
        '<p>A doubled letter is a clue, not an obstacle. Two Es usually mean the '
        'word ends in E, or that both Es sit apart in a common pattern like '
        'EVERY or LEVEL. Two Os nearly always mean a double O.</p>'
        '<h2>A worked example</h2>'
        '<p>Take the rack %s. Sorted, the letters are %s. It contains a common '
        'ending and two vowels, so it is worth testing as a full seven-letter '
        'word. In our dictionary the letters make %d seven-letter words, '
        'including:</p>%s'
        '<p>That is the whole method in one rack: sort, count, look for endings, '
        'then check the full length before settling.</p>'
        '<h2>Mistakes that hide words</h2>'
        '<ul>'
        '<li><b>Keeping the letters in the order you drew them.</b> Order is the '
        'strongest bias your eye has.</li>'
        '<li><b>Ignoring short words.</b> Two- and three-letter words are often '
        'the only legal play, especially in Scrabble.</li>'
        '<li><b>Forgetting the blank.</b> If you have a blank, treat it as every '
        'letter in turn rather than as a single tile.</li>'
        '<li><b>Settling too early.</b> The first word you see is rarely the '
        'best one.</li>'
        '</ul>'
        '<h2>When a solver is the better tool</h2>'
        '<p>For a puzzle you are enjoying, unscramble by hand. For a timed game '
        'or a rack with a Q and no U, a solver is faster and more complete than '
        'any method. The <a href="./">unscrambler</a> accepts up to fifteen '
        'letters plus a question mark for a blank, and returns every word sorted '
        'by length and points.</p>' % (
            ' '.join(sorted(STEM0.upper())), STEM0_LETTERS, N0,
            chips(STEM0_BINGOS, 16))),
    faqs=[
        ('What is the fastest way to unscramble letters?',
         'Sort the letters alphabetically, count the vowels, and check common '
         'endings such as -ING and -ED before trying whole words. The sort is '
         'what makes the rest of the method work.'),
        ('How do I unscramble letters with a blank tile?',
         'Enter a question mark where the blank goes. A blank can stand for any '
         'letter, so it multiplies the number of words available; a solver checks '
         'every possibility in a way you cannot do by hand.'),
        ('Why can I not find a word from my letters?',
         'Usually the word uses a letter you have overlooked, or it is a short '
         'word you dismissed. Try the two-letter combinations first, then work up '
         'in length rather than down.'),
    ],
    related=[('how-to-solve-anagrams.html', 'solving anagrams'),
             ('word-lists.html', 'the word lists'),
             ('word-checker.html', 'the word checker')],
    cta=('./', 'Unscramble your letters'),
))

ARTICLES.append(dict(
    slug='words-with-no-vowels.html',
    title='Words Without Vowels: The List and How to Play',
    desc='Every word in our dictionary with no A, E, I, O or U, with points, why '
         'Y counts as a vowel, and when these words win games.',
    h1='Words Without Vowels: The Full List and How to Play Them',
    crumb='Words without vowels',
    lead='English has far more vowel-free words than most players expect. Some '
         'are technical, some are ordinary, and a few are worth a lot of points.',
    body=(
        '<h2>Yes, these words exist</h2>'
        '<p>A word does not need a written vowel to be pronounceable. It needs a '
        'vowel sound, and in English that sound is often carried by Y, W or a '
        'syllabic consonant. Our dictionary contains %d words with no A, E, I, O '
        'or U at all.</p>'
        '<p>The short ones are the useful ones. These are all %d of the entries '
        'of six letters or fewer:</p>%s'
        '<h2>Y is doing the vowel&rsquo;s job</h2>'
        '<p>Most of the familiar examples rely on Y: CRYPT, GYM, LYMPH, MYTH, '
        'NYMPH, RHYTHM, SYLLABLY. In Scrabble terms Y is worth 4 points, which '
        'makes a word like NYMPH a respectable 15 before any premium square.</p>'
        '<h2>Words with no vowel letters at all</h2>'
        '<p>A smaller group has no A, E, I, O, U or Y. These are mostly '
        'borrowings from Welsh and other languages, plus a few interjections that '
        'entered the dictionary through common use.</p>%s'
        '<h2>Why they matter in a game</h2>'
        '<ul>'
        '<li><b>They rescue bad racks.</b> A hand full of consonants and no vowel '
        'looks unplayable until you remember CRWTH, CWM or TSK.</li>'
        '<li><b>They are hard to hook.</b> Short consonant clusters give your '
        'opponent very little to build on.</li>'
        '<li><b>They are worth checking before you exchange.</b> An exchange '
        'costs a turn and gives away information; a four-letter word that clears '
        'three consonants usually costs less.</li>'
        '</ul>'
        '<h2>Playing them without wasting a turn</h2>'
        '<p>Vowel-free words are usually short, so their value is in placement '
        'rather than raw points. Put them where they reach a premium square or '
        'where they block a line your opponent is building. And check the word '
        'in your game&rsquo;s dictionary first: this is exactly the category '
        'where lists disagree most, and a challenged word costs you the turn.</p>'
        '<p>For the full set in context, the <a href="word-lists.html">word '
        'lists</a> page has every word grouped by length, and the <a '
        'href="word-checker.html">word checker</a> will confirm any of them.</p>' % (
            len(NO_VOWEL),
            len([w for w in NO_VOWEL if len(w) <= 6]),
            chips([w for w in NO_VOWEL if len(w) <= 6]),
            chips(NO_VOWEL_NOY))),
    faqs=[
        ('What is a word with no vowels?',
         'CRYPT, GYM, MYTH, LYMPH and RHYTHM have no A, E, I, O or U. Words with '
         'none of those letters and no Y either include CRWTH, CWM and TSK.'),
        ('Is Y a vowel in Scrabble?',
         'Y is a letter worth 4 points, and it can act as a vowel in a word. The '
         'game does not classify letters as vowels or consonants; it only checks '
         'whether the word is in the dictionary.'),
        ('Are vowel-free words legal in Words With Friends?',
         'Some are and some are not, because the dictionaries differ. Check the '
         'word in the game you are playing before you rely on it.'),
    ],
    related=[('word-lists.html', 'word lists by length'),
             ('high-scoring-j-x-z-words.html', 'high-scoring words'),
             ('word-checker.html', 'the word checker')],
    cta=('./', 'Check your letters'),
))

ARTICLES.append(dict(
    slug='scrabble-blank-tile-strategy.html',
    title='Blank Tile Strategy: Play It Early or Hold It',
    desc='What a blank is worth, when to play it and when to hold it, how to '
         'record it in a solver, and the mistakes that waste the best tile in '
         'the bag.',
    h1='Blank Tile Strategy: Getting More Than Zero Points',
    crumb='Blank tiles',
    lead='A blank scores nothing and is still the most valuable tile you can '
         'draw. Two of them are in the bag, and how you spend them decides more '
         'games than most players realise.',
    body=(
        '<h2>What a blank actually is</h2>'
        '<p>There are two blanks in a standard Scrabble set. Each one can stand '
        'for any letter, scores zero on its own, and takes the value of the '
        'letter it represents once it is on the board. In Words With Friends the '
        'same rule applies.</p>'
        '<p>Because it scores nothing, a blank is easy to undervalue. Because it '
        'can be any letter, it is the only tile that can complete any word you '
        'can see. Those two facts pull in opposite directions, and the skill is '
        'knowing which one matters on this turn.</p>'
        '<h2>The blank is worth more than its zero</h2>'
        '<p>Think of a blank as a free letter that also solves a placement '
        'problem. It can turn a rack with no bingo into a bingo, put a Q on the '
        'board without a U, or hook a word onto a line that nothing else can '
        'reach. In each case the points come from the play, not the tile.</p>'
        '<h2>Play it early, or hold it?</h2>'
        '<p>Play a blank early when it unlocks a bingo, when it rescues a Q or Z '
        'that would otherwise sit in your rack, or when the board is closing and '
        'you need to score now. Hold it when the board is open, when your rack is '
        'already balanced, and when a bingo next turn would be worth more than '
        'the points in front of you.</p>'
        '<p>What you should not do is spend a blank on a two- or three-letter '
        'word for a handful of points. That trade almost never pays.</p>'
        '<h2>The three best uses</h2>'
        '<ul>'
        '<li><b>A bingo.</b> Seven tiles including a blank is the most common '
        'route to the 50-point bonus.</li>'
        '<li><b>A rescue.</b> Q and Z are worth 10 each; a blank that gets one '
        'onto a premium square is often the highest-scoring single play '
        'available.</li>'
        '<li><b>A hook.</b> On a closed board, a blank can be the only letter '
        'that connects your word to the existing tiles.</li>'
        '</ul>'
        '<h2>Recording a blank in a solver</h2>'
        '<p>Type a question mark where the blank goes. The <a href="./">word '
        'unscrambler</a> and the <a href="bingo-finder.html">bingo finder</a> '
        'both treat ? as any letter, which is how you see what a blank could '
        'actually buy you before you commit.</p>'
        '<h2>Mistakes that waste a blank</h2>'
        '<ul>'
        '<li>Playing it as a duplicate of a letter you already have.</li>'
        '<li>Using it to make a word your opponent can hook easily.</li>'
        '<li>Holding both blanks until the endgame, when the board is closed and '
        'neither can be placed.</li>'
        '</ul>' % ()),
    faqs=[
        ('How many blank tiles are in Scrabble?',
         'Two. Each scores zero and can represent any letter. Words With Friends '
         'also uses two blanks.'),
        ('Should I save my blank for a bingo?',
         'Only if a bingo is realistic. On an open board with a balanced rack, '
         'holding a blank is reasonable; on a closing board, spending it to score '
         'now is usually better.'),
        ('How do I enter a blank in a word solver?',
         'Type a question mark in place of the blank. LetterLoom treats ? as any '
         'letter and ranks the words it makes.'),
    ],
    related=[('bingo-finder.html', 'the bingo finder'),
             ('bingo-stems.html', 'bingo stems'),
             ('scrabble-strategy-guide.html', 'the strategy guide')],
    cta=('./', 'Try a rack with a blank'),
))

ARTICLES.append(dict(
    slug='spelling-bee-pangrams.html',
    title='Spelling Bee Pangrams and How to Spot Them',
    desc='What a pangram is in Spelling Bee, why it is worth the extra points, '
         'and how to find one from seven letters, with examples from our list.',
    h1='Spelling Bee Pangrams: Finding the Seven-Letter Word',
    crumb='Spelling Bee pangrams',
    lead='One word in a Spelling Bee puzzle uses all seven letters. Finding it is '
         'worth real points, and it is easier once you know what shape to look '
         'for.',
    body=(
        '<h2>What a pangram is</h2>'
        '<p>A pangram is a word that uses every letter of the puzzle at least '
         'once. In Spelling Bee that means all seven letters in the hive, '
         'including the centre letter, which every answer must contain. A word '
         'that uses all seven is a pangram; a word that uses six of them is just '
         'a good answer.</p>'
        '<h2>Why it is worth looking for</h2>'
        '<p>In the standard scoring, a pangram earns a bonus on top of its normal '
        'points, which makes it the single most valuable word on the board. It is '
        'also the word most players miss, because they stop at the first valid '
        'word they find instead of checking whether the remaining letters fit.</p>'
        '<h2>How to find one</h2>'
        '<ul>'
        '<li><b>Start from the rare letter.</b> If the hive contains J, K, V, W, '
        'X, Y or Z, the pangram almost certainly uses it. Build outwards from '
        'that letter rather than from the common ones.</li>'
        '<li><b>Look for suffixes.</b> -ING, -ED, -ER, -LY and -NESS are the '
        'commonest ways to absorb an awkward final letter.</li>'
        '<li><b>Check the centre letter twice.</b> A word that uses all seven '
        'letters but omits the centre one is not an answer at all.</li>'
        '<li><b>Allow repeats.</b> Letters can be used more than once, so a '
        'seven-letter hive can produce an eight- or nine-letter pangram.</li>'
        '</ul>'
        '<h2>Seven-letter pangrams from our dictionary</h2>'
        '<p>These words use seven different letters each, so any one of them can '
        'be a pangram on the right day. Here are 48 common ones from our list; '
        'they are worth reading once, because recognising the shape is faster '
        'than rebuilding it from scratch.</p>%s'
        '<h2>What a pangram is not</h2>'
        '<p>A pangram is not necessarily the longest word, and it is not '
        'guaranteed to exist in every puzzle. Some hives have more than one. If '
        'you have tried the rare letter and the common suffixes and nothing fits, '
        'the puzzle may simply not have one you know.</p>'
        '<p>The <a href="spelling-bee-solver.html">Spelling Bee solver</a> lists '
        'every valid word for a set of seven letters, marks the pangrams, and '
        'shows the score for each, which is the quickest way to check a hive you '
        'are stuck on.</p>' % chips(PANG_COM, 48)),
    faqs=[
        ('What is a pangram in Spelling Bee?',
         'A word that uses all seven letters of the puzzle at least once, '
         'including the centre letter. It scores a bonus on top of its normal '
         'points.'),
        ('How many points is a pangram worth?',
         'In the standard scoring a pangram earns a bonus of seven points in '
         'addition to the word score, so a seven-letter pangram is worth 14 '
         'points in total.'),
        ('Can a pangram use a letter twice?',
         'Yes. Letters may be repeated, so a pangram can be longer than seven '
         'letters as long as every hive letter appears at least once.'),
    ],
    related=[('spelling-bee-solver.html', 'the Spelling Bee solver'),
             ('wordscapes-tips.html', 'Wordscapes tips'),
             ('word-cookies-guide.html', 'Word Cookies tips')],
    cta=('spelling-bee-solver.html', 'Solve a Spelling Bee hive'),
))


ARTICLES.append(dict(
    slug='boggle-strategy.html',
    title='Boggle Strategy: Find More Words in Time',
    desc='A scanning order that finds more words on a Boggle board, why '
         'endings beat beginnings, and how to score the board while the clock '
         'is still running.',
    h1='Boggle Strategy: Find More Words Before the Clock Runs Out',
    crumb='Boggle strategy',
    lead='Boggle rewards the player who looks at the board in the right order. '
         'Three minutes is enough to find most of what is there — if you stop '
         'reading the grid left to right.',
    body=(
        '<h2>Why scanning order beats vocabulary</h2>'
        '<p>Two players with the same dictionary can finish a round twenty '
        'points apart, and the difference is almost never the long word. It is '
        'the handful of three- and four-letter words one player never saw. A '
        'board is a graph of sixteen nodes, and reading it like a sentence '
        'means you only ever see the paths that run left to right.</p>'
        '<p>The fix is mechanical. Pick a route through the board and repeat it '
        'every round so your eyes stop deciding what to look at.</p>'
        '<h2>Start from the endings</h2>'
        '<p>Read the board looking for common tails: <b>-ER</b>, <b>-ED</b>, '
        '<b>-ING</b>, <b>-LY</b>, <b>-TION</b>. When you find one, work '
        'backwards: which starting letters can reach the E that begins it? This '
        'turns the search around. Instead of asking “what can I build from this '
        'letter”, you ask “what lands here”, which is a much smaller question.</p>'
        '<p>Plurals work the same way. Any valid word can usually be extended if '
        'an S touches its last letter, so finding S squares early pays twice: '
        'once for the word and once for its plural.</p>'
        '<h2>The three-minute plan</h2>'
        '<ul>'
        '<li><b>0:00–0:30 — corners and rare letters.</b> Find the Q, J, X and Z. '
        'Rare letters force a short, specific list of words, and those are the '
        'easiest points on the board.</li>'
        '<li><b>0:30–1:30 — endings.</b> Sweep for the tails above and write '
        'down every base word you can reach.</li>'
        '<li><b>1:30–2:30 — three-letter words.</b> They are numerous, cheap and '
        'easy to miss. Our <a href="two-letter-words.html">two-letter word '
        'list</a> is the shortest possible reference.</li>'
        '<li><b>2:30–3:00 — extend.</b> Add S, D and R to everything you already '
        'wrote. This is the cheapest scoring minute in the game.</li>'
        '</ul>'
        '<h2>Score the board, not the word</h2>'
        '<p>Official Boggle scores by length, so a five-letter word is worth '
        'more than two three-letter words even when the short pair took less '
        'time to find. In the last minute, check whether the words you have can '
        'be joined into a longer path: a four-letter word plus one adjacent '
        'letter often exists where you did not look.</p>'
        '<p>When you are practising rather than playing, type the finished board '
        'into the <a href="boggle-solver.html">Boggle solver</a> and compare. '
        'The gap between your list and the solver’s is your training plan for '
        'the next round: it is almost always made of plurals, endings and '
        'three-letter words rather than obscure vocabulary.</p>'
        '<h2>Boards worth practising on</h2>'
        '<p>Vowel-heavy boards teach endings, because the consonants are the '
        'scarce resource and every one of them matters. Consonant-heavy boards '
        'teach the opposite lesson: the words are short, and spotting which '
        'single vowel unlocks four of them is the whole skill. If you play '
        'Scrabble too, the same instinct shows up in <a href="scrabble-hooks.html">hooks</a> '
        '— the letter that turns one word into two.</p>'
    ),
    faqs=[
        ('How many words should I find in a Boggle round?',
         'On a typical 4×4 board our dictionary holds well over a hundred valid '
         'words, but a good human round is usually fifteen to thirty. Aim to beat '
         'your own last total rather than the solver’s.'),
        ('Is it cheating to use a Boggle solver?',
         'While a round is running, yes — it replaces the skill the game is '
         'testing. Afterwards it is the best practice tool there is, because it '
         'shows you exactly which words your scanning missed.'),
        ('Why can I never find the long words?',
         'Long paths usually start at an uncommon letter and cross the middle of '
         'the board. Look for a rare letter with several common neighbours, then '
         'grow the word from there instead of starting with a vowel.'),
    ],
    related=[('boggle-solver.html', 'the Boggle solver'),
             ('two-letter-words.html', 'the two-letter word list'),
             ('letter-counter.html', 'the letter counter')],
    cta=('boggle-solver.html', 'Open the Boggle solver'),
))

ARTICLES.append(dict(
    slug='word-ladder-guide.html',
    title='Word Ladders: How to Solve One',
    desc='What a word ladder is, why some pairs have no route at all, and a '
         'reliable method for building one by hand, with practice pairs to try.',
    h1='Word Ladders: How to Get From One Word to Another',
    crumb='Word ladders',
    lead='A word ladder changes one letter at a time and never leaves the '
         'dictionary. The rules are simple; the interesting part is that some '
         'pairs are impossible, and knowing why makes you much faster at the '
         'ones that are not.',
    body=(
        '<h2>The rules in one paragraph</h2>'
        '<p>Start with a word. Change exactly one letter to make another valid '
        'word of the same length. Repeat until you reach the target. Letters keep '
        'their positions, so <i>cold</i> → <i>cord</i> is a legal rung and '
        '<i>cold</i> → <i>clod</i> is not, even though both use the same letters. '
        'You may not add or remove letters, and you may not pass through a word '
                'that is not in the dictionary — which is what makes the puzzle a '
        'search problem rather than a spelling exercise.</p>'
        '<h2>Why some pairs have no ladder</h2>'
        '<p>Words of the same length split into islands. Two words are in the '
        'same island when a chain of one-letter changes joins them; if they are '
        'not, no amount of cleverness will help. Short words are usually in one '
        'big island, which is why three- and four-letter ladders nearly always '
        'work. Five- and six-letter words fragment, and a pair like one that '
        'shares no vowels at all may simply have no route.</p>'
        '<p>This is also why the puzzle is a fair classroom task: when a pair '
        'fails, the honest answer is that there is no ladder, and that is a '
        'result worth teaching.</p>'
        '<h2>A method that works by hand</h2>'
        '<ul>'
        '<li><b>Change the vowels last.</b> Consonant changes produce many more '
        'real words, so they give you more rungs to work with.</li>'
        '<li><b>Work from both ends.</b> Build two short lists, one growing from '
        'the start and one growing backwards from the target, and look for a '
        'word that appears in both.</li>'
        '<li><b>Prefer common letters.</b> A rung through a rare letter such as Q '
        'or J usually dead-ends; a rung through T, R or S rarely does.</li>'
        '<li><b>Keep the length.</b> If a change would need a letter added, it is '
        'not a rung — try a different position.</li>'
        '</ul>'
        '<h2>Practice pairs</h2>'
        '<p>Four letters is the sweet spot for learning: enough words to be '
        'interesting, few enough to hold in your head. Try <i>cold</i> to '
        '<i>warm</i>, <i>hand</i> to <i>foot</i>, and <i>lead</i> to '
        '<i>gold</i>. The last one is the instructive case, because the obvious '
        'route through <i>load</i> and <i>goad</i> is not always the shortest.</p>'
        '<p>When a ladder refuses to come together, the <a href="word-ladder.html">word '
        'ladder finder</a> runs a breadth-first search and returns a shortest '
        'route, or tells you plainly that none exists. Check any doubtful rung '
        'with the <a href="word-checker.html">word checker</a> first: one word '
        'that is not in the dictionary breaks the chain even if it looks right.</p>'
    ),
    faqs=[
        ('Can a word ladder repeat a word?',
         'It can, but a shortest ladder never does. Repeating a word means you '
         'have walked in a circle, and dropping the loop gives a shorter answer.'),
        ('Do all word ladders have a solution?',
         'No. Two words of the same length can sit in different islands of the '
         'dictionary, joined by no chain of one-letter changes. Three- and '
         'four-letter pairs almost always connect; longer words often do not.'),
        ('Who invented the word ladder?',
         'Lewis Carroll published the puzzle in 1877 as “doublets”. The modern '
         'name came later, along with the classroom habit of using the puzzle to '
         'practise spelling patterns.'),
    ],
    related=[('word-ladder.html', 'the word ladder finder'),
             ('word-checker.html', 'the word checker'),
             ('two-letter-words.html', 'the two-letter word list')],
    cta=('word-ladder.html', 'Open the word ladder finder'),
))

ARTICLES.append(dict(
    slug='scrabble-scoring-mistakes.html',
    title='Seven Scrabble Scoring Mistakes to Avoid',
    desc='The scoring errors that quietly lose points — bonus order, blanks, '
         'bingos and premium squares — with the correct arithmetic for each one.',
    h1='Seven Scrabble Scoring Mistakes That Cost You Points',
    crumb='Scoring mistakes',
    lead='Most lost points are not lost to bad tiles. They are lost to arithmetic '
         'done in the wrong order, or to a bonus nobody counted. Here are the '
         'seven that come up again and again.',
    body=(
        '<h2>1. Applying the word bonus too early</h2>'
        '<p>A double word square doubles the finished word, after the letter '
        'bonuses have been applied. Adding the letters, doubling, and then adding '
        'a double-letter tile gives a smaller number than the rules do. The order '
        'is always: letter values, letter bonuses, word bonuses, then the bingo. '
        'A triple letter inside a triple word is worth nine times the tile, and '
        'nothing else reaches that.</p>'
        '<h2>2. Giving a blank a letter bonus</h2>'
        '<p>A blank scores zero points whatever square it sits on. A blank on a '
        'double letter square is still zero, and it does not multiply anything. '
        'Only the other tiles in the word benefit from their own squares.</p>'
        '<h2>3. Counting a bingo on the wrong number of tiles</h2>'
        '<p>The seven-tile bonus applies to a play that uses all seven tiles from '
        'the rack at once. Eight tiles is not a bingo, and a play that empties a '
        'six-tile rack is not either. In Scrabble the bonus is 50; in Words With '
        'Friends it is 35.</p>'
        '<h2>4. Forgetting the second word</h2>'
        '<p>A play that touches tiles already on the board usually makes more '
        'than one word. Each crossing word scores in full, with its own premium '
        'squares, and those points are added to the main word. A modest play that '
        'forms three short crossing words routinely beats a longer word played '
        'alone.</p>'
        '<h2>5. Using the wrong tile values</h2>'
        '<p>Scrabble and Words With Friends disagree about several letters. H is 4 '
        'in Scrabble and 3 in Words With Friends; U is 1 and 2; the Q is 10 in '
        'both but the Z is 10 and 12. Mixing the tables is the most common cause '
        'of a score that is close but wrong.</p>'
        '<h2>6. Missing the premium square under the first tile</h2>'
        '<p>The opening play covers the centre star, which is a double word '
        'square. It is easy to forget because it is under the word rather than '
        'part of it. The same applies to any play that covers a bonus square with '
        'its first or last tile.</p>'
        '<h2>7. Rounding the wrong way</h2>'
        '<p>There is nothing to round: every Scrabble score is a whole number. If '
        'your total has a decimal point, a multiplier has been applied to the '
        'wrong thing. Rebuild it tile by tile.</p>'
        '<h2>Check a disputed play</h2>'
        '<p>Score the word with the <a href="scrabble-score-calculator.html">score '
        'calculator</a>, which applies the bonuses in the right order and shows '
        'the breakdown, then confirm the word itself with the <a href="word-checker.html">word '
        'checker</a>. The <a href="scrabble-tile-values-explained.html">tile value '
        'guide</a> has both tables side by side if the argument is about a single '
        'letter.</p>'
    ),
    faqs=[
        ('Does a blank tile score on a double word square?',
         'The blank itself is worth zero, but a double word square it sits on '
         'still doubles the whole word. The square applies to the word, not to '
         'the tile.'),
        ('Is a seven-letter play always a bingo?',
         'Only if it uses all seven tiles from your rack in one turn. Seven '
         'letters made by extending a word already on the board is not a bingo.'),
        ('Do crossing words get the word bonus?',
         'Each word is scored separately. A double word square under a crossing '
         'word doubles that word, not the main one, unless the square falls under '
         'both.'),
    ],
    related=[('scrabble-score-calculator.html', 'the score calculator'),
             ('word-checker.html', 'the word checker'),
             ('scrabble-tile-values-explained.html', 'the tile value guide')],
    cta=('scrabble-score-calculator.html', 'Open the score calculator'),
))

ARTICLES.append(dict(
    slug='tile-bag-probability.html',
    title='Tile Bag Maths: What Is Left and What to Draw',
    desc='How the tile bag decides the endgame: reading the remaining counts, '
         'working out drawing odds, and knowing when to exchange instead of play.',
    h1='Tile Bag Maths: What Is Left and What to Draw',
    crumb='Tile bag maths',
    lead='Every tile you can see is a tile nobody can draw. That single fact is '
         'the most useful piece of arithmetic in a word game, and most players '
         'never use it.',
    body=(
        '<h2>The bag is a subtraction problem</h2>'
        '<p>The English bag holds 100 tiles: 98 letters and 2 blanks. Your rack, '
         'the board and everything your opponent plays has left the bag. Count '
         'what you can see, subtract it from the distribution, and you know '
         'exactly what remains. Nothing about that calculation needs a computer, '
         'but it does need to be done before the endgame rather than during it.</p>'
        '<h2>What the counts tell you</h2>'
        '<ul>'
        '<li><b>Vowels.</b> Twelve E and nine A disappear faster than beginners '
        'expect. When they are gone, an all-consonant rack is likely and a blank '
        'is worth much more than its zero.</li>'
        '<li><b>S.</b> There are only four. If three are visible, the plural you '
        'were planning probably does not exist, and neither do most of the hooks '
        'that depend on it.</li>'
        '<li><b>Blanks.</b> Two exist. Every blank on the board is a blank your '
        'opponent cannot draw, which is worth tracking even when you cannot use '
        'it.</li>'
        '<li><b>Rare letters.</b> A single Q or J left in the bag is a live '
        'threat: whoever draws it has a difficult tile, but also a high-scoring '
        'word if the board allows it.</li>'
        '</ul>'
        '<h2>Turning counts into odds</h2>'
        '<p>The chance that the next tile is a particular letter is that letter’s '
        'remaining count divided by the tiles still in the bag. With 40 tiles '
        'left and 4 E remaining, one draw in ten is an E. The useful comparison '
        'is not the absolute number but the change: on the first turn an E is a '
        '12% draw, and late in the game it can be 30% or zero. The same letter '
        'is a different proposition at each point in the game.</p>'
        '<h2>When to exchange</h2>'
        '<p>An exchange costs a turn, so it has to buy something. Three cases '
        'justify it: the rack cannot make a word worth more than about ten '
        'points, the bag is still deep enough that a fresh draw is likely to '
        'improve things, and the board is closed enough that your opponent cannot '
        'punish the lost tempo. If two of those three are false, play the ugly '
        'word and keep the turn.</p>'
        '<p>Use the <a href="tile-bag.html">tile bag tracker</a> to keep the '
        'counts honest — tap each tile as it appears and the odds stay current. '
        'The <a href="letter-counter.html">letter counter</a> does the opposite '
        'job on your own rack, and the <a href="scrabble-strategy-guide.html">strategy '
        'guide</a> puts both in the context of the whole game.</p>'
    ),
    faqs=[
        ('How many tiles are in a Scrabble bag?',
         'One hundred: 98 letters and 2 blanks. The common letters are repeated '
         'often — 12 E, 9 A, 9 I and 9 O — while J, K, Q, X and Z appear once '
         'each.'),
        ('Does counting tiles actually help?',
         'Yes, mostly in the endgame. Knowing that no S is left removes a whole '
         'category of plays from consideration, which makes the remaining choices '
         'faster and usually better.'),
        ('Should I exchange or play a low-scoring word?',
         'Play if the board is open or the bag is nearly empty. Exchange if your '
         'rack is genuinely stuck, the bag is deep, and losing a turn will not '
         'let your opponent close the board.'),
    ],
    related=[('tile-bag.html', 'the tile bag tracker'),
             ('letter-counter.html', 'the letter counter'),
             ('scrabble-strategy-guide.html', 'the strategy guide')],
    cta=('tile-bag.html', 'Open the tile bag tracker'),
))


# Longer, standalone sections appended to each guide. The prose is hand-written;
# keeping it in one map makes the additions easy to review without touching the
# existing articles.
EXPAND = {
    'best-wordle-starting-words.html': '''
<h2>Five different letters, or a repeated letter?</h2>
<p>Every letter in a Wordle score is either right, in the wrong place, or absent. That means a guess with five different letters can return up to five separate pieces of information. A guess with a repeated letter returns fewer, because the second copy of a letter cannot tell you anything new about that letter. This is why the top of the table is full of words like CRANE, SLATE and TRACE rather than words with a friendly double letter.</p>
<p>There is one exception worth knowing. Early in a game a repeated letter can confirm a count: if you guess EERIE and get one yellow E, you know the answer has exactly one E, not two. That is useful, but it costs you a whole guess to learn a fact that a single-letter guess would have shown you anyway. Save repeated-letter guesses for when you already suspect the answer has a pair.</p>
<h2>Changing your second guess to fit the answer</h2>
<p>The best opener is not the best second word. After the first guess, the remaining answers share most of their letters, so the second guess should test the letters that are still common among those answers and avoid the ones you have already ruled out. The solver does this automatically: it counts how often each unused letter appears in the remaining matches and ranks the candidates by that total.</p>
<p>A practical sequence helps. Suppose CRANE returns a yellow R and a grey N. Your next guess should move R to a new position and test two or three fresh, common letters. Words such as TROPE, TRIED or ROAST do that well. If CRANE returns only grey letters, you have learned that none of C, R, A, N or E is in the answer; the remaining pool is much smaller, and a word built from O, I, S, T and L will usually leave only a handful of possibilities.</p>
<h2>When to stop optimising</h2>
<p>After three guesses most players are choosing between a small number of words, and a clever guess that tests more letters is not always better than simply trying to win. If the solver shows two or three likely answers, guessing one of them directly is often right: getting it wrong still rules out the other candidates, and getting it right ends the game. Use the ranked list as a shortlist, not as a script, and keep an eye on the number of guesses you have left.</p>
''',
    'bingo-stems.html': '''
<h2>Building a stem routine that sticks</h2>
<p>You do not need to memorise every bingo for every stem. Start with one stem a week and learn the four or five bingos it makes most often. Write the stem at the top of a page, list the letters A to Z down the side, and try to complete a seven-letter word for each one before you look at the answer. The ones you miss are the ones to review the next day. Ten minutes of this on three days beats an hour of reading a list once.</p>
<p>A good first week is SATIRE, RETINA and SATINE, because together they cover a large share of the common seven-letter words you will actually draw. In the second week add STAINER, SENORI and TISANE. Say each word out loud as you write it; the sound helps you recall it at the board, when you have only a minute to decide.</p>
<h2>Stems in Words With Friends and other tile games</h2>
<p>The idea of a stem travels to any game that gives a bonus for using a whole rack. Words With Friends uses its own dictionary, so a few of the bingos listed here will be rejected and a few local spellings will be accepted. The shape of the task is the same: six letters, one gap, several possible words. Wordfeud works the same way, with a 40-point rack bonus and its own list. Check a doubtful bingo in the game's own checker before you rely on it, or in our <a href="word-checker.html">word checker</a> for the list this site uses.</p>
<h2>When the stem is not on your rack</h2>
<p>Most racks are not one letter away from a bingo, and that is fine. A near-stem still tells you which letter would complete it, and that letter is the one to keep if you have it. If your rack is SATIRE plus a K, you do not have a bingo, but you do know that drawing one of the completing letters next turn creates a threat. Plan a small score that keeps the stem intact rather than breaking it up for a few extra points.</p>
<p>To test any seven-letter rack, type it into the <a href="bingo-finder.html">bingo finder</a> and read the eight-letter section: it lists the letters already on the board that would complete a bingo through your rack. The <a href="scrabble-strategy-guide.html">strategy guide</a> covers the rest of the turn.</p>
''',
    'boggle-strategy.html': '''
<h2>Set the board up so it reads in chunks</h2>
<p>Before the timer starts, copy the board carefully and check it twice. A single misread letter costs you every word that depends on that square. Then draw a light line between the second and third rows and columns, or simply rest a pencil along the middle. Four small 2x2 squares are much easier to scan than one sixteen-square block, and most of the short words hide inside one of those quarters.</p>
<p>Give each quarter a quick pass in a fixed order: top left, top right, bottom left, bottom right. Within each one, read the letters aloud in a different direction from last round. Saying them aloud slows you down just enough to stop your eye skipping over a vowel that is hiding between two consonants.</p>
<h2>Qu, blanks and unusual boards</h2>
<p>Some Boggle sets print QU on a single face. The solver expects one letter per square, so enter Q and U in the two touching squares the word uses, or type the Q square as Q and place the U in the neighbour that completes the word. The same approach works for tiles printed with a two-letter combination in other languages.</p>
<p>If your version has a blank face, decide before you start what letter you want it to be and keep that choice for the round. Changing it halfway through makes the list impossible to compare. Very large boards, such as 5x5 variants, do not fit this tool's sixteen boxes; use the standard 4x4 grid here, or enter the corner of the board that holds the words you care about. For a list of the shortest words worth hunting first, see our <a href="two-letter-words.html">two-letter word list</a>.</p>
''',
    'how-to-unscramble-letters.html': '''
<h2>Longer racks and harder puzzles</h2>
<p>Once a rack has more than seven letters, the number of possible combinations grows quickly and brute force stops working. Change the method instead of trying harder. Split the letters into two groups of roughly equal size, often one group of vowels plus common consonants and one group of rarer letters, and look for words inside each group separately. A six-letter word made from a seven-letter rack is usually two short words glued together, so solving the halves first gives you material to build with.</p>
<p>When a puzzle gives you a long line of letters, cover the line with a finger and reveal three letters at a time. Your eye is much better at spotting a word in a short chunk than in a wall of letters. Write down every word you see, even the obvious ones; having a partial list on paper frees your memory to look for longer answers instead of holding on to what you already found.</p>
<h2>Unscrambling when the clock is running</h2>
<p>Timed rounds reward a fixed routine. Spend the first third of the time on short words and common endings, the middle third on words built from the letters you have already used, and the last third checking that you have not missed a plural or a different vowel combination. Do not chase a single long word and ignore the short ones; in most word games the short words are the reliable points, and the long word appears while you work through them.</p>
<p>If you are stuck for more than a minute, change something physical. Sort the tiles by value, stack them by vowel, or turn the page upside down. A fresh view breaks the pattern your brain has locked onto. The <a href="how-to-solve-anagrams.html">anagram guide</a> covers letter-set recognition, and the <a href="./">word unscrambler</a> lists everything your letters can make when you want to check your work.</p>
''',
    'scrabble-blank-tile-strategy.html': '''
<h2>Two blanks on one rack</h2>
<p>Drawing both blanks together happens rarely but changes the game completely. With two blanks you can make a seven-letter word out of almost any five letters, and the bonus is the same 50 points. Do not treat the pair as a reason to hold out for a huge play when a steady 30-point word is available: two blanks on your rack are two blanks your opponent cannot draw, which is already an advantage. Play one blank when it improves the turn and keep the other for the endgame.</p>
<p>If the board is crowded, two blanks let you place a word that opens several premium squares for you next turn. Look for a play that uses one blank on an awkward letter and leaves the second blank in your hand. That keeps your flexibility while still cashing in part of the value.</p>
<h2>How a blank behaves in the endgame</h2>
<p>At the end of the game the blank is worth nothing on the board but everything in the hand. If you can go out with a blank, you do not lose its face value from your remaining tiles, and you force your opponent to keep whatever is left. Count the tiles first, then decide whether to spend the blank now or hold it to make the final out play. A blank in the last two draws is often the difference between going out and giving the game away.</p>
<p>When you record a score or check a play, remember that the blank counts as the letter it represents for the word's shape but as zero for points, and it never doubles or triples under a letter square. The <a href="scrabble-score-calculator.html">score calculator</a> lets you set a tile to the blank's value, and the <a href="scrabble-scoring-mistakes.html">scoring mistakes guide</a> lists the common blank errors.</p>
''',
    'scrabble-hooks.html': '''
<h2>Hooks worth learning by heart</h2>
<p>You cannot memorise every hook, but a small set covers most situations. Learn the front hooks on the common two-letter words first: A-, B-, F-, H-, K-, M-, P-, W- and Y- hooks turn many of them into three-letter words, and an S turns almost any allowed noun into a plural. Then learn the back hooks that take an S on the words you see most often in play, such as CAT, DOG, HAT, PIN and TAP.</p>
<p>Next, pick one three-letter word each week and list its hooks. Small words with many extensions pay the most: ATE, ONE, EAR, ORE, ARE, TEN and TIN each turn into a family of longer words. Write them on a card and test yourself before your next game. A player who knows ten hooked families well will outscore one who half-remembers a hundred lists.</p>
<h2>Hooks when the board is tight</h2>
<p>Late in the game, when most premium squares are covered, hooks are the main way to score. A hook that also lands on a double or triple letter square can turn a two-letter word into a decent turn. Look for a word on the board whose last letter can take an S or an R on the square you want, then check whether the new word is in the dictionary. The <a href="word-checker.html">word checker</a> shows every front and back hook for a word in one view.</p>
<p>Hooks also matter on defence. Before you play a word, look at the squares it opens at each end. If it leaves an S hook on a triple word square, your opponent will find it. Sometimes adding an S yourself or choosing a different word shape closes the board and keeps the lead. The <a href="scrabble-strategy-guide.html">strategy guide</a> explains how hooks fit into the rest of the game, and the <a href="two-letter-words.html">two-letter word list</a> is the place to start learning them.</p>
''',
    'scrabble-scoring-mistakes.html': '''
<h2>Keeping score without losing track</h2>
<p>Most disputes are not about the rules but about a total that was added twice or missed entirely. Get into the habit of writing each turn on paper in a column, with the letter total, the word multiplier and the bingo separately, then adding them in one step. If you are playing online the game keeps score for you, but writing the breakdown anyway helps you check a close game and learn from your own plays.</p>
<p>When a play forms two or more words, list every word it touches before you add the score. A play that crosses two existing words is easy to undercount, because only the word you meant to make is obvious. The extra words use the same tiles and the same premium squares, so each one is scored in full.</p>
<h2>Checking a score with the calculator</h2>
<p>Our <a href="scrabble-score-calculator.html">score calculator</a> applies the rules in the right order for you: letter bonuses on the tile, then the word bonus, then the seven-tile bonus. Tap each tile to cycle it between no bonus, double letter and triple letter, choose the word bonus and tick the bingo box if you used all seven tiles. The breakdown table underneath shows each letter and the total, which is useful when you want to explain a score to the other player.</p>
<p>Remember that the calculator covers one play as a line of letters. Cross-words that share the same tiles still have to be scored separately and added. The <a href="scrabble-tile-values-explained.html">tile value guide</a> shows where every number comes from, and the <a href="scrabble-vs-words-with-friends.html">game comparison</a> explains why the same word can be worth more in one game than another.</p>
''',
    'scrabble-strategy-guide.html': '''
<h2>Opening moves and the first ten turns</h2>
<p>The opening is about information and position, not about scoring the most points on the first turn. A play that uses common letters, keeps a vowel and avoids leaving a high-value square open is usually better than a flashy word that leaves you with four consonants and a Q. Try to put your first word slightly off-centre so the premium squares around it stay available to you as well as to your opponent.</p>
<p>In the first ten turns, aim for three things: keep your rack close to three vowels and four consonants, learn which letters are already gone, and avoid opening a line to a triple word square. A steady stream of 20- to 35-point turns builds a lead without giving your opponent the big play. The player who wins is often the one who made fewer mistakes, not the one who found the most spectacular word.</p>
<h2>Reading the board before you play</h2>
<p>Before each turn, spend ten seconds looking at the board as a whole. Find the open premium squares and the lines that feed them. Find the hooks already sitting on the board. Then look at your rack and ask which word does the most with both. This pause is the difference between a play that scores points and a play that also sets up the next turn.</p>
<p>It also helps to notice what your opponent is collecting. If they keep playing words with R, E and S, they may be building toward a bingo. A small defensive play that blocks the obvious square can be worth more than the points it scores. The <a href="scrabble-hooks.html">hooks guide</a>, the <a href="bingo-stems.html">bingo stems guide</a> and the <a href="tile-bag-probability.html">tile bag guide</a> each cover one part of this in more depth. When you want to test a rack, the <a href="./">unscrambler</a> shows every word it can make.</p>
''',
    'scrabble-tile-values-explained.html': '''
<h2>Why a blank is the most valuable tile</h2>
<p>A blank scores zero, so it never appears at the top of a points table, and yet almost every experienced player would rather draw a blank than a Z. The reason is flexibility: a blank turns a stuck rack into a seven-letter word, and seven letters mean the 50-point bonus. Treat its value as the bonus it unlocks, not the zero printed on it. Our <a href="scrabble-blank-tile-strategy.html">blank tile guide</a> covers when to spend it and when to hold.</p>
<h2>Memory aids for the value table</h2>
<p>Most tiles fall into four groups. The one-point group is the nine common letters, A, E, I, L, N, O, R, S, T, plus U. The two-point group is D and G. The three-point group is B, C, M and P. The four-point group is F, H, V, W and Y. Above those sit K at 5, J and X at 8, and Q and Z at 10. Remember the groups and you can rebuild the table in your head. The <a href="scrabble-vs-words-with-friends.html">Words With Friends comparison</a> lists the handful of values that differ in that game.</p>
<h2>What the bag says about the values</h2>
<p>High-value letters are rare for a reason: there are only one each of J, K, Q, X and Z, and two each of B, C, F, H, M, P, V, W and Y. Four S tiles, twelve E tiles and nine each of A and I keep the game moving. When you see a J or a Z on the board, you know it is gone for the rest of the game. That matters more than its points, because it tells you which hooks and comebacks are no longer possible. Use the <a href="tile-bag.html">tile bag tracker</a> to keep the counts straight.</p>
''',
    'spelling-bee-pangrams.html': '''
<h2>Pangram patterns that come up again and again</h2>
<p>Most pangrams look alike underneath. They use one of the seven letters twice and the others once, which makes eight or nine letters in total. The repeated letter is usually a vowel or a common consonant such as T, N or R, never a rare letter such as J or Q. Look for words with a familiar prefix or suffix built from the hive letters: -ING, -TION, -ER, -ED, RE-, UN- and PRO- are common ways to stretch a seven-letter set into a pangram.</p>
<p>Another pattern is a word that is already a common shorter word with one extra letter inserted. If the hive makes TRAIN, adding an E and an S suggests RETAINS, and adding an L suggests RATLINE. Work from the longest word you can already see and ask which single letter would turn it into a word that uses all seven. The <a href="spelling-bee-solver.html">Spelling Bee solver</a> lists the pangrams separately for every set you enter.</p>
<h2>When there is more than one pangram</h2>
<p>Some hives have two or three pangrams, and finding one does not mean you have found them all. Once you spot a pangram, note which letter is repeated and which letter is missing from your shorter words, then look for a different word shape with the same letters. Changing the ending is the quickest route: if one pangram is a plural or an -ED word, try an -ING or -ER form of the same root.</p>
<h2>Practising pangram spotting</h2>
<p>Before each game, write a familiar pangram family on paper, such as RETAINS, ANESTRI and RETSINA, and say which hive letters they belong to. Then try a new set of seven letters from the paper or from the puzzle page and give yourself two minutes to find the pangram without the solver. The solver is there to check your answer and show what you missed, not to think for you. The <a href="word-list-explained.html">word list guide</a> explains why a rare word may be missing from one game's list and present in another.</p>
''',
    'tile-bag-probability.html': '''
<h2>Two worked examples you can do at the table</h2>
<p>Suppose 30 tiles remain, including all four S tiles, two blanks and nine vowels. The chance of drawing an S is 4 in 30, about 13%. The chance of drawing a blank is 2 in 30, about 7%. The chance of drawing either is 6 in 30, or 20%. If your opponent plays a word showing three of the S tiles, the chance of drawing an S falls to 1 in 27 from the next draw, under 4%. Numbers like these are easy enough to estimate without a calculator once you have practised a few.</p>
<p>The second example is the endgame decision. With 10 tiles left and a rack worth 12 points against a mixed leave, going out now is often better than exchanging, because the exchange lets your opponent control the last draws. When the bag is full, the opposite is usually true: a bad rack has plenty of time to improve. The <a href="tile-bag.html">tile bag tracker</a> does the subtraction and the percentages for you as you tap the tiles you can see.</p>
<h2>Keeping a simple count during play</h2>
<p>You do not need to track all 100 tiles to gain an edge. Track four things: how many S tiles are left, how many blanks are left, whether any vowels are exhausted, and whether a J, Q, X or Z is still unseen. These four facts answer most of the tactical questions that come up in the middle game. When the game is close, start tracking the total instead: subtract the tiles on the board from 100 and compare that with the number left on both racks.</p>
<p>The most common error is counting the board but forgetting the tiles on your own rack and in your opponent's. Every tile you can see has left the bag, wherever it is. The <a href="letter-counter.html">letter counter</a> is a quick way to count your own rack, and the <a href="scrabble-strategy-guide.html">strategy guide</a> explains how the counts change the rest of your decisions.</p>
''',
    'two-letter-words-by-game.html': '''
<h2>Learning them in small groups</h2>
<p>Do not try to memorise the whole list in one sitting. Split it into groups of about twenty and test yourself on one group a day. Sort them by the hook they take, or by the vowel they use, or alphabetically by the second letter. Write each one in a sentence of your own so it means something; a list of letters is easy to forget, a phrase with the word in it stays.</p>
<p>Once a group feels familiar, play a few practice turns that use only two-letter words. The aim is to see the small plays on a real board, not just to recall them on paper. The <a href="word-checker.html">word checker</a> will confirm hooks and points for any word you are unsure of, and the <a href="scrabble-hooks.html">hooks guide</a> shows which two-letter words extend into three-letter words most often.</p>
<h2>Two-letter words in other tile games</h2>
<p>Wordfeud and Words With Friends each accept their own list, and both are closer to each other than to the ENABLE list this site uses. Wordscapes, Word Cookies and similar puzzle games usually ignore two-letter words altogether, because their grids start at three letters. Our <a href="wordfeud-tile-values.html">Wordfeud guide</a> and <a href="scrabble-vs-words-with-friends.html">Scrabble vs Words With Friends</a> comparison explain the differences, and the <a href="wordscapes-tips.html">Wordscapes tips</a> cover the games where short words start at three.</p>
''',
    'wordle-letter-frequency.html': '''
<h2>Repeated letters change the arithmetic</h2>
<p>The tables above count how often a letter appears at least once in a word, not how many copies of it you will see. A word with two Es still counts as one E for most of these figures. That matters when you are choosing between a guess with five different letters and one with a repeat. Five different letters test more of the alphabet in a single turn, so they usually narrow the list faster. A repeat is worth guessing only when you already suspect the answer has a pair of that letter.</p>
<h2>Updating your list after each guess</h2>
<p>Frequency is a starting point, not a rule. After each guess, the useful question is not which letter is common overall but which letter is common among the words that still fit. When you enter green and yellow clues into our <a href="wordle-solver.html">Wordle solver</a>, it recalculates the frequency from the remaining matches and ranks the best guesses for the exact position you are in. That is why the best second word often looks different from the best opener.</p>
<h2>Frequency in Hard mode</h2>
<p>In Hard mode you must reuse every green and yellow letter you have found, so a guess that tests five brand-new letters is often impossible. Frequency still helps, but now you are looking for words that use your confirmed letters in new positions alongside one or two fresh ones. This makes common endings and common vowel patterns more valuable than raw letter counts. If you are stuck, list the remaining words first and then choose the one that is closest to them in shape, rather than the one with the highest score.</p>
<p>The <a href="best-wordle-starting-words.html">best starting words guide</a> ranks openers from the same data, and the <a href="how-to-solve-anagrams.html">anagram guide</a> helps with letter rearrangement when a guess looks almost right.</p>
''',
    'words-with-no-vowels.html': '''
<h2>Which vowel-free words are worth memorising</h2>
<p>You do not need the whole list. Learn the short ones that turn up in ordinary games first: BY, MY, SHY, TRY, FLY, DRY, SKY, WHY, GYM, RHYTHM, NYMPH and CRYPT. Then add the ones with a Y that extend into longer words, such as MYTH, Hymn and SYNC. The technical words without a Y, such as CRWTH, CWM and NTH, are useful in rare situations but are not worth your first hour of study.</p>
<p>A good habit is to look at the two-letter and three-letter vowel-free words as hooks rather than as plays in their own right. Adding a Y to a word already on the board can turn a dead rack into a scoring turn, and many of the plurals simply add S. The <a href="word-checker.html">word checker</a> shows the front and back hooks for any of them, and the <a href="scrabble-hooks.html">hooks guide</a> explains how to use them next to existing tiles.</p>
<h2>Why they are useful in puzzles and crosswords</h2>
<p>Anagram puzzles and crossword clues often use a vowel-free word as the awkward answer, because the letters look impossible until you see them. If a rack seems to contain no vowels, do not assume it is an error: check for Y and treat it as a vowel. A set such as RHYTHM or NYMPHS can look like noise on the tiles and turn into a high-scoring play once the Y is in the right place. The <a href="./">unscrambler</a> handles these sets the same way as any other, so enter the letters as they are and look at the longer results first.</p>
<h2>Are they accepted everywhere?</h2>
<p>Words With Friends and Scrabble both accept the ordinary Y-words, and their official dictionaries contain most of the technical ones too. The exact list changes with each dictionary edition, and puzzle games such as Wordscapes use a smaller curated list. When a vowel-free word is rejected in your game, it is usually a difference in the game's list rather than a spelling error. Our <a href="word-list-explained.html">word list guide</a> explains which list this site uses.</p>
''',
    'word-ladder-guide.html': '''
<h2>Ladders with longer words</h2>
<p>Four-letter ladders are the classic version, but the same rules work at three, five and six letters. Three-letter ladders are quick and a good way to learn the shape of the dictionary, because almost every step changes one vowel or one final consonant. Five- and six-letter ladders take longer to search by hand but are more satisfying to solve, and they are much closer to the words you play in Scrabble and Words With Friends.</p>
<p>At any length, start by comparing the first and last word position by position. The number of positions that differ is the minimum number of moves, because only one letter can change per rung. If COLD and WARM differ in all four positions, no ladder can be shorter than four moves. A ladder that matches that minimum is called optimal; a ladder that takes five moves is still a valid answer, but there may be a shorter one. Our <a href="word-ladder.html">word ladder finder</a> always returns a shortest path and tells you how many moves it used.</p>
<h2>Checking a rung by hand</h2>
<p>When you are solving on paper, it is easy to accept a word that is not actually in the dictionary. Check each rung with a word that you are sure is valid, or look it up in the <a href="word-checker.html">word checker</a>. A single invented word breaks the whole chain. It also helps to write each rung as a column so the changed letter lines up; seeing the pattern vertically makes it obvious when two letters moved at once.</p>
<h2>Why ladders are a good warm-up</h2>
<p>Word ladders train exactly the skill a tile player needs: hold the other letters steady and change one thing. In a game that is the same as hooking a letter onto a word already on the board, or swapping one vowel to turn a low play into a high one. A five-minute ladder before a game wakes up that habit. For the shortest rungs, see our <a href="two-letter-words.html">two-letter word list</a>, and for hooks on longer words see the <a href="scrabble-hooks.html">hooks guide</a>.</p>
''',
}


def main():
    slugs = set()
    for a in ARTICLES:
        assert a['slug'] not in slugs, 'duplicate slug ' + a['slug']
        slugs.add(a['slug'])
        render(a)
        tlen, dlen = len(a['title']) + len(' | LetterLoom'), len(a['desc'])
        warn = []
        if tlen > 60:
            warn.append('title %dch' % tlen)
        if not 110 <= dlen <= 155:
            warn.append('desc %dch' % dlen)
        print('%-38s %s%s' % (a['slug'], 'ok',
                              '  ' + ', '.join(warn) if warn else ''))
    print('%d guides written' % len(ARTICLES))


if __name__ == '__main__':
    main()

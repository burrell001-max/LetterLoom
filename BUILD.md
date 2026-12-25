# Build order

The pages are generated, so the order below matters. Running the generators
alone must never leave pages without a head block, which is why
`build_pages.py` writes the head block itself and then runs the post-processor.

1. `python build_guides.py`

   Writes the ten editorial guides (see "Editorial guides" below). It runs
   first because `build_pages.py` writes `sitemap.xml` from the files on disk.

2. `python build_i18n_pages.py`

   Writes the localized copies of the informational pages (see "Localized
   pages" below) and the `i18n/localized.json` manifest that steps 3 and 4 read.

3. `python build_pages.py`

   Regenerates the letter-length, starting/ending-letter, unscramble and
   `word-lists.html` pages, plus `sitemap.xml` and `robots.txt`. Every page it
   writes already contains the head block (with the AdSense loader on indexable
   pages only), OG tags and `lang.js`, because the generator runs the same
   `seo_build.process()` that step 4 runs.

4. `python seo_build.py`

   Post-processes every `.html` file: Open Graph/Twitter tags, the footer nav,
   `lang.js`, and normalises the head block. It is idempotent — the block is
   wrapped in `<!-- ll:head:start -->` / `<!-- ll:head:end -->` markers and
   replaced on each run, so tags are never duplicated. Needed for the
   hand-written pages and for anything generated outside `build_pages.py`.

5. `python build_i18n.py`

   Writes the eleven localized home pages into `es/`, `fr/`, `de/`, `pt/`,
   `it/`, `nl/`, `zh/`, `ja/`, `ko/`, `hi/` and `ar/`. Copy, FAQ, cards and
   labels come from the same
   dictionaries `lang.js` uses (read through `i18n/extract.js`), so there is one
   source of truth. Each page gets its own `<title>`, description, OG/Twitter
   tags, JSON-LD, self-referencing canonical, hreflang for all twelve languages
   plus `x-default`, and a language dropdown of directory links. It runs last
   because it reads
   the already-normalised `index.html`, and it inserts `<base href="../">` so
   relative links and the solver's `fetch()` calls resolve against the site root.
   These pages keep `lang.js` for one job: rewriting their internal links to
   `?lang=xx` so the choice survives the next click.

6. `python seo_build.py --audit`

   Read-only check: AdSense meta and loader exactly once on every indexable
   page, no Google tag at all on a noindex page, both consent defaults,
   canonical, OG tags, one `<h1>`, title/description lengths, footer nav, and
   the GoatCounter script exactly once and before `</head>` on every page.
   It also fails any sentence that says nothing is sent, that the site does no
   tracking or that it has no analytics, unless the same sentence names
   GoatCounter. Sentences about cookies are left to the Cookie Policy.
   Expect `0 with issues`.

7. `python check_links.py`

   Internal links (including the localized subdirectories, resolving relative
   paths and honoring `<base>`), images and sitemap URLs.

Because `build_pages.py` imports `head_block()` and `process()` from
`seo_build.py`, "build then publish" is safe on its own: a rebuild cannot strip
the head block, and running step 3 straight after a build changes nothing.

`build_pages.py` copies the `<style>` blocks from `index.html`, so after
changing shared CSS run step 2 before step 1, or the list pages will keep the
old rules while the home page gets the new ones.

`seo_build.py` holds the publisher ID (`PUB`) and the EEA/UK/CH region list.
Change them there and in `ads.txt`, then re-run steps 2–5.

## Editorial guides

`build_guides.py` writes ten articles: the editorial layer that AdSense
reviewers look for around a tool site. The prose is written by hand; the tables
and counts are computed from `words.txt` and `popular.txt` at build time, so a
figure in the copy cannot drift from the list it describes.

- Each article is one entry in the `ARTICLES` list: slug, title, description,
  lead, body HTML, FAQs, related links and a call to action.
- `render()` supplies the shared shell: canonical, `index,follow`, the
  stylesheet copied from `guides.html`, the header and footer (the language
  dropdown, Open Graph and Twitter tags are added by `seo_build.py`), and
  `Article` + `BreadcrumbList` + `FAQPage` JSON-LD.
- Adding an article means adding an entry and a card in `guides.html`; the
  sitemap picks the new page up on the next `build_pages.py`.

## Localized pages

A translation is only offered where the page really exists in that language.
All eleven non-English languages (es, fr, de, pt, it, nl, zh, ja, ko, hi, ar)
cover `privacy`, `cookies`, `terms`, `about` and `contact`; every other page
still shows the translated chrome plus the short notice, and joins them in the
same way once its prose is in `i18n/content/<code>.json`.

- `i18n/content/<code>.json` holds the prose per page: `title`, `desc`, `h1`,
  `updated`, an optional `legal` note and a list of blocks (`h2`, `p`, `ul`).
  Links are written as `[label](/page.html)` and `[code]x[/code]`; the renderer
  rewrites each link to the translated page when it exists, otherwise to the
  English page with `?lang=<code>`, and adds `rel="noopener"` to external ones.
- `build_i18n_pages.py` renders `<code>/<slug>.html` with `lang` and `dir`,
  translated `<title>`, description, Open Graph/Twitter tags, a self-referencing
  canonical, the hreflang cluster (English, every translated language and
  `x-default`), JSON-LD in that language, the AdSense block, and a switcher that
  points at the same page in each language where it exists.
- A translated guide is a short summary of the English article. `render()` puts a box under the title, in the reader's language (`FULL_GUIDE` in `build_i18n_pages.py`), that names it as a summary and links to the full English guide.
- `i18n/localized.json` is the manifest `{slug: [codes]}`. `seo_build.py` reads
  it to redirect a visitor whose stored language has a translation to it before
  paint, to point the English language menu at the translation, and to publish
  the per-page hreflang cluster. `build_pages.py` reads it for the sitemap.
- On a localized page every internal link is already language-correct. `lang.js`
  only rewrites links that leave the `/xx/` directory, because stripping the
  prefix there would bounce the visitor back to English.
- `seo_build.py --audit` checks the localized pages as well as the root ones:
  each page must exist for every code in the manifest, carry the right `lang`
  and `dir` (including RTL), a self-canonical, the full hreflang cluster, one
  `<h1>`, valid JSON-LD with `inLanguage`, one ad loader, the footer and
  switcher, no English-only notice, no unrendered markup, a closed `<main>`, a
  body substantial enough for its language, body text that differs from the
  English page, and one GoatCounter script before `</head>`. A missing or
  half-translated page fails the build check. The tracking-claim rule applies
  to the translations as well, in each language.

## Languages

English is the source HTML. The twelve available languages live in the header
dropdown; their dictionaries are `T.*` in `lang.js` (Dutch, Spanish) and
`lang-home.js` (the other nine: French, German, Portuguese, Italian, Chinese,
Japanese, Korean, Hindi, Arabic). Editing a dictionary and re-running steps 1–3
updates both the root page's runtime translation and the static `/xx/` pages.

The switcher itself is a `<details>` disclosure of real `<a>` links, generated
by `seo_build.lang_html()` (English pages) and `build_i18n.lang_dd()` (localized
pages). It opens, closes and navigates with no JavaScript; `lang.js` only labels
it for the active language and marks the current choice. Keep the markup from
both functions in step or the dropdown will differ between page types.

The static `/xx/` home pages are generated by `build_i18n.py`. The 477
generated word-list pages are not duplicated per language: `build_pages.py`
writes the English page plus every language's version of its own headings,
intros and link text as `window.__llPT`, and `lang.js` swaps them in when a
language is active. The templates live in `i18n/pages.py` (one `EN` source and
one rendering per language); a new string is a new key in both maps.

The long-form editorial pages (about, contact, credits, legal, the guides and
the tool pages) are still English only: they keep the localized header, footer,
theme button and notice, are canonicalised to English, and set `lang="en"` on
the document so the language attribute stays honest. Translating them needs
human copy, not templates.

hreflang and the sitemap list language URLs for the home pages only, because the
inner pages are translated at runtime from the English URL.

## Language persistence

A visitor's language has to survive every click. Three things keep it:

1. The inline bootstrap in each page's `<head>` (written by
   `seo_build.head_block()`) resolves the language from `?lang=`, then
   `localStorage['ll-lang']`, then the browser, and sets `lang`, `dir` and
   `data-lang` before anything renders.
2. `lang.js` rewrites every internal link to carry `?lang=xx` (`localiseLink`),
   including links rendered after load, through a capture-phase click handler.
   Links written inside `/xx/` resolve to `/xx/page.html`, which does not exist,
   so they are pointed at the English page with the query string instead.
3. On a non-English page the bootstrap adds `ll-pending` to `<html>`, which
   hides the body until `lang.js` has translated it (with a 2.5 s safety
timeout), so there is no English flash.

`build_i18n.py` keeps `lang.js` on the static pages for the same link rewriting;
it only strips `lang-home.js`, whose dictionaries those pages do not need.

Word-list options (`Full list (ENABLE…)`, `Everyday words…`,
`UK spellings added…`) and the field labels around them are translated in each
dictionary's `ui` block; `build_i18n.py` writes them into the static pages and
`lang.js` translates them at runtime. Dictionary and game names (ENABLE, SCOWL,
Scrabble, Wordfeud, …) stay in English on purpose. Solver strings — the word
panel's definition label, `Looking up…` and the no-definition message — live in
`i18n/solver.json`, which `build_i18n.py` injects as `window.__llSolverT`. The
theme button and footer nav take their accessible names from the `themeLabel`
and `nav` fields of each `C` entry in `lang.js`.

## Definitions on demand

`defs.txt` (about 880 KB) holds the short definitions shown in the word panel.
It is not fetched on page load: the solver calls `loadDefs()` the first time a
visitor taps a word, parses the file once and keeps it in memory. Words that are
not in the file fall back to a single request to `api.dictionaryapi.dev`,
deduplicated per word and cached for the session, so tapping the same word twice
never re-fetches and typing letters never starts a definition request. Because
it loads lazily, `defs.txt` is also out of the service worker's install list
(`CORE` in `sw.js`) and is cached at runtime on first use instead. Bump `V` in
`sw.js` whenever the precached file set changes.

## Word data files

`words.txt`, `defs.txt`, `uk.txt` and `popular.txt` are stored with LF endings.
On Windows with `core.autocrlf=true` a fresh checkout can give Python CRLF,
which makes the solver match almost nothing. Normalise before building:

    sed -i 's/\r$//' words.txt defs.txt uk.txt popular.txt

This produces no diff: the repository stores LF.

## Not part of this build

`gen.py` is an older generator that writes a separate tree to `site/`. It is
not what the live site is built from and it does not touch the root `.html`
files.

## Search engines, AdSense and IndexNow

`seo_build.py` is the single place that shapes the head of every page, so the
crawl and policy signals cannot drift between hand-built and generated pages.
It adds, once per page and idempotently:

- a self-referencing `<link rel="canonical">` (English pages canonicalise to
  themselves; `/xx/` homes canonicalise to the translation, inner pages to
  English because their body copy is English);
- a complete Open Graph set plus a Twitter card, filling in only the tags a
  hand-built page is missing;
- JSON-LD: the guides keep their `Article` and `BreadcrumbList` graphs, the
  home page keeps `WebSite` + `WebApplication` + `FAQPage`, and every page
  without a graph of its own gets `WebPage` (or `CollectionPage` for the
  word-list hubs) with `isPartOf`, `inLanguage` and a publisher;
- the Consent Mode defaults (all denied in the EEA/UK/CH list, granted
  elsewhere) before any Google tag, then the AdSense loader exactly once; the
  entire Google block is omitted from a `noindex` page, so a reviewer never
  meets an ad on the weakest pages of the site;
- the footer trust nav: About, Contact, Privacy Policy, Cookie Policy,
  Terms of Use, Credits.

`robots.txt` allows every crawler, and names `Bingbot`, `msnbot`,
`AdsBot-Google` and `Mediapartners-Google` explicitly so search and ad review
are never blocked, then points at `sitemap.xml`. The sitemap lists every
indexable English page, the 11 translated home pages and the localized info and
guide pages, with `<lastmod>` and the full hreflang cluster for the homes.
`<lastmod>` is the date of the last commit that touched each page; a page that
is changed but not yet committed gets the build date. So a rebuild does not
claim that every URL changed, and an edited page still looks fresh to crawlers.
The per-page dates come from one `git log` pass in `build_pages.py`; without a
git history it falls back to the file time. The 472 per-letter and per-word
pages are `index, follow` and included in the sitemap.

### IndexNow (Bing, Yahoo, Yandex, Seznam, Naver)

Bing powers Yahoo, and IndexNow tells all participating engines about a change
in one request instead of waiting for a recrawl.

- The key file is `3d3373d76eb000c90de7efb08a4c5a2c.txt` in the site root and
  contains the key itself. Commit it: it has to be publicly readable.
- After a deploy, submit everything in the sitemap, or just the pages that
  changed:

      python indexnow.py
      python indexnow.py about.html word-lists.html

The custom domain `https://letterloom.work/` serves the site from the host root.
`indexnow.py` sends `keyLocation` at that root. If an engine rejects the
request, verify the host in Bing Webmaster Tools and use its URL submission API;
the sitemap reference in `robots.txt` still covers discovery.

### Manual steps outside the repo

- Google Search Console: the `googled…html` verification file is already in the
  root. Confirm the property, submit `sitemap.xml`, and check Pages indexing.
- Bing Webmaster Tools: add the site (import from Search Console is fastest),
  submit `sitemap.xml`, and confirm the IndexNow key is accepted.
- Google AdSense: in Privacy & messaging, publish the GDPR message for the
  EEA/UK/CH and the US state message. The code denies ad storage in those
  regions until a certified CMP records consent, so ads will not personalise
  there until that message is live.
- AdSense: `ads.txt` is deployed at the site root. Confirm it reads
  `google.com, pub-5783852883880667, DIRECT, f08c47fec0942fa0`.
- AdSense Policy Center: after the first crawl, review any "low value content"
  or consent findings. The list pages are indexable and carry the Google tag
like the rest of the site.

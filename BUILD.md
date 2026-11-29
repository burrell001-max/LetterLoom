# Build order

The word-list pages are generated, so the order below matters. Running the
generator alone must never leave pages without AdSense, which is why
`build_pages.py` writes the head block itself and then runs the post-processor.

1. `python build_pages.py`

   Regenerates the letter-length, starting/ending-letter, unscramble and
   `word-lists.html` pages, plus `sitemap.xml` and `robots.txt`. Every page it
   writes already contains the AdSense meta, the AdSense loader, the Consent
   Mode defaults, OG tags and `lang.js`, because the generator runs the same
   `seo_build.process()` that step 2 runs.

2. `python seo_build.py`

   Post-processes every `.html` file: Open Graph/Twitter tags, the footer nav,
   `lang.js`, and normalises the head block. It is idempotent — the block is
   wrapped in `<!-- ll:head:start -->` / `<!-- ll:head:end -->` markers and
   replaced on each run, so tags are never duplicated. Needed for the
   hand-written pages and for anything generated outside `build_pages.py`.

3. `python build_i18n.py`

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
   These pages carry no `lang.js`: nothing about their language depends on
   JavaScript.

4. `python seo_build.py --audit`

   Read-only check: AdSense meta and loader exactly once, both consent
   defaults, canonical, OG tags, one `<h1>`, title/description lengths, footer
   nav. Expect `502 pages; 0 with issues`.

5. `python check_links.py`

   Internal links (including the localized subdirectories, resolving relative
   paths and honoring `<base>`), images and sitemap URLs.

Because `build_pages.py` imports `head_block()` and `process()` from
`seo_build.py`, "build then publish" is safe on its own: a rebuild cannot strip
AdSense, and running step 2 straight after a build changes nothing.

`build_pages.py` copies the `<style>` blocks from `index.html`, so after
changing shared CSS run step 2 before step 1, or the list pages will keep the
old rules while the home page gets the new ones.

`seo_build.py` holds the publisher ID (`PUB`) and the EEA/UK/CH region list.
Change them there and in `ads.txt`, then re-run steps 1–4.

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

Only the home page is translated so far. Every other page is English with a
localized header, footer and notice, and is canonicalised to English, which is
why hreflang and the sitemap list language URLs only for the home page.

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

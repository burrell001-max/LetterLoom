# Tests

## `failure-line.cjs` — blocked `words.txt` check

Verifies what every tool page shows when `words.txt` cannot be downloaded. It covers all
six tool pages in English and Arabic at 390×844 (`word-checker`, `wordle-solver`,
`bingo-finder`, `quordle-solver`, `spelling-bee-solver`, `daily-rack`).

### Run

```sh
node tests/failure-line.cjs
```

Useful variants:

```sh
node tests/failure-line.cjs --lang=ar                  # Arabic only
node tests/failure-line.cjs --page=wordle-solver       # one page (repeatable)
node tests/failure-line.cjs --verbose                  # print server/browser decisions
```

The script serves the repository itself on `127.0.0.1` with an ephemeral port, so it needs
no dev server and never collides with a running one. Exit code `0` means every combination
passed, `1` means at least one assertion failed, `2` means the harness could not start.

### Prerequisites

Playwright with a Chromium build. Either install it in the repository:

```sh
npm init -y
npm i -D playwright
npx playwright install chromium
```

or point the script at an existing copy:

```sh
PLAYWRIGHT_MODULE="/path/to/node_modules/playwright" node tests/failure-line.cjs
LL_CHROME="/path/to/chrome" node tests/failure-line.cjs
```

Without either, the script falls back to the `npm` npx cache (`_npx/*/node_modules/playwright`)
and the default Playwright browser cache (`ms-playwright/chromium-*`).

### What it asserts

`words.txt` is held for 600 ms and then aborted, so the page's loading line is measurable
before the failure replaces it. For each page and language:

- **Markup** — the failure sentence is rendered by exactly one element, and that element has
  no children of its own. It must take one of the two shapes the pages use: either the failure
  target (`#out`, `#sug` or `#fb`) renders the sentence itself because it already carries
  `.msg`, or a plain target holds a single `<p class="msg">` child. Neither shape may nest a
  paragraph in a paragraph or a `.msg` in a `.msg`, anywhere on the page.
- **Colour** — the sentence's computed colour equals the page's `var(--mut)` and differs from
  the body text colour.
- **Position** — the sentence's text box sits within 24 px of where the loading line sat
  before the fetch failed, so a regression that moves the message across the layout fails.
- **RTL / overflow** — with `?lang=ar` the document direction is `rtl` (and `ltr` for English),
  `documentElement.scrollWidth === clientWidth === 390`, `body.scrollWidth <= 390`, and the
  sentence's text box stays inside the viewport.
- **Loading line** — where `#st` is a separate element it is hidden and empty after the failure.
- **Errors** — no page errors, and no console errors from first-party URLs apart from the
  simulated `words.txt` abort.

The expected Arabic sentence is read from the page's own `window.__llPT` dictionary, so the
check keeps working when a translation changes.

### Notes

- Adding a tool page: add an entry to `PAGES` at the top of the script with its failure target.
- Adding a language: add the language code to `LANGS`; the script needs no other change.
- `sw.js` registration is disabled inside the test so the service worker cache cannot mask the abort.

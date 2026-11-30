/*
 * Blocked-words.txt browser check for the six LetterLoom tool pages.
 *
 * For every tool page, in English and Arabic, at a 390x844 viewport:
 *   - words.txt is delayed and then aborted, so the page shows its failure line;
 *   - the failure line must be one element (the page's own failure target), no
 *     paragraph or .msg nested inside anything, and it must carry .msg;
 *   - its colour must be the page's muted colour (var(--mut)), not body text;
 *   - it must sit where the loading line sat before the fetch failed;
 *   - it must stay inside the viewport with no horizontal overflow, in RTL too;
 *   - the loading line must be cleared and hidden where it is a separate element;
 *   - no console or page errors other than the simulated words.txt abort.
 *
 * Run with:
 *     node tests/failure-line.cjs
 *
 * Options (after the script name):
 *     --page=wordle-solver      only run the named page (repeatable)
 *     --lang=ar                  only run the named language (repeatable)
 *     --verbose                  print each route/setup decision
 *
 * Exit code is 0 when every combination passes, 1 otherwise.
 * The script serves the repository itself on 127.0.0.1 with an ephemeral port,
 * so no dev server or open port is needed. See tests/README.md for prerequisites.
 */
'use strict';

const fs = require('fs');
const http = require('http');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const VIEWPORT = { width: 390, height: 844 };
const LOADING_DELAY_MS = 600; // words.txt is held this long so the loading line can be measured
const POSITION_TOLERANCE_PX = 24;
const SENTENCE = 'Could not load the word list. Please reload the page.';

// Failure target per page: the element the page hands to failed().
const PAGES = [
  { page: 'word-checker', target: '#out' },
  { page: 'wordle-solver', target: '#out' },
  { page: 'bingo-finder', target: '#out' },
  { page: 'quordle-solver', target: '#sug' },
  { page: 'spelling-bee-solver', target: '#out' },
  { page: 'daily-rack', target: '#fb' },
];
const LANGS = ['en', 'ar'];

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.webmanifest': 'application/manifest+json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.xml': 'application/xml; charset=utf-8',
  '.png': 'image/png',
  '.ico': 'image/x-icon',
};

function parseArgs(argv) {
  const opts = { pages: [], langs: [], verbose: false };
  for (const a of argv) {
    if (a === '--verbose') opts.verbose = true;
    else if (a.startsWith('--page=')) opts.pages.push(a.slice(7));
    else if (a.startsWith('--lang=')) opts.langs.push(a.slice(7));
    else throw new Error('Unknown argument: ' + a);
  }
  return opts;
}

function loadPlaywright() {
  const tried = [];
  for (const name of ['playwright', 'playwright-core']) {
    try { return { api: require(name), from: name }; } catch (e) { tried.push(name); }
  }
  const roots = [];
  if (process.env.PLAYWRIGHT_MODULE) roots.push(process.env.PLAYWRIGHT_MODULE);
  const npx = path.join(process.env.LOCALAPPDATA || process.env.HOME || '', 'npm-cache', '_npx');
  try {
    for (const dir of fs.readdirSync(npx)) {
      for (const name of ['playwright', 'playwright-core']) roots.push(path.join(npx, dir, 'node_modules', name));
    }
  } catch (e) { /* no npx cache */ }
  for (const root of roots) {
    try { return { api: require(root), from: root }; } catch (e) { tried.push(root); }
  }
  throw new Error(
    'Playwright not found (tried: ' + tried.join(', ') + ').\n' +
    'Run `npm init -y && npm i -D playwright && npx playwright install chromium` in the repo root,\n' +
    'or point PLAYWRIGHT_MODULE at an existing playwright package directory.'
  );
}

function findChromium(verbose) {
  if (process.env.LL_CHROME && fs.existsSync(process.env.LL_CHROME)) return process.env.LL_CHROME;
  const home = process.env.HOME || process.env.USERPROFILE || '';
  const bases = [
    process.env.PLAYWRIGHT_BROWSERS_PATH,
    process.env.LOCALAPPDATA && path.join(process.env.LOCALAPPDATA, 'ms-playwright'),
    path.join(home, '.cache', 'ms-playwright'),
    path.join(home, 'Library', 'Caches', 'ms-playwright'),
  ].filter(Boolean);
  const found = [];
  for (const base of bases) {
    let dirs = [];
    try { dirs = fs.readdirSync(base); } catch (e) { continue; }
    for (const dir of dirs) {
      if (!/^chromium(-\d+)?$/.test(dir)) continue;
      const sub = path.join(base, dir, 'chrome-win64', 'chrome.exe');
      const alt = path.join(base, dir, 'chrome-linux', 'chrome');
      const mac = path.join(base, dir, 'chrome-mac', 'Chromium.app', 'Contents', 'MacOS', 'Chromium');
      for (const candidate of [sub, alt, mac]) {
        if (fs.existsSync(candidate)) found.push({ dir, candidate });
      }
    }
  }
  found.sort((a, b) => a.dir.localeCompare(b.dir, 'en', { numeric: true }));
  const pick = found.length ? found[found.length - 1].candidate : undefined;
  if (verbose) console.log('chromium: ' + (pick || 'Playwright default'));
  return pick;
}

function startServer(verbose) {
  const server = http.createServer((req, res) => {
    let rel;
    try { rel = decodeURIComponent(new URL(req.url, 'http://127.0.0.1').pathname); } catch (e) { rel = '/'; }
    if (rel.endsWith('/')) rel += 'index.html';
    const file = path.join(ROOT, path.normalize(rel).replace(/^([/\\])+/, ''));
    if (!file.startsWith(ROOT)) { res.writeHead(403).end('forbidden'); return; }
    fs.readFile(file, (err, body) => {
      if (err) { res.writeHead(404, { 'content-type': 'text/plain' }).end('not found'); return; }
      res.writeHead(200, { 'content-type': MIME[path.extname(file).toLowerCase()] || 'application/octet-stream' });
      res.end(body);
    });
  });
  return new Promise(resolve => {
    server.listen(0, '127.0.0.1', () => {
      const base = 'http://127.0.0.1:' + server.address().port + '/';
      if (verbose) console.log('serving ' + ROOT + ' at ' + base);
      resolve({ server, base });
    });
  });
}

// Geometry and style of the element carrying the failure sentence.
function measureFailure({ target, sentence }) {
  const box = document.querySelector(target);
  if (!box) return { missing: true };
  const carriers = [...document.querySelectorAll('*')].filter(el => {
    if (el.children.length) return false;
    return el.textContent.trim() === sentence;
  });
  const el = carriers[0];
  const rg = document.createRange();
  rg.selectNodeContents(el || box);
  const tr = rg.getBoundingClientRect();
  const probe = document.createElement('span');
  probe.style.color = 'var(--mut)';
  document.body.appendChild(probe);
  const muted = getComputedStyle(probe).color;
  probe.remove();
  return {
    carriers: carriers.length,
    isTarget: !!el && el === box,
    childOfTarget: !!el && el.parentElement === box,
    targetHasMsg: /(^|\s)msg(\s|$)/.test(box.className || ''),
    html: el ? el.outerHTML.replace(/\s+/g, ' ').slice(0, 120) : null,
    tag: el ? el.tagName : null,
    classes: el ? el.className : null,
    childElements: el ? el.children.length : -1,
    nestedParagraphs: document.querySelectorAll('p p').length,
    nestedMsg: document.querySelectorAll('.msg .msg').length,
    colour: el ? getComputedStyle(el).color : null,
    muted,
    bodyColour: getComputedStyle(document.body).color,
    textTop: Math.round(tr.top * 10) / 10,
    textLeft: Math.round(tr.left * 10) / 10,
    textRight: Math.round(tr.right * 10) / 10,
    text: el ? el.textContent.trim() : box.textContent.trim(),
    htmlScroll: document.documentElement.scrollWidth,
    htmlClient: document.documentElement.clientWidth,
    bodyScroll: document.body.scrollWidth,
    direction: getComputedStyle(document.documentElement).direction,
  };
}

// Where the loading line sits, measured before words.txt is allowed to fail.
function measureLoading(target) {
  const st = document.querySelector('#st');
  const el = st && st.getBoundingClientRect().height > 0 ? st : document.querySelector(target);
  if (!el) return { top: null };
  const rg = document.createRange();
  rg.selectNodeContents(el);
  return { top: Math.round(rg.getBoundingClientRect().top * 10) / 10, text: el.textContent.trim() };
}

async function runCase(browser, base, spec, lang, verbose) {
  const trace = (...parts) => { if (verbose) console.log('  [' + spec.page + ' ' + lang + '] ' + parts.join(' ')); };
  const context = await browser.newContext({ viewport: VIEWPORT, locale: lang === 'ar' ? 'ar-EG' : 'en-US' });
  await context.addInitScript(() => {
    if (navigator.serviceWorker) navigator.serviceWorker.register = () => Promise.reject(new Error('service worker disabled by test'));
  });
  const page = await context.newPage();
  page.setDefaultTimeout(20000);
  page.setDefaultNavigationTimeout(25000);
  const errors = [];
  page.on('pageerror', e => errors.push('pageerror: ' + e.message));
  page.on('console', m => {
    if (m.type() !== 'error') return;
    const url = (m.location() && m.location().url) || '';
    if (/words\.txt/.test(url)) return; // the abort under test
    if (url && !url.startsWith(base)) return; // third-party ad/analytics requests
    errors.push('console: ' + m.text());
  });

  await page.route('**/words.txt', async route => {
    await new Promise(r => setTimeout(r, LOADING_DELAY_MS));
    await route.abort();
  });

  try {
    trace('goto');
    await page.goto(base + spec.page + '.html?lang=' + lang, { waitUntil: 'domcontentloaded' });
    await page.waitForTimeout(150);
    trace('loading-line');
    const loading = await page.evaluate(measureLoading, spec.target);

    trace('sentence');
    const sentence = await page.evaluate(async () => {
      const en = 'Could not load the word list. Please reload the page.';
      if (window.__llLang === 'en') return en;
      if (!window.__llPT) await new Promise(r => setTimeout(r, 400));
      const dict = (window.__llPT && window.__llPT[window.__llLang || 'en']) || {};
      return (dict.ui && dict.ui[en]) || en;
    });

    try {
      await page.waitForFunction(({ target, text }) => {
        const el = document.querySelector(target);
        return !!el && el.textContent.trim() === text;
      }, { target: spec.target, text: sentence }, { timeout: 15000 });
    } catch (e) {
      const shown = await page.evaluate(t => {
        const el = document.querySelector(t);
        return el ? JSON.stringify(el.textContent.trim()) : '(no element) ' + t;
      }, spec.target);
      throw new Error('failure line never appeared in ' + spec.target + ': expected ' + JSON.stringify(sentence) + ', found ' + shown);
    }

    trace('measure-failure');
    const m = await page.evaluate(measureFailure, { target: spec.target, sentence });
    const st = await page.evaluate(() => {
      const el = document.querySelector('#st');
      return el ? { hidden: el.hidden, text: el.textContent, isTarget: el.id === 'out' || el.id === 'sug' || el.id === 'fb' } : null;
    });

    const delta = loading.top == null ? null : Math.round((m.textTop - loading.top) * 10) / 10;
    // Two shapes are valid: the .msg target renders the sentence itself, or a plain
    // target holds one <p class="msg"> child. Nesting the two is what must not happen.
    const ownedByTarget = m.isTarget === true && m.targetHasMsg === true;
    const ownedByChild = m.childOfTarget === true && m.targetHasMsg === false;
    const checks = {
      'sentence': m.text === sentence,
      'one-carrier': m.carriers === 1,
      'valid-shape': ownedByTarget || ownedByChild,
      'single-element': m.childElements === 0,
      'msg-class': /(^|\s)msg(\s|$)/.test(m.classes || ''),
      'no-nested': m.nestedParagraphs === 0 && m.nestedMsg === 0,
      'muted': m.colour === m.muted && m.colour !== m.bodyColour,
      'position': delta != null && Math.abs(delta) <= POSITION_TOLERANCE_PX,
      'rtl/ltr': m.direction === (lang === 'ar' ? 'rtl' : 'ltr'),
      'no-overflow': m.htmlScroll === VIEWPORT.width && m.htmlClient === VIEWPORT.width && m.bodyScroll <= VIEWPORT.width,
      'inside-viewport': m.textLeft >= -0.5 && m.textRight <= VIEWPORT.width + 0.5,
      'loading-cleared': !st || st.isTarget || (st.hidden === true && st.text === ''),
      'no-errors': errors.length === 0,
    };
    return { sentence, loading, m, st, delta, errors, checks };
  } finally {
    await page.close().catch(() => {});
    await context.close().catch(() => {});
  }
}

(async () => {
  const opts = parseArgs(process.argv.slice(2));
  const pages = PAGES.filter(p => !opts.pages.length || opts.pages.includes(p.page));
  const langs = LANGS.filter(l => !opts.langs.length || opts.langs.includes(l));
  if (!pages.length || !langs.length) throw new Error('No page/language selection matched.');

  const { api: pw, from } = loadPlaywright();
  if (opts.verbose) console.log('playwright: ' + from);
  const executablePath = findChromium(opts.verbose);
  const browser = await pw.chromium.launch(executablePath ? { executablePath } : {});
  const { server, base } = await startServer(opts.verbose);

  let failures = 0;
  let total = 0;
  try {
    for (const spec of pages) {
      for (const lang of langs) {
        total++;
        const label = spec.page + ' ' + lang;
        let r;
        try {
          r = await runCase(browser, base, spec, lang, opts.verbose);
        } catch (e) {
          failures++;
          console.log('FAIL ' + label + ' threw: ' + e.message.split('\n')[0]);
          continue;
        }
        const failed = Object.keys(r.checks).filter(k => !r.checks[k]);
        if (failed.length) failures++;
        console.log(
          (failed.length ? 'FAIL ' : 'PASS ') + label +
          ' markup=' + (r.m.html || '(none)') +
          ' colour=' + r.m.colour + (r.m.colour === r.m.muted ? ' (muted)' : ' (NOT muted)') +
          ' delta=' + r.delta + 'px (tolerance ' + POSITION_TOLERANCE_PX + ')' +
          ' dir=' + r.m.direction +
          ' width=' + r.m.htmlScroll + '/' + r.m.htmlClient + '/' + r.m.bodyScroll +
          ' text="' + r.m.text + '"' +
          (r.errors.length ? ' errors=' + JSON.stringify(r.errors) : '') +
          (failed.length ? ' FAILED: ' + failed.join(',') : '')
        );
      }
    }
  } finally {
    await browser.close().catch(() => {});
    server.close();
  }

  console.log(failures === 0
    ? 'ALL_PASS (' + total + ' combinations)'
    : 'FAILURES ' + failures + '/' + total);
  process.exit(failures === 0 ? 0 : 1);
})().catch(err => {
  console.error(err && err.message ? err.message : err);
  process.exit(2);
});

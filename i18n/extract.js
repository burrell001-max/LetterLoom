/* Dump the home-page translation dictionaries as JSON for build_i18n.py.
 * Sources: lang-home.js (fr, de, pt, it, ja, ko, ar) and lang.js (nl, es, C).
 * Run from the repo root: node i18n/extract.js */
const fs = require('fs');
const path = require('path');

global.window = {};
require(path.join(__dirname, '..', 'lang-home.js'));
const src = fs.readFileSync(path.join(__dirname, '..', 'lang.js'), 'utf8');

function pick(name, re) {
  const m = src.match(re);
  if (!m) throw new Error('could not extract ' + name + ' from lang.js');
  return new Function('return (' + m[1] + ')')();
}

/* lang-new.js holds the cards added after the dictionaries were written. Merge
 * them here so the static /xx/ home pages list the same tools as the English
 * page and as the runtime translation in lang.js. */
global.window.__llNew = {};
try {
  require(path.join(__dirname, '..', 'lang-new.js'));
} catch (e) {
  /* the file is optional on older checkouts */
}
const extra = global.window.__llNew || {};

const out = Object.assign({}, global.window.__llHomeT);
Object.keys(extra).forEach(function (code) {
  if (!out[code]) return;
  out[code].tools = (out[code].tools || []).concat(extra[code].tools || []);
  out[code].guides = (out[code].guides || []).concat(extra[code].guides || []);
});
out.nl = pick('T.nl', /T\.nl = (\{[\s\S]*?\n  \});/);
out.es = pick('T.es', /T\.es = (\{[\s\S]*?\n  \});/);
[['nl'], ['es']].forEach(function (c) {
  var code = c[0], src2 = extra[code];
  if (!src2) return;
  out[code].tools = (out[code].tools || []).concat(src2.tools || []);
  out[code].guides = (out[code].guides || []).concat(src2.guides || []);
});
const chrome = pick('C', /var C = (\{[\s\S]*?\n  \});/);

/* The header tools menu labels live in TL in lang.js, keyed by href; fold them
 * into the chrome dictionary so the static pages bake the same words the
 * runtime translation shows. */
const tl = pick('TL', /var TL = (\{[\s\S]*?\n  \});/);
Object.keys(tl).forEach(function (code) {
  if (!chrome[code]) return;
  chrome[code].tools = tl[code].tools;
  chrome[code].guides = tl[code].guides;
  chrome[code].toolNames = tl[code].items;
});

process.stdout.write(JSON.stringify({ T: out, C: chrome }));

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

const out = Object.assign({}, global.window.__llHomeT);
out.nl = pick('T.nl', /T\.nl = (\{[\s\S]*?\n  \});/);
out.es = pick('T.es', /T\.es = (\{[\s\S]*?\n  \});/);
const chrome = pick('C', /var C = (\{[\s\S]*?\n  \});/);

process.stdout.write(JSON.stringify({ T: out, C: chrome }));

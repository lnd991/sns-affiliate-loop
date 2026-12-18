// Compute remaining untranslated articles for a target language against a
// reference language's translation_key universe (default: zh-TW canonical 326).
// Usage: node scripts/plan-remaining.js <langCode> [refLang]
//   e.g. node scripts/plan-remaining.js am en   -> parity vs the en 500-key set
// Prints the next 48 articles in reference-file order with the Japanese
// source file and the expected output file for each.
const fs = require('fs');
const path = require('path');
const POSTS = path.join(__dirname, '..', 'docs', '_posts');
const lang = process.argv[2] || 'tl';
const ref = process.argv[3] || 'zh-TW';

function readHead(f) {
  const fd = fs.openSync(path.join(POSTS, f), 'r');
  const buf = Buffer.alloc(4000);
  const bytes = fs.readSync(fd, buf, 0, 4000, 0);
  fs.closeSync(fd);
  return buf.slice(0, bytes).toString('utf8');
}

// ref universe: key -> filename
const universe = new Map();
// target done: key -> filename
const done = new Map();
// ja sources: key -> { file, date } (ja files have no `lang:` field)
const ja = new Map();
for (const f of fs.readdirSync(POSTS)) {
  if (!f.endsWith('.md')) continue;
  const text = readHead(f);
  const m = text.match(/^translation_key:\s*(\S+)/m);
  if (!m) continue;
  const key = m[1];
  const lm = text.match(/^lang:\s*"?([^"\s]+)"?/m);
  const fileLang = lm ? lm[1] : 'ja';
  if (fileLang === ref) universe.set(key, f);
  else if (fileLang === lang) done.set(key, f);
  else if (fileLang === 'ja') {
    const d = (f.match(/^(\d{4}-\d{2}-\d{2})-/) || [])[1];
    if (d) ja.set(key, { file: f, date: d });
  }
}

const bonus = [...done.keys()].filter((k) => !universe.has(k)).length;
const inUniverse = done.size - bonus;
const missing = [...universe.keys()].filter((k) => !done.has(k));

// Order: keep reference file-date order for a stable progression
const byFile = [...universe.entries()]
  .sort((a, b) => a[1].localeCompare(b[1]))
  .map(([k]) => k)
  .filter((k) => !done.has(k));

console.log(`universe (${ref} canonical): ${universe.size}`);
console.log(`${lang} done: ${done.size} (${inUniverse} in universe, ${bonus} bonus)`);
console.log(`${lang} remaining: ${missing.length}`);
console.log('--- remaining in order ---');
byFile.forEach((k, i) => {
  const src = ja.get(k);
  const srcName = src ? src.file : 'NO-JA-SOURCE';
  const outName = src ? `${src.date}-${k}-${lang}.md` : `?-${k}-${lang}.md`;
  console.log(`${i + 1}. ${k}`);
  console.log(`   src: docs\\_posts\\${srcName}`);
  console.log(`   out: docs\\_posts\\${outName}`);
});

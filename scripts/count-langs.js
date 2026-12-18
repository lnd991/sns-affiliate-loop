// Exact per-language article counts using front matter `lang:` field.
// ja = files without a `lang:` field. Usage: node scripts/count-langs.js
const fs = require('fs');
const path = require('path');
const POSTS = path.join(__dirname, '..', 'docs', '_posts');
const counts = {};
for (const f of fs.readdirSync(POSTS)) {
  if (!f.endsWith('.md')) continue;
  const fd = fs.openSync(path.join(POSTS, f), 'r');
  const buf = Buffer.alloc(4000);
  const bytes = fs.readSync(fd, buf, 0, 4000, 0);
  fs.closeSync(fd);
  const head = buf.slice(0, bytes).toString('utf8');
  const m = head.match(/^lang:\s*"?([^"\s]+)"?/m);
  const lang = m ? m[1] : 'ja';
  counts[lang] = (counts[lang] || 0) + 1;
}
const sorted = Object.entries(counts).sort((a, b) => b[1] - a[1]);
for (const [l, c] of sorted) console.log(`${l}\t${c}`);
console.log(`TOTAL\t${sorted.reduce((a, [, c]) => a + c, 0)}`);

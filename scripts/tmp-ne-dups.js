// Find duplicate translation_keys among -ne files
const fs = require('fs');
const path = require('path');
const POSTS = path.join(__dirname, '..', 'docs', '_posts');
const byKey = {};
for (const f of fs.readdirSync(POSTS)) {
  if (!f.endsWith('-ne.md')) continue;
  const text = fs.readFileSync(path.join(POSTS, f), 'utf8');
  const m = text.match(/^translation_key:\s*(\S+)/m);
  const k = m ? m[1] : '(no key)';
  (byKey[k] = byKey[k] || []).push(f);
}
const out = [];
for (const [k, list] of Object.entries(byKey)) {
  if (list.length > 1) out.push(k + ' =>\n  ' + list.join('\n  '));
}
fs.writeFileSync('C:\\Users\\chi\\Downloads\\loop\\ne-dups.txt', out.join('\n') || 'no duplicates', 'utf8');
console.log('duplicated keys: ' + out.length);

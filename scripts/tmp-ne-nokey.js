// Find -ne files without translation_key
const fs = require('fs');
const path = require('path');
const POSTS = path.join(__dirname, '..', 'docs', '_posts');
const missing = [];
for (const f of fs.readdirSync(POSTS)) {
  if (!f.endsWith('-ne.md')) continue;
  const text = fs.readFileSync(path.join(POSTS, f), 'utf8');
  if (!/^translation_key:\s*(\S+)/m.test(text)) missing.push(f);
}
console.log(missing.length ? 'files missing translation_key:\n' + missing.join('\n') : 'none missing');

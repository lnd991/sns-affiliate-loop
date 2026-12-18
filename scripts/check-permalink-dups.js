// Check for duplicate permalinks within each language edition
// Usage: node scripts/check-permalink-dups.js [langSuffix ...]  (default: all)
const fs = require('fs');
const path = require('path');
const POSTS = path.join(__dirname, '..', 'docs', '_posts');
const args = process.argv.slice(2);
const files = fs.readdirSync(POSTS).filter((f) => f.endsWith('.md'));
const byLang = {};
for (const f of files) {
  const m = f.match(/-([a-z]{2}(?:-[a-zA-Z]{2,3})?)\.md$/);
  const lang = m ? m[1] : 'ja';
  if (args.length && !args.includes(lang)) continue;
  const text = fs.readFileSync(path.join(POSTS, f), 'utf8');
  const p = (text.match(/^permalink:\s*(\S+)/m) || [])[1];
  if (!p) continue;
  const key = lang + ' ' + p.replace(/\/?$/, '/');
  (byLang[key] = byLang[key] || []).push(f);
}
let dups = 0;
for (const [key, list] of Object.entries(byLang)) {
  if (list.length > 1) {
    dups++;
    console.log('DUPLICATE permalink [' + key + ']:');
    list.forEach((f) => console.log('  ' + f));
  }
}
console.log(dups === 0 ? 'no duplicate permalinks' : `${dups} duplicated permalink group(s)`);

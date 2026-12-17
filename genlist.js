const fs = require('fs');
const path = require('path');
const postsDir = path.join('C:\\Users\\chi\\Downloads\\loop', 'docs', '_posts');
const files = fs.readdirSync(postsDir).filter(f => f.endsWith('.md'));
const fmRe = /^---\r?\n([\s\S]*?)\r?\n---/;
function field(front, key) {
  const m = front.match(new RegExp(`^${key}:\\s*(.*)$`, 'm'));
  return m ? m[1].trim().replace(/^"(.*)"$/, '$1') : '';
}
function readPost(file) {
  let t = fs.readFileSync(path.join(postsDir, file), 'utf8');
  if (t.charCodeAt(0) === 0xFEFF) t = t.slice(1);
  const m = t.match(fmRe);
  if (!m) return null;
  const front = m[1];
  const base = file.replace(/\.md$/, '');
  const dm = base.match(/^(\d{4}-\d{2}-\d{2})-(.*)/);
  return {
    file, date: field(front, 'date') || (dm ? dm[1] : ''),
    lang: field(front, 'lang') || 'ja',
    key: field(front, 'translation_key') || (dm ? dm[2] : base),
    slug: dm ? dm[2] : base,
    category: field(front, 'category'),
    image: field(front, 'image'),
    affiliateLink: field(front, 'affiliate_link'),
    title: field(front, 'title'),
  };
}
const posts = files.map(readPost).filter(Boolean);
const trKeys = new Set(posts.filter(p => p.lang === 'tr').map(p => p.key));
const jaSources = posts.filter(p => p.lang === 'ja');
const missing = jaSources.filter(p => !trKeys.has(p.key));
missing.slice(0, 10).forEach((p, i) => {
  console.log((1 + i) + ') ' + p.file + ' | date=' + p.date + ' | key=' + p.key + ' | cat=' + p.category + ' | aff=' + (p.affiliateLink ? 'Y' : 'n') + ' | img=' + p.image + ' | ' + p.title);
});

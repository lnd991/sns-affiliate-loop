const fs = require('fs');
const path = require('path');
const postsDir = 'docs/_posts';
const files = fs.readdirSync(postsDir).filter(f => f.endsWith('.md'));
const doneFiles = files.filter(f => /-ha\.md$/.test(f)).sort();
const doneMap = {}; // slug -> YYYY/MM/DD
for (const f of doneFiles) {
  const m = f.match(/^(\d{4})-(\d{2})-(\d{2})-(.+)-ha\.md$/);
  if (m) doneMap[m[4]] = m[1] + '/' + m[2] + '/' + m[3];
}
const promptText = fs.readFileSync('prompts/23-i18n-ha-translation.md', 'utf8');
const lines = promptText.split(/\r?\n/);
const targetAll = [];
for (const l of lines) {
  const m = l.match(/^([a-z0-9-]+)\|(\d{4}\/\d{2}\/\d{2})$/);
  if (m) targetAll.push({ slug: m[1], date: m[2] });
}
const seen = new Set();
const target = [];
for (const t of targetAll) {
  if (!seen.has(t.slug)) { seen.add(t.slug); target.push(t); }
}
const remaining = target.filter(t => !doneMap[t.slug]);
console.log('done:', Object.keys(doneMap).length, 'target:', target.length, 'remaining:', remaining.length);
remaining.forEach((t, i) => {
  const jp = t.date.replace(/\//g, '-') + '-' + t.slug + '.md';
  const p = path.join(postsDir, jp);
  let lines = 0, bytes = 0, exists = false;
  if (fs.existsSync(p)) {
    exists = true;
    const txt = fs.readFileSync(p, 'utf8');
    lines = txt.split(/\r?\n/).length;
    bytes = Buffer.byteLength(txt, 'utf8');
  }
  console.log((i+1) + '|' + t.date + '|' + t.slug + '|' + jp + '|lines=' + lines + '|bytes=' + bytes + '|exists=' + exists);
});
fs.writeFileSync('ha_remaining.json', JSON.stringify(remaining, null, 2), 'utf8');
fs.writeFileSync('ha_done_map.json', JSON.stringify(doneMap, null, 2), 'utf8');
console.log('wrote ha_remaining.json, ha_done_map.json');

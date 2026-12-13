// Temporary helper: list ja posts grouped by category (top 3 each)
const fs = require('fs');
const path = require('path');
const dir = path.join(__dirname, '..', 'docs', '_posts');
const files = fs.readdirSync(dir).filter(f => f.endsWith('.md'));
const out = {};
for (const f of files) {
  const t = fs.readFileSync(path.join(dir, f), 'utf8');
  const end = t.indexOf('---', 3);
  if (end === -1) continue;
  const fm = t.slice(0, end);
  const lang = (fm.match(/^lang:\s*(\S+)/m) || [])[1];
  if (lang && lang !== 'ja') continue;
  const cat = (fm.match(/^category:\s*(\S+)/m) || [])[1];
  if (!cat) continue;
  const title = (fm.match(/^title:\s*"?(.*?)"?\s*$/m) || [])[1] || f;
  const perma = (fm.match(/^permalink:\s*(\S+)/m) || [])[1] || ('/' + f.replace(/^\d{4}-\d{2}-\d{2}-/, '').replace(/\.md$/, '') + '/');
  if (!out[cat]) out[cat] = [];
  out[cat].push({ perma, title });
}
for (const c of Object.keys(out).sort()) {
  console.log('== ' + c + ' (' + out[c].length + ')');
  out[c].slice(0, 3).forEach(x => console.log(x.perma + ' | ' + x.title));
}

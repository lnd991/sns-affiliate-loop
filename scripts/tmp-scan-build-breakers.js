const fs = require('fs');
const path = require('path');

const layouts = fs.readdirSync('docs/_layouts').map(f => f.replace(/\.[^.]+$/, ''));
console.log('layouts available:', layouts.join(', '));

const results = [];
function walk(dir) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (e.name.startsWith('.')) continue; // skip .jekyll-cache
    const p = path.join(dir, e.name);
    if (e.isDirectory()) {
      if (/^(am|ar|bn|de|en|es|fr|hi|id|it|pt-br|ru|ur|zh-cn|assets|categories|links|_data|_includes|_layouts|_posts)$/.test(e.name)) {
        // skip language dirs and known dirs for speed, but check links/ separately below
        if (e.name === 'links') { walk(p); }
        continue;
      }
      walk(p);
    } else {
      const t = fs.readFileSync(p, 'utf8');
      if (t.startsWith('---')) {
        const m = t.match(/^---\r?\n([\s\S]*?)\r?\n---/);
        const lm = m && m[1].match(/^layout:\s*(\S+)/m);
        const layout = lm ? lm[1] : null;
        if (layout && layout !== 'null' && !layouts.includes(layout)) {
          results.push({ file: p, issue: 'missing layout: ' + layout });
        }
        // liquid balance check
        const open = (t.match(/{{/g) || []).length;
        const close = (t.match(/}}/g) || []).length;
        if (open !== close) results.push({ file: p, issue: `liquid braces mismatch {{=${open} }}=${close}` });
        const o = (t.match(/{%/g) || []).length;
        const c = (t.match(/{%\s*end/ig) || []).length;
      }
    }
  }
}
walk('docs');

// also scan links dir explicitly
fs.readdirSync('docs/links', { withFileTypes: true }).forEach(e => {
  const p = path.join('docs/links', e.name);
  if (e.isFile()) {
    const t = fs.readFileSync(p, 'utf8');
    if (t.startsWith('---')) {
      const m = t.match(/^---\r?\n([\s\S]*?)\r?\n---/);
      const lm = m && m[1].match(/^layout:\s*(\S+)/m);
      const layout = lm ? lm[1] : null;
      if (layout && layout !== 'null' && !layouts.includes(layout)) {
        results.push({ file: p, issue: 'missing layout: ' + layout });
      }
    }
  }
});

console.log('issues found:', results.length);
results.forEach(r => console.log(' -', r.file, ':', r.issue));

// Fix remaining check-posts problems (hi/ne broken links, ne/zh-CN baseurl missing)
const fs = require('fs');
const path = require('path');
const POSTS = 'docs/_posts';

// Build set of real permalinks per lang
const perm = new Set();
for (const f of fs.readdirSync(POSTS)) {
  if (!f.endsWith('.md')) continue;
  const t = fs.readFileSync(path.join(POSTS, f), 'utf8');
  const m = t.slice(0, 4000).match(/^permalink:\s*\"?([^\"\s]+)\"?/m);
  if (m) perm.add(m[1].replace(/\/+$/, ''));
}
const rel = u => u.replace(/\/+$/, '').replace(/^\/sns-affiliate-loop/, '');

const targets = {
  hi: [
    '2026-12-11-iteration-144-web-meeting-audio-check-hi.md'
  ],
  ne: [
    '2026-12-11-lan-cable-checklist-ne.md',
    '2026-12-11-monitor-riser-checklist-ne.md'
  ],
  'zh-CN': [
    '2026-12-11-planner-checklist-zh.md',
    '2026-12-11-pocket-file-checklist-zh.md',
    '2026-12-11-portable-monitor-checklist-zh.md'
  ]
};

let fixed = 0;
for (const lang of Object.keys(targets)) {
  for (const f of targets[lang]) {
    const p = path.join(POSTS, f);
    let t = fs.readFileSync(p, 'utf8');
    const before = t;
    if (lang === 'hi' || lang === 'ne') {
      // de-link [text](url) -> text when target not existing
      t = t.replace(new RegExp('\\[([^\\]]+)\\]\\((\\/sns-affiliate-loop\\/' + lang + '\\/[^)\\s]+)\\)', 'g'), (m, text, url) => {
        if (perm.has(rel(url))) return m;
        fixed++;
        return text;
      });
    } else {
      // add baseurl prefix /sns-affiliate-loop
      t = t.replace(new RegExp('\\[([^\\]]+)\\]\\((\\/' + lang + '\\/[^)\\s]+)\\)', 'g'), (m, text, url) => {
        if (url.startsWith('/sns-affiliate-loop/')) return m;
        fixed++;
        return '[' + text + '](/sns-affiliate-loop' + url + ')';
      });
    }
    if (t !== before) fs.writeFileSync(p, t, 'utf8');
  }
}
console.log('fixed: ' + fixed);

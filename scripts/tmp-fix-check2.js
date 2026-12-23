// Fix zh-CN baseurl missing prefix
const fs = require('fs');
const path = require('path');
const POSTS = 'docs/_posts';
const files = [
  '2026-12-11-monitor-riser-checklist-ne.md',
  '2026-12-11-planner-checklist-zh.md',
  '2026-12-11-pocket-file-checklist-zh.md',
  '2026-12-11-portable-monitor-checklist-zh.md'
];
let fixed = 0;
for (const f of files) {
  const p = path.join(POSTS, f);
  let t = fs.readFileSync(p, 'utf8');
  const before = t;
  const langDir = f.endsWith('-ne.md') ? 'ne' : 'zh-cn';
  t = t.replace(new RegExp('\\[([^\\]]+)\\]\\((\\/' + langDir + '\\/[^)\\s]+)\\)', 'g'), (m, text, url) => {
    if (url.startsWith('/sns-affiliate-loop/')) return m;
    fixed++;
    return '[' + text + '](/sns-affiliate-loop' + url + ')';
  });
  if (t !== before) fs.writeFileSync(p, t, 'utf8');
}
console.log('fixed: ' + fixed);

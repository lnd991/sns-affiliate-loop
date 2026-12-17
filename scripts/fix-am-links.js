const fs = require('fs');
const { execSync } = require('child_process');

const fixes = [
  { file: 'docs/_posts/2026-12-11-seal-ink-checklist-am.md', from: '/sns-affiliate-loop/am/2026/12/11/staple-refill-checklist/', to: '/sns-affiliate-loop/2026/12/11/staple-refill-checklist/' },
  { file: 'docs/_posts/2026-12-11-seal-mat-checklist-am.md', from: '/sns-affiliate-loop/am/2026/12/11/stamp-pad-checklist/', to: '/sns-affiliate-loop/2026/12/11/stamp-pad-checklist/' },
];

for (const { file, from, to } of fixes) {
  const original = execSync(`git show HEAD~1:${file}`, { encoding: 'utf8' });
  const out = original.split(from).join(to);
  fs.writeFileSync(file, out, 'utf8');
  console.log(`${file}: ${original.includes(from) ? 'replaced' : 'pattern not found'} (${original.length} -> ${out.length})`);
}

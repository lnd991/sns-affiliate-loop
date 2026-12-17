const fs = require('fs');

const fixes = [
  { file: 'docs/_posts/2026-12-12-desk-monitor-riser-printer-checklist-it.md', from: '/sns-affiliate-loop/it/2026/12/12/desk-monitor-riser-projector-checklist/', to: '/sns-affiliate-loop/2026/12/12/desk-monitor-riser-projector-checklist/' },
  { file: 'docs/_posts/2026-12-12-desk-under-desk-drawer-checklist-ru.md', from: '/sns-affiliate-loop/ru/2026/12/12/desk-under-desk-organizer-checklist/', to: '/sns-affiliate-loop/2026/12/12/desk-under-desk-organizer-checklist/' },
];

for (const { file, from, to } of fixes) {
  const text = fs.readFileSync(file, 'utf8').replace(/^\uFEFF/, '');
  if (!text.includes(from)) { console.log(`${file}: pattern not found`); continue; }
  fs.writeFileSync(file, text.split(from).join(to), 'utf8');
  console.log(`${file}: replaced`);
}

const fs = require('fs');

const files = [
  'docs/_posts/2026-12-11-seal-ink-checklist-am.md',
  'docs/_posts/2026-12-11-seal-mat-checklist-am.md',
];

for (const file of files) {
  let text = fs.readFileSync(file, 'utf8');
  text = text.replace(/^\uFEFF/, '');
  fs.writeFileSync(file, text, 'utf8');
  const head = text.slice(0, 4);
  console.log(`${file}: starts with ${JSON.stringify(head)}`);
}

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');

const name = '2026-12-09-iteration-067-home-desk-checklist-tr.md';
const text = fs.readFileSync(path.join(postsDir, name), 'utf8');

const match = text.match(/^---\r?\n([\s\S]*?)\r?\n---/);
if (!match) {
    console.log('No front matter');
    process.exit(1);
}
const front = match[1];
const body = text.slice(match[0].length);

const field = (key) => {
    const m = front.match(new RegExp(`^${key}:\\s*(.*)$`, 'm'));
    return m ? m[1].trim().replace(/^"(.*)"$/, '$1') : '';
};

const lang = field('lang') || 'ja';
const refHeading = lang === 'tr' ? '## Kaynaklar' : '## References';

console.log('lang:', lang);
console.log('refHeading:', JSON.stringify(refHeading));
console.log('body.length:', body.length);

const refStart = body.indexOf(refHeading);
console.log('refStart:', refStart);

if (refStart >= 0) {
    console.log('FOUND!');
} else {
    console.log('NOT FOUND!');
    // Debug: show first 100 chars of body
    console.log('Body start:', body.substring(0, 200));
}
const fs = require('fs');
const path = require('path');

const postsDir = 'C:/Users/chi/Downloads/loop/docs/_posts';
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
    const refEnd = body.indexOf('\n## ', refStart + 1);
    console.log('refEnd:', refEnd);
    const refSection = body.slice(refStart, refEnd < 0 ? body.length : refEnd);
    console.log('refSection length:', refSection.length);
    console.log('First 100 chars:', refSection.substring(0, 100));
} else {
    console.log('REFERENCE HEADING NOT FOUND!');
    // Search for similar strings
    const lines = body.split('\n');
    for (let i = 0; i < lines.length; i++) {
        if (lines[i].includes('Kaynaklar')) {
            console.log('Found Kaynaklar at line', i, ':', lines[i].substring(0, 80));
        }
    }
}
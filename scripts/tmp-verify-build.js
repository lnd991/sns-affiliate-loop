const fs = require('fs');
const t = fs.readFileSync('R:/Temp/jekyll-test/links/index.html', 'utf8');
console.log('doctype:', t.startsWith('<!DOCTYPE html>'));
console.log('no unresolved liquid:', !t.includes('{{'));
console.log('has links-page:', t.includes('links-page'));
console.log('links title:', (t.match(/<title>([^<]*)<\/title>/) || [])[1]);
const m = fs.readFileSync('R:/Temp/jekyll-test/2026/12/12/monitor-arm-checklist/index.html', 'utf8');
console.log('monitor-arm og:title:', (m.match(/og:title" content="([^"]*)"/) || [])[1]);
console.log('monitor-arm twitter:card:', (m.match(/twitter:card" content="([^"]*)"/) || [])[1]);

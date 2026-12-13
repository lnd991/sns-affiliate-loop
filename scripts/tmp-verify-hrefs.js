const fs = require('fs');
const t = fs.readFileSync('R:/Temp/jekyll-test3/links/index.html', 'utf8');
const hrefs = [...t.matchAll(/href="([^"]*)"/g)].map(m => m[1]);
console.log('all hrefs:');
[...new Set(hrefs)].forEach(h => console.log(' -', h));
// any doubled baseurl?
const bad = hrefs.filter(h => h.includes('sns-affiliate-loop/sns-affiliate-loop'));
console.log('doubled baseurl hrefs:', bad.length);

const fs = require('fs');
const p = 'docs/links/index.html';
let t = fs.readFileSync(p, 'utf8');

const before = (t.match(/'\/sns-affiliate-loop\//g) || []).length;
// relative_url already prepends baseurl (/sns-affiliate-loop), so Liquid args must be site-relative
t = t.replace(/'\/sns-affiliate-loop\//g, "'/");
fs.writeFileSync(p, t, 'utf8');

const after = (t.match(/'\/sns-affiliate-loop\//g) || []).length;
console.log('fixed occurrences:', before, '→ remaining:', after);

// report resulting hrefs
const hrefs = [...t.matchAll(/href="{{\s*'([^']*)'\s*\|/g)].map(m => m[1]);
console.log('liquid href args:', [...new Set(hrefs)].slice(0, 15));

// verify UTF-8 validity of the whole file
try { new TextDecoder('utf-8', { fatal: true }).decode(fs.readFileSync(p)); console.log('utf8: OK'); }
catch (e) { console.log('utf8: BROKEN'); }

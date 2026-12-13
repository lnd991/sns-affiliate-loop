const fs = require('fs');
const t = fs.readFileSync('docs/links/index.html', 'utf8').split(/\r?\n/);
t.forEach((l, i) => {
  const s = l.trim();
  if (s === '<style>' || s === '</style>' || s.includes('links-footer') || s === '</div>' || s === '</body>' || s === '</html>') {
    console.log((i + 1) + ': ' + s.slice(0, 80));
  }
});

const fs = require('fs');
const path = require('path');

const root = path.join(__dirname, '..', 'docs');
const OLD = "?v=20261214";
const NEW = "?v=20261216";
let changed = 0;

function walk(dir) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) { if (!['assets', '_site'].includes(e.name)) walk(p); continue; }
    if (!/\.(html|md)$/.test(e.name)) continue;
    const t = fs.readFileSync(p, 'utf8');
    if (t.includes(OLD)) { fs.writeFileSync(p, t.split(OLD).join(NEW)); changed++; }
  }
}
walk(root);
console.log(`bumped cache version in ${changed} files`);

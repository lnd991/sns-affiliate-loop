const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const root = path.join(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const files = fs.readdirSync(postsDir).filter(f => f.endsWith('.md'));
const refs = new Set();
for (const f of files) {
  const t = fs.readFileSync(path.join(postsDir, f), 'utf8');
  const m = t.match(/^image:\s*\/assets\/img\/([^\s]+\.svg)/m);
  if (m) refs.add(m[1]);
}

const tracked = new Set(execSync('git ls-files docs/assets/img', { cwd: root, encoding: 'utf8' }).split(/\r?\n/).map(l => l.replace('docs/assets/img/', '')).filter(Boolean));

const missing = [];
const toAdd = [];
for (const r of refs) {
  const p = path.join(root, 'docs', 'assets', 'img', r);
  if (!fs.existsSync(p)) { missing.push(r); continue; }
  if (!tracked.has(r)) toAdd.push('docs/assets/img/' + r);
}

console.log('referenced but missing on disk:', missing.length, missing.slice(0, 10));
console.log('exists but untracked:', toAdd.length);
fs.writeFileSync(path.join(root, 'outputs', 'svgs-to-add.txt'), toAdd.join('\n'));

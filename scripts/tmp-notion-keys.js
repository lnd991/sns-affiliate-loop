// Temporary helper: find ja permalinks for given translation_keys
const fs = require('fs');
const path = require('path');
const dir = path.join(__dirname, '..', 'docs', '_posts');
const keys = ['chair-mat-checklist','monitor-arm-checklist','wifi-optimization','pc-wrap-guide','desk-expense','video-editing-pc','home-office-desk-setup','monitor-arm','desk-setup'];
const files = fs.readdirSync(dir).filter(f => f.endsWith('.md'));
for (const f of files) {
  const t = fs.readFileSync(path.join(dir, f), 'utf8');
  const end = t.indexOf('---', 3);
  if (end === -1) continue;
  const fm = t.slice(0, end);
  const lang = (fm.match(/^lang:\s*(\S+)/m) || [])[1];
  if (lang && lang !== 'ja') continue;
  const tk = (fm.match(/^translation_key:\s*(\S+)/m) || [])[1];
  if (!tk) continue;
  const hit = keys.find(k => tk === k || tk.includes(k));
  if (!hit) continue;
  const perma = (fm.match(/^permalink:\s*(\S+)/m) || [])[1];
  const title = (fm.match(/^title:\s*"?(.*?)"?\s*$/m) || [])[1];
  console.log(tk + ' | ' + perma + ' | ' + title);
}

#!/usr/bin/env node
// Translation group checks for posts. No network, no dependencies.
// Every post sharing a translation_key must have a unique language and the
// group should contain the Japanese original.
// Usage: node scripts/check-translations.js

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');

function frontMatter(text) {
  const m = text.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!m) return {};
  const fm = {};
  for (const line of m[1].split(/\r?\n/)) {
    const kv = line.match(/^([A-Za-z_][\w-]*):\s*(.*)$/);
    if (kv) fm[kv[1]] = kv[2].trim().replace(/^"(.*)"$/, '$1');
  }
  return fm;
}

const posts = fs
  .readdirSync(postsDir)
  .filter((f) => f.endsWith('.md'))
  .map((f) => {
    const fm = frontMatter(fs.readFileSync(path.join(postsDir, f), 'utf8'));
    return { file: f, lang: fm.lang || 'ja', key: fm.translation_key || '' };
  });

const groups = {};
for (const p of posts) {
  if (!p.key) continue;
  (groups[p.key] = groups[p.key] || []).push(p);
}

const failures = [];
const notes = [];
for (const p of posts) {
  if (!p.key) failures.push(`${p.file}: missing translation_key`);
}
for (const [key, list] of Object.entries(groups)) {
  const langs = {};
  for (const p of list) {
    if (langs[p.lang]) {
      failures.push(`${key}: duplicate language ${p.lang} (${langs[p.lang]} and ${p.file})`);
    } else {
      langs[p.lang] = p.file;
    }
  }
  if (!langs.ja) {
    notes.push(`${key}: no Japanese original (${list.map((p) => p.lang).join(', ')})`);
  }
}

for (const n of notes) console.log(`note - ${n}`);
if (failures.length) {
  for (const f of failures) console.error(`error - ${f}`);
  process.exit(1);
}
console.log(`check-translations: ${Object.keys(groups).length} translation groups checked.`);

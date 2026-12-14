#!/usr/bin/env node
// Near-duplicate detection for published posts. No network, no dependencies.
//
// Each post is reduced to the set of its meaningful lines (hashed). Posts in
// the same language are compared by Jaccard similarity of those sets, with an
// inverted index so only posts that share lines are compared at all.
//
// Usage: node scripts/check-duplicates.js [--threshold 0.85] [--top 20]
// Exits 1 when a pair reaches the threshold, so CI catches copy-paste posts.

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');

const args = process.argv.slice(2);
function arg(name, fallback) {
  const i = args.indexOf(name);
  return i >= 0 && args[i + 1] !== undefined ? args[i + 1] : fallback;
}
const threshold = Number(arg('--threshold', '0.85'));
const top = Number(arg('--top', '20'));

function field(front, key) {
  const m = front.match(new RegExp(`^${key}:\\s*(.*)$`, 'm'));
  return m ? m[1].trim().replace(/^"(.*)"$/, '$1') : '';
}

// FNV-1a 32-bit: stable, fast and dependency free.
function hash(text) {
  let h = 0x811c9dc5;
  for (let i = 0; i < text.length; i++) {
    h ^= text.charCodeAt(i);
    h = Math.imul(h, 0x01000193);
  }
  return h >>> 0;
}

function normalize(line) {
  return line
    .replace(/!\[[^\]]*\]\([^)]*\)/g, ' ')
    .replace(/\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/https?:\/\/\S+/g, ' ')
    .replace(/[０-９Ａ-Ｚａ-ｚ]/g, (ch) => String.fromCharCode(ch.charCodeAt(0) - 0xfee0))
    .replace(/<[^>]*>/g, ' ')
    .toLowerCase()
    .replace(/[\s\p{P}\p{S}]+/gu, '');
}

const files = fs.readdirSync(postsDir).filter((name) => name.endsWith('.md')).sort();
const posts = [];

for (const name of files) {
  const text = fs.readFileSync(path.join(postsDir, name), 'utf8');
  const match = text.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?/);
  if (!match) continue;
  const front = match[1];
  const body = text.slice(match[0].length);
  const lang = field(front, 'lang') || 'ja';

  const lines = new Set();
  const normalized = [];
  for (const raw of body.split(/\r?\n/)) {
    if (/^\s*#/.test(raw)) continue; // headings are too generic to be evidence
    const norm = normalize(raw);
    if (norm.length < 14) continue; // ignore short boilerplate
    lines.add(hash(norm));
    normalized.push(norm);
  }
  if (lines.size > 0) {
    posts.push({ name, lang, lines, bodyHash: hash(normalized.join('\n')) });
  }
}

// Exact copies (same language, same normalized body) always fail.
const exact = new Map();
for (const post of posts) {
  const key = `${post.lang}:${post.bodyHash}`;
  if (!exact.has(key)) exact.set(key, []);
  exact.get(key).push(post.name);
}
const exactGroups = [...exact.values()].filter((group) => group.length > 1);
for (const group of exactGroups) {
  console.error(`[FAIL] exact duplicate: ${group.join(' <-> ')}`);
}

// Inverted index; very common lines carry no signal and would explode pairs.
const MAX_POSTING = 60;
const index = new Map();
posts.forEach((post, i) => {
  for (const h of post.lines) {
    let list = index.get(h);
    if (!list) index.set(h, (list = []));
    if (list.length < MAX_POSTING) list.push(i);
  }
});

const shared = new Map();
for (const list of index.values()) {
  if (list.length < 2) continue;
  for (let a = 0; a < list.length; a++) {
    for (let b = a + 1; b < list.length; b++) {
      const key = list[a] * posts.length + list[b];
      shared.set(key, (shared.get(key) || 0) + 1);
    }
  }
}

const pairs = [];
for (const [key, count] of shared) {
  if (count < 5) continue;
  const a = Math.floor(key / posts.length);
  const b = key % posts.length;
  if (posts[a].lang !== posts[b].lang) continue;
  const union = posts[a].lines.size + posts[b].lines.size - count;
  const jaccard = count / union;
  if (jaccard >= 0.5) pairs.push({ a, b, count, jaccard });
}
pairs.sort((x, y) => y.jaccard - x.jaccard);

const failing = pairs.filter((p) => p.jaccard >= threshold);
const shown = pairs.slice(0, top);
for (const p of shown) {
  const mark = p.jaccard >= threshold ? 'FAIL' : 'note';
  console.log(
    `[${mark}] ${p.jaccard.toFixed(2)} shared=${p.count} ${posts[p.a].name} <-> ${posts[p.b].name}`
  );
}

const byLang = {};
for (const post of posts) byLang[post.lang] = (byLang[post.lang] || 0) + 1;
const langSummary = Object.entries(byLang)
  .map(([lang, n]) => `${lang}=${n}`)
  .join(' ');

if (failing.length > 0 || exactGroups.length > 0) {
  console.error(
    `check-duplicates: ${exactGroups.length} exact duplicate group(s), ${failing.length} near-duplicate pair(s) at or above ${threshold} (${langSummary}).`
  );
  process.exit(1);
}
console.log(
  `check-duplicates: ${posts.length} posts checked (${langSummary}), no pair at or above ${threshold}.`
);

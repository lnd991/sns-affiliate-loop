#!/usr/bin/env node
// Internal-link proposals for orphan Japanese posts (Phase 1 follow-up of PROMOTION.md).
// For each ja post with zero inbound links from other posts, suggest up to 3
// source articles (same category preferred) whose title/description share
// character-bigram overlap with the orphan. Dirty (uncommitted) post files
// are excluded as sources so in-progress edits are never proposed for editing.
// This script only WRITES A PROPOSAL LIST; it never edits posts.
// Usage: node scripts/propose-internal-links.js [--per-orphan N]
// Output: outputs/link-proposals-<date>.md / .json

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const outDir = path.join(root, 'outputs');
const perOrphan = Number((process.argv.find((a) => a.startsWith('--per-orphan=')) || '').split('=')[1]) || 3;

function frontMatter(text) {
  const m = text.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!m) return { fm: {}, body: text };
  const fm = {};
  for (const line of m[1].split(/\r?\n/)) {
    const kv = line.match(/^([A-Za-z_][\w-]*):\s*(.*)$/);
    if (kv) fm[kv[1]] = kv[2].trim().replace(/^"(.*)"$/, '$1');
  }
  return { fm, body: text.slice(m[0].length) };
}

function normalizePath(raw) {
  let u = raw.trim().replace(/^https?:\/\/[^/]+/i, '');
  if (u.startsWith('/sns-affiliate-loop')) u = u.slice('/sns-affiliate-loop'.length);
  u = u.split(/[?#]/)[0];
  if (!u.startsWith('/')) u = '/' + u;
  return u.replace(/\/+$/, '') || '/';
}

function dirtyPosts() {
  try {
    const out = execSync('git status --porcelain=v1 -- docs/_posts', { cwd: root, encoding: 'utf8' });
    return new Set(out.split(/\r?\n/).filter(Boolean).map((l) => path.basename(l.slice(3).trim().replace(/^"|"$/g, ''))));
  } catch { return new Set(); }
}

const bigrams = (s) => {
  const t = (s || '').replace(/[\s　、。・「」『』（）()【】\[\]!！?？:：;；"'"]/g, '');
  const set = new Set();
  for (let i = 0; i < t.length - 1; i++) set.add(t.slice(i, i + 2));
  return set;
};
const jaccard = (a, b) => {
  if (!a.size || !b.size) return 0;
  let inter = 0;
  for (const x of a) if (b.has(x)) inter++;
  return inter / (a.size + b.size - inter);
};

// Load posts and compute inbound (post -> post) counts, mirroring audit-site.js.
const dirty = dirtyPosts();
const posts = [];
const byPermalink = new Map();
for (const file of fs.readdirSync(postsDir).filter((f) => f.endsWith('.md')).sort()) {
  const text = fs.readFileSync(path.join(postsDir, file), 'utf8');
  const { fm, body } = frontMatter(text);
  const dm = file.match(/^(\d{4}-\d{2}-\d{2})-(.+)\.md$/);
  const lang = fm.lang || 'ja';
  let permalink = fm.permalink || '';
  if (!permalink && dm) {
    const [y, mo, d] = dm[1].split('-');
    permalink = (lang === 'ja' ? '' : `/${lang}`) + `/${y}/${mo}/${d}/${fm.translation_key || dm[2]}/`;
  }
  const p = {
    file, lang, title: fm.title || '', description: fm.description || '',
    category: fm.category || '(none)', date: dm ? dm[1] : '',
    permalink: normalizePath(permalink), body, inbound: 0, outbound: new Set(),
    dirty: dirty.has(file),
  };
  p.titleGrams = bigrams(p.title);
  p.descGrams = bigrams(p.description);
  posts.push(p);
  byPermalink.set(p.permalink, p);
}
const STATIC_PREFIXES = ['/assets/', '/search', '/feed', '/sitemap', '/robots', '/404', '/admin', '/category', '/categories', '/tags', '/about', '/privacy', '/contact', '/guide'];
for (const p of posts) {
  for (const m of p.body.matchAll(/\]\(([^)\s]+)\)/g)) {
    const raw = m[1];
    if (/^(https?:)?\/\//i.test(raw) && !raw.includes('lnd991.github.io') && !raw.startsWith('/sns-affiliate-loop')) continue;
    const target = normalizePath(raw);
    if (STATIC_PREFIXES.some((pre) => target.startsWith(pre))) continue;
    const hit = byPermalink.get(target);
    if (hit && hit !== p) { p.outbound.add(hit.permalink); hit.inbound++; }
  }
}

const allLangs = process.argv.includes('--all-langs');
const jaPosts = posts.filter((p) => p.lang === 'ja');
const scopePosts = allLangs ? posts : jaPosts;
const orphans = scopePosts.filter((p) => p.inbound === 0);
const sources = scopePosts.filter((p) => !p.dirty);
const byLangCat = new Map();
const byLang = new Map();
for (const p of sources) {
  const key = `${p.lang}|${p.category}`;
  if (!byLangCat.has(key)) byLangCat.set(key, []);
  byLangCat.get(key).push(p);
  if (!byLang.has(p.lang)) byLang.set(p.lang, []);
  byLang.get(p.lang).push(p);
}
// Fallback hubs per language+category: most inbound first, then newest.
for (const list of byLangCat.values()) list.sort((a, b) => b.inbound - a.inbound || b.date.localeCompare(a.date));
for (const list of byLang.values()) list.sort((a, b) => b.inbound - a.inbound || b.date.localeCompare(a.date));

const hubCounts = new Map();
const proposals = [];
for (const orphan of orphans) {
  let pool = (byLangCat.get(`${orphan.lang}|${orphan.category}`) || []).filter((s) => s !== orphan && !s.outbound.has(orphan.permalink));
  if (!pool.length) pool = (byLang.get(orphan.lang) || []).filter((s) => s !== orphan && !s.outbound.has(orphan.permalink));
  const scored = pool.map((s) => ({
    source: s,
    score: 2 * jaccard(orphan.titleGrams, s.titleGrams) + jaccard(orphan.descGrams, s.descGrams),
  })).sort((a, b) => b.score - a.score || b.source.inbound - a.source.inbound || b.source.date.localeCompare(a.source.date));
  let picks = scored.filter((x) => x.score > 0).slice(0, perOrphan);
  const reason = picks.length ? 'keyword-overlap' : 'same-category-hub';
  if (!picks.length) picks = pool.slice(0, perOrphan).map((s) => ({ source: s, score: 0 }));
  if (picks.length < perOrphan) {
    for (const s of scored) {
      if (picks.length >= perOrphan) break;
      if (!picks.some((x) => x.source === s.source)) picks.push(s);
    }
  }
  for (const pk of picks) hubCounts.set(pk.source.permalink, (hubCounts.get(pk.source.permalink) || 0) + 1);
  proposals.push({
    orphan: orphan.permalink, title: orphan.title, category: orphan.category,
    reason,
    suggestions: picks.map((pk) => ({
      source: pk.source.permalink, sourceTitle: pk.source.title,
      sourceFile: pk.source.file, anchor: orphan.title, score: Number(pk.score.toFixed(3)),
    })),
  });
}

const orphanByCat = {};
const orphanByLang = {};
for (const o of orphans) {
  orphanByCat[o.category] = (orphanByCat[o.category] || 0) + 1;
  orphanByLang[o.lang] = (orphanByLang[o.lang] || 0) + 1;
}
const topHubs = [...hubCounts.entries()].sort((a, b) => b[1] - a[1]).slice(0, 20);

const date = new Date().toISOString().slice(0, 10);
fs.mkdirSync(outDir, { recursive: true });
const md = [
  `# Internal-link proposals — ${date}`,
  '',
  `- Orphans in scope (${allLangs ? 'all languages' : 'ja'}): ${orphans.length}`,
  `- Orphans by language: ${Object.entries(orphanByLang).sort().map(([k, v]) => `${k} ${v}`).join(', ')}`,
  `- Dirty post files excluded as sources: ${dirty.size}`,
  `- Suggestions per orphan: up to ${perOrphan}`,
  '',
  '## Orphans by category',
  ...Object.entries(orphanByCat).sort().map(([k, v]) => `- ${k}: ${v}`),
  '',
  '## Most useful source articles (hubs)',
  ...topHubs.map(([url, n]) => `- ${url} — suggested ${n} time(s)`),
  '',
  '## Proposals',
  '> Each entry: add a link FROM the source article TO the orphan, anchor text = orphan title.',
  '> Review each suggestion in context before editing; this list is advisory only.',
  '',
];
for (const pr of proposals) {
  md.push(`### ${pr.title || pr.orphan}`);
  md.push(`- orphan: ${pr.orphan} (category: ${pr.category}, reason: ${pr.reason})`);
  for (const s of pr.suggestions) md.push(`  - from ${s.source} (score ${s.score}) anchor: 「${s.anchor}」`);
  md.push('');
}
fs.writeFileSync(path.join(outDir, `link-proposals-${date}.md`), md.join('\n'));
fs.writeFileSync(path.join(outDir, `link-proposals-${date}.json`), JSON.stringify({ date, orphans: proposals.length, orphanByCat, orphanByLang, topHubs, proposals }, null, 2) + '\n');
console.log(`orphans(${allLangs ? 'all' : 'ja'}): ${orphans.length}, proposals written: outputs/link-proposals-${date}.md / .json`);
console.log('by language:', JSON.stringify(orphanByLang));
console.log('by category:', JSON.stringify(orphanByCat));
console.log('top hubs:', topHubs.slice(0, 5).map(([u, n]) => `${u} (${n})`).join('; '));

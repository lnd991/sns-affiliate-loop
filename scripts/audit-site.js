#!/usr/bin/env node
// Local crawl audit for Loop Blog (Phase 1 of PROMOTION.md). No network, no deps.
// Parses docs/_posts, builds the internal-link graph, and reports:
//   - orphan posts (no inbound links from other posts)
//   - broken internal links (target permalink not found)
//   - translation groups (missing ja / languages present vs published locales)
//   - language and category counts
// Usage: node scripts/audit-site.js [--top N]
// Output: console summary + outputs/crawl-audit-<date>.md / .json

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const SITE_HOST = 'lnd991.github.io';
const BASEURL = '/sns-affiliate-loop';
const topN = Number((process.argv.find((a) => a.startsWith('--top=')) || '').split('=')[1]) || 30;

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

function publishedLocales() {
  const p = path.join(root, 'docs', '_data', 'locales.yml');
  const text = fs.readFileSync(p, 'utf8');
  const out = [];
  for (const block of text.split(/\n-\s+code:/).slice(1)) {
    const code = block.split(/\r?\n/)[0].trim();
    if (/published:\s*true/.test(block) && code) out.push(code);
  }
  return out;
}

function normalizePath(raw) {
  let u = raw.trim();
  u = u.replace(/^https?:\/\/[^/]+/i, (m) => (m.includes(SITE_HOST) ? '' : m));
  if (u.startsWith(BASEURL)) u = u.slice(BASEURL.length);
  u = u.split(/[?#]/)[0];
  if (!u.startsWith('/')) u = '/' + u;
  return u.replace(/\/+$/, '') || '/';
}

const STATIC_PREFIXES = ['/assets/', '/search', '/feed', '/sitemap', '/robots', '/404', '/admin', '/en/search', '/category', '/categories', '/tags', '/about', '/privacy', '/contact', '/guide'];

const files = fs.readdirSync(postsDir).filter((f) => f.endsWith('.md')).sort();
const posts = [];
const byPermalink = new Map();
for (const file of files) {
  const text = fs.readFileSync(path.join(postsDir, file), 'utf8');
  const { fm, body } = frontMatter(text);
  const dateMatch = file.match(/^(\d{4}-\d{2}-\d{2})-(.+)\.md$/);
  const slug = dateMatch ? dateMatch[2] : file.replace(/\.md$/, '');
  const lang = fm.lang || 'ja';
  let permalink = fm.permalink || '';
  if (!permalink && dateMatch) {
    const [y, mo, d] = dateMatch[1].split('-');
    // translation_key is the language-neutral slug base (e.g. iteration-074-video-edit-pc);
    // filename slugs may carry a language suffix, so never derive from them blindly.
    const base = fm.translation_key || slug;
    permalink = (lang === 'ja' ? '' : `/${lang}`) + `/${y}/${mo}/${d}/${base}/`;
  }
  const p = {
    file, slug, lang,
    title: fm.title || '',
    category: fm.category || '(none)',
    key: fm.translation_key || '',
    permalink: normalizePath(permalink),
    body,
    inbound: 0,
    outbound: [],
  };
  posts.push(p);
  byPermalink.set(p.permalink, p);
}

// Link graph (post -> post).
const broken = [];
for (const p of posts) {
  const links = [...p.body.matchAll(/\]\(([^)\s]+)\)/g)].map((m) => m[1]).filter((u) => !/^(https?:)?\/\//i.test(u) || u.includes(SITE_HOST) || u.startsWith(BASEURL));
  for (const raw of links) {
    const target = normalizePath(raw);
    if (STATIC_PREFIXES.some((pre) => target.startsWith(pre))) continue;
    const hit = byPermalink.get(target);
    if (hit) {
      if (hit !== p) { p.outbound.push(hit.permalink); hit.inbound++; }
    } else if (target !== '/') {
      broken.push({ from: p.file, target });
    }
  }
}

const bodyOnlyOrphans = posts.filter((p) => p.inbound === 0);

// Layout related nav (post.html): each page shows 3 same-language posts starting
// after the current one (cyclic; site.posts order is newest first), same category first.
const langGroups = new Map();
for (const p of posts) {
  if (!langGroups.has(p.lang)) langGroups.set(p.lang, []);
  langGroups.get(p.lang).push(p);
}
for (const group of langGroups.values()) {
  const ordered = [...group].reverse();
  ordered.forEach((p, idx) => {
    const rotated = [];
    for (let k = 1; k < ordered.length; k++) rotated.push(ordered[(idx + k) % ordered.length]);
    const sameCat = rotated.filter((q) => q.category === p.category);
    const otherCat = rotated.filter((q) => q.category !== p.category);
    for (const r of sameCat.concat(otherCat).slice(0, 3)) r.layoutInbound = (r.layoutInbound || 0) + 1;
  });
}
const orphans = posts.filter((p) => p.inbound + (p.layoutInbound || 0) === 0);
const jaOrphans = orphans.filter((p) => p.lang === 'ja');
const orphansByLang = {};
for (const p of orphans) orphansByLang[p.lang] = (orphansByLang[p.lang] || 0) + 1;

// Translation groups.
const groups = new Map();
for (const p of posts) {
  if (!p.key) continue;
  if (!groups.has(p.key)) groups.set(p.key, new Map());
  groups.get(p.key).set(p.lang, p.file);
}
const locales = publishedLocales();
const groupStats = { total: groups.size, missingJa: [], incomplete: [] };
for (const [key, langs] of groups) {
  if (!langs.has('ja')) groupStats.missingJa.push(key);
  const missing = locales.filter((l) => !langs.has(l));
  if (missing.length) groupStats.incomplete.push({ key, missing });
}

// Counts.
const byLang = {}, byCategory = {};
for (const p of posts) {
  byLang[p.lang] = (byLang[p.lang] || 0) + 1;
  if (p.lang === 'ja') byCategory[p.category] = (byCategory[p.category] || 0) + 1;
}

const date = new Date().toISOString().slice(0, 10);
const outDir = path.join(root, 'outputs');
fs.mkdirSync(outDir, { recursive: true });

const md = [];
md.push(`# Crawl audit — ${date}`);
md.push('');
md.push(`- Posts parsed: ${posts.length} (ja: ${byLang.ja || 0})`);
md.push(`- Published locales: ${locales.join(', ')}`);
md.push(`- Translation groups: ${groupStats.total} (missing ja: ${groupStats.missingJa.length}, incomplete translations: ${groupStats.incomplete.length})`);
md.push(`- Orphan posts (no inbound post links): ${orphans.length} (ja: ${jaOrphans.length}) — body links only: ${bodyOnlyOrphans.length}`);
md.push(`- Orphans by language: ${Object.entries(orphansByLang).sort().map(([k, v]) => `${k} ${v}`).join(', ')}`);
md.push(`- Broken internal links: ${broken.length}`);
md.push('');
md.push('## Language counts');
for (const [k, v] of Object.entries(byLang).sort()) md.push(`- ${k}: ${v}`);
md.push('');
md.push('## Category counts (ja only)');
for (const [k, v] of Object.entries(byCategory).sort()) md.push(`- ${k}: ${v}`);
md.push('');
md.push(`## Japanese orphans (top ${topN})`);
for (const p of jaOrphans.slice(0, topN)) md.push(`- ${p.permalink} (${p.category})`);
md.push('');
md.push(`## Broken internal links (top ${topN})`);
for (const b of broken.slice(0, topN)) md.push(`- from ${b.from} -> ${b.target}`);
md.push('');
md.push(`## Incomplete translation groups (top ${topN})`);
for (const g of groupStats.incomplete.slice(0, topN)) md.push(`- ${g.key}: missing ${g.missing.join(', ')}`);
fs.writeFileSync(path.join(outDir, `crawl-audit-${date}.md`), md.join('\n') + '\n');

const json = {
  date, totalPosts: posts.length, byLang, byCategoryJa: byCategory,
  locales, translationGroups: groupStats.total,
  missingJaGroups: groupStats.missingJa,
  incompleteGroups: groupStats.incomplete,
  orphansTotal: orphans.length, orphansBodyOnly: bodyOnlyOrphans.length, orphansJa: jaOrphans.map((p) => p.permalink),
  orphansByLang, orphansAll: orphans.map((p) => p.permalink),
  brokenLinks: broken,
};
fs.writeFileSync(path.join(outDir, `crawl-audit-${date}.json`), JSON.stringify(json, null, 2) + '\n');

console.log(`posts: ${posts.length} (ja: ${byLang.ja || 0})`);
console.log(`locales: ${locales.length} langs, groups: ${groupStats.total}, missingJa: ${groupStats.missingJa.length}, incomplete: ${groupStats.incomplete.length}`);
console.log(`orphans: ${orphans.length} (ja ${jaOrphans.length}, body-only ${bodyOnlyOrphans.length}), broken internal links: ${broken.length}`);
console.log(`written: outputs/crawl-audit-${date}.md / .json`);
if (process.argv.includes('--ci') && (orphans.length > 0 || broken.length > 0)) {
  console.error(`audit --ci: FAIL orphans=${orphans.length} brokenLinks=${broken.length} (see outputs/crawl-audit-${date}.md)`);
  process.exit(1);
}

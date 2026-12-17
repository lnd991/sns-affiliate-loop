#!/usr/bin/env node
'use strict';

// Build the priority URL list for Google Search Console "Request indexing".
// Read-only: it reads posts, the SNS queue/log and the published sitemap,
// then writes CSV/JSON into seo-index-prep/. It never posts anywhere.

const fs = require('fs');
const path = require('path');

const repoRoot = path.resolve(__dirname, '..');
const outDir = __dirname;
const BASE = 'https://lnd991.github.io/sns-affiliate-loop';
const LANG_SUFFIXES = ['-am', '-ar', '-bn', '-de', '-en', '-es', '-fr', '-hi', '-id', '-it', '-ko', '-pt-br', '-ru', '-tr', '-ur', '-zh', '-zh-cn'];

function jaSlug(file) {
  const stem = file.replace(/\.md$/i, '').replace(/^\d{4}-\d{2}-\d{2}-/, '');
  if (LANG_SUFFIXES.some((s) => stem.endsWith(s))) return null;
  return stem;
}

function esc(v) {
  const s = String(v == null ? '' : v);
  return /[",\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
}

// 1. Read published sitemap (already validated) for URL -> date lookup.
function readSitemap() {
  const file = path.join(outDir, 'sitemap.xml');
  const xml = fs.readFileSync(file, 'utf8');
  const map = new Map();
  const re = /<loc>([^<]+)<\/loc>(?:\s*<lastmod>([^<]+)<\/lastmod>)?/g;
  let m;
  while ((m = re.exec(xml)) !== null) map.set(m[1], m[2] || '');
  return map;
}

// 2. Read Japanese posts from source (affiliate flag + advertiser + category).
function readPosts() {
  const dir = path.join(repoRoot, 'docs', '_posts');
  const posts = new Map();
  for (const file of fs.readdirSync(dir).filter((f) => f.endsWith('.md'))) {
    const slug = jaSlug(file);
    if (!slug) continue;
    const head = fs.readFileSync(path.join(dir, file), 'utf8').split(/\r?\n/).slice(0, 60).join('\n');
    const date = (file.match(/^(\d{4}-\d{2}-\d{2})-/) || [])[1] || '';
    const category = ((head.match(/^category:\s*"?([^"\n]+)"?\s*$/m) || [])[1] || '').trim();
    const affiliate = /^affiliate:\s*true\b/m.test(head);
    const advertiser = ((head.match(/^affiliate_advertiser:\s*"?([^"\n]+)"?\s*$/m) || [])[1] || '').trim();
    posts.set(slug, { slug, date, category, affiliate, advertiser });
  }
  return posts;
}

// 3. SNS: posted articles first, then queued (planned) ones, in queue order.
function snsArticles() {
  const order = [];
  const seen = new Set();
  const push = (slug, note) => { if (slug && !seen.has(slug)) { seen.add(slug); order.push({ slug, note }); } };

  const logPath = path.join(repoRoot, 'sns-ops', 'log', 'post-log.csv');
  if (fs.existsSync(logPath)) {
    const lines = fs.readFileSync(logPath, 'utf8').trim().split(/\r?\n/).slice(1);
    for (const line of lines) {
      const cells = line.split(/,(?=(?:[^"]*"[^"]*")*[^"]*$)/);
      if (cells[5] && cells[10] === 'posted') push(cells[5].trim(), 'SNS posted');
    }
  }

  const queuePath = path.join(repoRoot, 'sns-ops', 'queue', '3day-dryrun.json');
  if (fs.existsSync(queuePath)) {
    const queue = JSON.parse(fs.readFileSync(queuePath, 'utf8'));
    for (const entry of queue.entries || []) push(entry.articleSlug, 'SNS scheduled');
  }

  // Loop trial shorts are Japanese-intent but their reference articles are
  // checklist-style; they are not queued, so do not add them here.
  return order;
}

const sitemap = readSitemap();
const posts = readPosts();
const sns = snsArticles();

const rows = [];
const excluded = [];
const added = new Set();
function add(level, group, url, note) {
  if (added.has(url)) return;
  added.add(url);
  rows.push({ level, group, url, note: note || '' });
}
function addIfPublished(level, group, url, note) {
  if (!url) return false;
  if (!sitemap.has(url)) {
    excluded.push({ group, url, reason: 'not in published sitemap (possibly unintentional noindex / locale variant)' });
    return false;
  }
  add(level, group, url, note);
  return true;
}
function articleUrl(slug) {
  const post = posts.get(slug);
  if (!post || !post.date) return null;
  return `${BASE}/${post.date.replace(/-/g, '/')}/${slug}/`;
}
function published(url) {
  return url && sitemap.has(url);
}

// Priority 1: top page
add(1, 'top', `${BASE}/`, 'Top page');

// Priority 2: guide pages (Japanese). Intentionally noindexed pages
// (privacy.html / terms.html have sitemap:false) are excluded automatically.
for (const p of ['guide.html', 'start.html', 'tools.html', 'qa.html', 'open-business.html', 'about.html', 'privacy.html', 'terms.html', 'glossary.html']) {
  addIfPublished(2, 'guide', `${BASE}/${p}`, 'Japanese guide page');
}

// Priority 3: category entry points (6 categories)
for (const c of ['desk', 'device', 'network', 'learn', 'business', 'ai']) {
  add(3, 'category', `${BASE}/categories/${c}/`, `Category: ${c}`);
}

// Priority 4: SNS posted / scheduled articles
for (const item of sns) {
  const url = articleUrl(item.slug);
  if (!url) {
    rows.push({ level: 4, group: 'sns', url: `(missing post: ${item.slug})`, note: item.note, problem: true });
  } else {
    addIfPublished(4, 'sns', url, item.note);
  }
}

// Priority 5: purchase / subscription intent articles (Japanese, has A8 advertiser),
// newest first. Exclude anything already added above.
// Capped at the newest 120 candidates so the manual list stays actionable
// (about two weeks at 10/day); raise PURCHASE_CAP to regenerate a longer list.
const PURCHASE_CAP = 120;
const intentArticles = [...posts.values()]
  .filter((p) => p.affiliate && p.advertiser)
  .sort((a, b) => b.date.localeCompare(a.date) || a.slug.localeCompare(b.slug))
  .slice(0, PURCHASE_CAP);
for (const p of intentArticles) {
  addIfPublished(5, 'purchase-intent', `${BASE}/${p.date.replace(/-/g, '/')}/${p.slug}/`, `A8: ${p.advertiser}${p.category ? ' / ' + p.category : ''}`);
}

// Keep the four buckets in the requested order and renumber per-day (10/day).
const ordered = rows
  .filter((r) => !r.problem)
  .sort((a, b) => a.level - b.level);

const withDay = ordered.map((r, i) => ({ ...r, day: Math.floor(i / 10) + 1, seq: i + 1 }));
const problems = rows.filter((r) => r.problem);

// not-in-sitemap check (should be none for published URLs)
const notInSitemap = withDay.filter((r) => !published(r.url));

const csv = [
  'day,seq,level,group,url,note',
  ...withDay.map((r) => [r.day, r.seq, r.level, r.group, r.url, r.note].map(esc).join(','))
].join('\n') + '\n';

fs.writeFileSync(path.join(outDir, 'priority-request-list.csv'), csv, 'utf8');
fs.writeFileSync(path.join(outDir, 'priority-request-list.json'), JSON.stringify({
  generated_from: 'published sitemap + docs/_posts + sns-ops queue/log',
  total: withDay.length,
  days: Math.ceil(withDay.length / 10),
  perDay: 10,
  purchaseIntentCap: 120,
  countsByGroup: withDay.reduce((acc, r) => { acc[r.group] = (acc[r.group] || 0) + 1; return acc; }, {}),
  problems,
  excluded,
  notInSitemap: notInSitemap.map((r) => r.url),
  rows: withDay
}, null, 2), 'utf8');

console.log(`total=${withDay.length} days=${Math.ceil(withDay.length / 10)} perDay=10`);
console.log('by group:', withDay.reduce((acc, r) => { acc[r.group] = (acc[r.group] || 0) + 1; return acc; }, {}));
console.log('problems:', problems.length, 'not-in-sitemap:', notInSitemap.length);
for (const r of withDay.slice(0, 12)) console.log(` day${r.day} #${r.seq} [${r.group}] ${r.url}`);

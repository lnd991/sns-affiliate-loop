#!/usr/bin/env node
// Source-change monitor for Loop Blog (Phase 3 of PROMOTION.md).
// Extracts external URLs cited in docs/_posts, fetches them politely
// (sequential, descriptive User-Agent, delay) and diffs against a state
// file so spec/price/source-page changes become article-update tasks.
// Hashing is text-normalized (v2): visible text is extracted (tags and
// script/style/svg removed), entities decoded, dates and long token-like
// strings dropped, whitespace collapsed. This avoids false positives from
// dynamic HTML (CSRF tokens, timestamps, recommendations). Records with
// hashVersion < 2 are treated as first-seen (baseline reset).
// Excludes affiliate hosts and this site itself.
// Usage:
//   node scripts/monitor-sources.js [--limit N] [--delay-ms N] [--state PATH]
// Output: outputs/source-monitor-<date>.md, state outputs/source-monitor-state.json

const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const outDir = path.join(root, 'outputs');
const args = process.argv.slice(2);
const opt = (name, def) => {
  const hit = args.find((a) => a.startsWith(`--${name}=`));
  return hit ? hit.split('=')[1] : def;
};
const limit = Number(opt('limit', 0)) || 0;
const delayMs = Number(opt('delay-ms', 800)) || 800;
const statePath = path.join(outDir, opt('state', 'source-monitor-state.json'));

const SKIP_HOST = /(^|\.)(amazon\.|amazon\.co\.|rakuten\.|a8\.net|adtouch\.|valuecommerce\.|interspace|lastclick|moshimo|hb\.afl\.rakuten)/i;
function isTrackable(u) {
  try {
    const url = new URL(u);
    if (!/^https?:$/.test(url.protocol)) return false;
    if (url.hostname.includes('lnd991.github.io')) return false;
    if (SKIP_HOST.test(url.hostname)) return false;
    return true;
  } catch { return false; }
}

function collectUrls() {
  const urls = new Map(); // url -> Set(permalink-ish file)
  for (const f of fs.readdirSync(postsDir).filter((x) => x.endsWith('.md'))) {
    const text = fs.readFileSync(path.join(postsDir, f), 'utf8');
    for (const m of text.matchAll(/\]\((https?:\/\/[^)\s]+)\)/g)) {
      const u = m[1].replace(/\\$/, '');
      if (!isTrackable(u)) continue;
      if (!urls.has(u)) urls.set(u, new Set());
      urls.get(u).add(f);
    }
  }
  return urls;
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

function decodeEntities(s) {
  return s
    .replace(/&#x([0-9a-f]+);/gi, (_, h) => String.fromCodePoint(parseInt(h, 16)))
    .replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(Number(n)))
    .replace(/&nbsp;/gi, ' ')
    .replace(/&amp;/gi, '&')
    .replace(/&lt;/gi, '<')
    .replace(/&gt;/gi, '>')
    .replace(/&quot;/gi, '"')
    .replace(/&#39;|&apos;/gi, "'")
    .replace(/&[a-z]+;/gi, ' ');
}

function normalizeText(raw, isHtml) {
  let t = raw;
  if (isHtml) {
    t = t
      .replace(/<!--[\s\S]*?-->/g, ' ')
      .replace(/<(script|style|noscript|svg)[\s\S]*?<\/\1>/gi, ' ')
      .replace(/<[^>]+>/g, ' ');
  }
  t = decodeEntities(t)
    // Drop absolute dates (volatile "last updated" stamps) in common formats.
    .replace(/\d{4}[-/]\d{1,2}[-/]\d{1,2}/g, ' ')
    .replace(/\d{4}年\d{1,2}月\d{1,2}日/g, ' ')
    .replace(/\b(january|february|march|april|may|june|july|august|september|october|november|december)\s+\d{1,2},?\s+\d{4}\b/gi, ' ')
    // Drop long token-like strings (session/CSRF ids, hashes).
    .replace(/\b[0-9a-z+/=_-]{32,}\b/gi, 'TOKEN')
    .toLowerCase();
  return t.replace(/\s+/g, ' ').trim();
}

async function fetchOne(url) {
  const ctl = new AbortController();
  const timer = setTimeout(() => ctl.abort(), 15000);
  try {
    const res = await fetch(url, {
      redirect: 'follow',
      signal: ctl.signal,
      headers: { 'User-Agent': 'LoopBlogSourceMonitor/1.0 (+https://lnd991.github.io/sns-affiliate-loop/)', Accept: 'text/html,*/*;q=0.8' },
    });
    const buf = Buffer.from(await res.arrayBuffer());
    const contentType = res.headers.get('content-type') || '';
    const raw = buf.toString('utf8');
    const isHtml = /html/i.test(contentType) || raw.trimStart().startsWith('<');
    const text = normalizeText(raw.slice(0, 2000000), isHtml);
    const hash = crypto.createHash('sha256').update(text.slice(0, 500000)).digest('hex').slice(0, 16);
    return { status: res.status, finalUrl: res.url, contentType, bytes: buf.length, textBytes: Buffer.byteLength(text), hash, hashVersion: 2 };
  } finally { clearTimeout(timer); }
}

async function main() {
  fs.mkdirSync(outDir, { recursive: true });
  const urls = collectUrls();
  let entries = [...urls.entries()];
  const total = entries.length;
  if (limit > 0) entries = entries.slice(0, limit);

  let state = {};
  try { state = JSON.parse(fs.readFileSync(statePath, 'utf8')); } catch { state = {}; }

  const results = { new: [], changed: [], unchanged: [], error: [] };
  const checkedAt = new Date().toISOString();
  for (const [url, files] of entries) {
    try {
      const cur = await fetchOne(url);
      const prev = state[url];
      const rec = { ...cur, checkedAt, citedIn: [...files].slice(0, 3) };
      if (!prev || prev.hashVersion !== 2) results.new.push(url);
      else if (prev.hash !== cur.hash || prev.status !== cur.status) results.changed.push(url);
      else results.unchanged.push(url);
      state[url] = rec;
    } catch (e) {
      results.error.push(`${url} (${e.name === 'AbortError' ? 'timeout' : e.message})`);
      if (!state[url]) state[url] = { error: String(e.message || e.name), checkedAt, citedIn: [...files].slice(0, 3) };
    }
    await sleep(delayMs);
  }

  fs.writeFileSync(statePath, JSON.stringify(state, null, 2) + '\n');
  const date = checkedAt.slice(0, 10);
  const md = [
    `# Source monitor — ${date}`,
    '',
    `- Tracked URLs: ${total} (checked this run: ${entries.length})`,
    `- New: ${results.new.length} / Changed: ${results.changed.length} / Unchanged: ${results.unchanged.length} / Errors: ${results.error.length}`,
    '',
    '## Changed',
    ...results.changed.map((u) => `- ${u}`),
    '',
    '## Errors',
    ...results.error.map((u) => `- ${u}`),
    '',
    '## New (first seen)',
    ...results.new.slice(0, 50).map((u) => `- ${u}`),
    '',
  ];
  const reportName = `source-monitor-${date}${limit > 0 ? `-limit${limit}` : ''}.md`;
  fs.writeFileSync(path.join(outDir, reportName), md.join('\n'));
  console.log(`tracked: ${total}, checked: ${entries.length}, new: ${results.new.length}, changed: ${results.changed.length}, unchanged: ${results.unchanged.length}, errors: ${results.error.length}`);
  console.log(`written: outputs/${reportName}, state: ${path.relative(root, statePath)}`);
}

main().catch((e) => { console.error(e.message); process.exit(1); });

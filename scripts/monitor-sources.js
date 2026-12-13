#!/usr/bin/env node
// Source-change monitor for Loop Blog (Phase 3 of PROMOTION.md).
// Extracts external URLs cited in docs/_posts, fetches them politely
// (sequential, descriptive User-Agent, delay) and diffs against a state
// file so spec/price/source-page changes become article-update tasks.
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
    const hash = crypto.createHash('sha256').update(buf.subarray(0, 200000)).digest('hex').slice(0, 16);
    return { status: res.status, finalUrl: res.url, contentType: res.headers.get('content-type') || '', bytes: buf.length, hash };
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
      if (!prev) results.new.push(url);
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
  fs.writeFileSync(path.join(outDir, `source-monitor-${date}.md`), md.join('\n'));
  console.log(`tracked: ${total}, checked: ${entries.length}, new: ${results.new.length}, changed: ${results.changed.length}, unchanged: ${results.unchanged.length}, errors: ${results.error.length}`);
  console.log(`written: outputs/source-monitor-${date}.md, state: ${path.relative(root, statePath)}`);
}

main().catch((e) => { console.error(e.message); process.exit(1); });

#!/usr/bin/env node
'use strict';

// Mechanical check of every URL in priority-request-list.json:
// HTTP status, canonical self-reference, noindex (meta robots / header),
// and presence in the published sitemap.
// Read-only. Writes check-results.csv next to this script.

const fs = require('fs');
const path = require('path');

const outDir = __dirname;
const list = JSON.parse(fs.readFileSync(path.join(outDir, 'priority-request-list.json'), 'utf8'));
const rows = list.rows;

const sitemapXml = fs.readFileSync(path.join(outDir, 'sitemap.xml'), 'utf8');
const inSitemap = new Set([...sitemapXml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]));

const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36 loopblog-index-check';

function esc(v) {
  const s = String(v == null ? '' : v);
  return /[",\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
}

function norm(u) {
  if (!u) return '';
  try {
    const parsed = new URL(u);
    return parsed.href;
  } catch {
    return String(u).trim();
  }
}

async function check(row) {
  const result = {
    day: row.day, seq: row.seq, group: row.group, url: row.url,
    http_status: '', canonical: '', canonical_self: '', robots_meta: '',
    x_robots_tag: '', noindex: '', in_sitemap: inSitemap.has(row.url) ? 'yes' : 'no',
    problems: '', _error: ''
  };
  try {
    const res = await fetch(row.url, {
      headers: { 'User-Agent': UA },
      redirect: 'follow',
      signal: AbortSignal.timeout(20000)
    });
    result.http_status = res.status;
    const xrob = res.headers.get('x-robots-tag') || '';
    result.x_robots_tag = xrob;
    const html = res.status === 200 ? await res.text() : '';

    const canonMatch = html.match(/<link[^>]*rel=["']canonical["'][^>]*href=["']([^"']+)["']/i)
      || html.match(/<link[^>]*href=["']([^"']+)["'][^>]*rel=["']canonical["']/i);
    result.canonical = canonMatch ? canonMatch[1].trim() : '';
    result.canonical_self = result.canonical && norm(result.canonical) === norm(row.url) ? 'yes' : 'no';

    const metaMatch = html.match(/<meta[^>]*name=["']robots["'][^>]*content=["']([^"']+)["']/i)
      || html.match(/<meta[^>]*content=["']([^"']+)["'][^>]*name=["']robots["']/i);
    result.robots_meta = metaMatch ? metaMatch[1].trim() : '';

    const hasNoindex = /noindex/i.test(result.robots_meta) || /noindex/i.test(xrob);
    result.noindex = hasNoindex ? 'yes' : 'no';

    const problems = [];
    if (res.status !== 200) problems.push(`HTTP ${res.status}`);
    if (!result.canonical) problems.push('canonical missing');
    else if (result.canonical_self !== 'yes') problems.push(`canonical != self (${result.canonical})`);
    if (hasNoindex) problems.push('noindex');
    result.problems = problems.join('; ');
  } catch (error) {
    result._error = String(error && error.message || error);
    result.problems = `fetch error: ${result._error}`;
  }
  return result;
}

async function main() {
  const results = [];
  const CONCURRENCY = 8;
  let idx = 0;
  async function worker() {
    while (idx < rows.length) {
      const row = rows[idx++];
      results.push(await check(row));
    }
  }
  await Promise.all(Array.from({ length: CONCURRENCY }, worker));
  results.sort((a, b) => a.seq - b.seq);

  const header = ['day', 'seq', 'group', 'url', 'http_status', 'canonical', 'canonical_self', 'robots_meta', 'x_robots_tag', 'noindex', 'in_sitemap', 'problems'];
  const csv = [header.join(','), ...results.map((r) => header.map((h) => esc(r[h])).join(','))].join('\n') + '\n';
  fs.writeFileSync(path.join(outDir, 'check-results.csv'), csv, 'utf8');

  const withProblems = results.filter((r) => r.problems);
  const notInSitemap = results.filter((r) => r.in_sitemap === 'no');
  console.log(`checked=${results.length} ok=${results.length - withProblems.length} problems=${withProblems.length} not_in_sitemap=${notInSitemap.length}`);
  for (const r of withProblems) console.log(` PROBLEM day${r.day} #${r.seq} [${r.group}] ${r.url} :: ${r.problems}`);
  for (const r of notInSitemap) console.log(` NOT-IN-SITEMAP day${r.day} #${r.seq} [${r.group}] ${r.url}`);
  if (!withProblems.length) console.log('no problems');
}

main().catch((error) => { console.error(error); process.exit(1); });

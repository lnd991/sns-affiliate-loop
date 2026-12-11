#!/usr/bin/env node
// Submit every URL in the published sitemap to IndexNow
// (Bing, Yandex, Naver, Seznam and other participating engines).
// The key file lives in the GitHub Pages user-site repo:
// https://lnd991.github.io/<KEY>.txt
// Usage: node scripts/indexnow.js [--dry-run]

const SITEMAP = 'https://lnd991.github.io/sns-affiliate-loop/sitemap.xml';
const HOST = 'lnd991.github.io';
const KEY = '9f3a6c2e8b1d4f7a0c5e9b2d6f8a1c3e';
const KEY_LOCATION = `https://${HOST}/${KEY}.txt`;
const ENDPOINT = 'https://api.indexnow.org/indexnow';
const MAX_PER_REQUEST = 10000;

async function main() {
  const dryRun = process.argv.includes('--dry-run');
  const res = await fetch(SITEMAP);
  if (!res.ok) throw new Error(`sitemap fetch failed: ${res.status}`);
  const xml = await res.text();
  const urls = [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1].trim());
  if (!urls.length) throw new Error('no URLs found in sitemap');
  const unique = [...new Set(urls)];
  console.log(`IndexNow: ${unique.length} URLs from ${SITEMAP}${dryRun ? ' (dry run)' : ''}`);
  if (dryRun) return;
  for (let i = 0; i < unique.length; i += MAX_PER_REQUEST) {
    const urlList = unique.slice(i, i + MAX_PER_REQUEST);
    const body = { host: HOST, key: KEY, keyLocation: KEY_LOCATION, urlList };
    const r = await fetch(ENDPOINT, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json; charset=utf-8' },
      body: JSON.stringify(body),
    });
    console.log(`batch ${i / MAX_PER_REQUEST + 1}: ${r.status} ${r.statusText} (${urlList.length} URLs)`);
    if (!r.ok && r.status !== 202) throw new Error(`IndexNow submission failed: ${r.status}`);
  }
}

main().catch((e) => {
  console.error(e.message);
  process.exit(1);
});

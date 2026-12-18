#!/usr/bin/env node
// Verifies all *-ha.md posts: encoding, front matter, references, affiliate links, links.
const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const adsPath = path.join(root, 'ADS.md');

const failures = [];
const notes = [];

const approved = new Set(
  fs.existsSync(adsPath)
    ? fs.readFileSync(adsPath, 'utf8').match(/https:\/\/[^\s`"')<>]+/g) || []
    : []
);

const mojibakeRe = /[\uFFFD\uE000-\uF8FF\u2001\u2181]|ÁE|é[\uFF61-\uFF9F]|ﾂ[ｫｻｰ]/u;
const disclosureRe = /tallace|haɗin gwiwa/i;
const checkedDateRe = /ranar tabbatarwa:\s*\d{4}-\d{2}-\d{2}/i;

const files = fs.readdirSync(postsDir).filter((f) => f.endsWith('-ha.md')).sort();

// valid post urls
const validPostUrls = new Set();
for (const name of fs.readdirSync(postsDir).filter((f) => f.endsWith('.md'))) {
  const pre = fs.readFileSync(path.join(postsDir, name), 'utf8');
  const m = pre.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!m) continue;
  const fm = m[1];
  const f = (k) => {
    const mm = fm.match(new RegExp(`^${k}:\\s*(.*)$`, 'm'));
    return mm ? mm[1].trim().replace(/^"(.*)"$/, '$1') : '';
  };
  const lang = f('lang') || 'ja';
  let url = f('permalink');
  if (!url) {
    const ds = name.match(/^(\d{4})-(\d{2})-(\d{2})-(.+)\.md$/);
    if (ds) url = `/${lang.toLowerCase()}/${ds[1]}/${ds[2]}/${ds[3]}/${ds[4]}/`;
  }
  if (url) validPostUrls.add(url.replace(/\/?$/, '/'));
}

for (const name of files) {
  const text = fs.readFileSync(path.join(postsDir, name), 'utf8');
  const label = name;

  if (text.charCodeAt(0) === 0xfeff) failures.push(`${label}: has BOM`);
  if (text.includes('\r')) failures.push(`${label}: has CR (not LF only)`);
  if (mojibakeRe.test(text)) failures.push(`${label}: mojibake residue`);
  if (/\b(TODO|TBD)\b/.test(text) || /プレースホルダー|placeholder/i.test(text))
    failures.push(`${label}: unresolved placeholder`);

  const m = text.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?/);
  if (!m) {
    failures.push(`${label}: missing YAML front matter`);
    continue;
  }
  const front = m[1];
  const body = text.slice(m[0].length);
  const field = (k) => {
    const mm = front.match(new RegExp(`^${k}:\\s*(.*)$`, 'm'));
    return mm ? mm[1].trim().replace(/^"(.*)"$/, '$1') : '';
  };

  if (field('lang') !== 'ha') failures.push(`${label}: lang is not "ha"`);
  const permalink = field('permalink');
  if (!/^\/ha\/\d{4}\/\d{2}\/\d{2}\/[a-z0-9-]+\/$/.test(permalink))
    failures.push(`${label}: permalink is not /ha/YYYY/MM/DD/slug/: ${permalink}`);
  if (!field('date')) failures.push(`${label}: missing date`);
  if (!field('translation_key')) failures.push(`${label}: missing translation_key`);

  const affiliateLink = field('affiliate_link');
  if (affiliateLink) {
    if (!approved.has(affiliateLink))
      failures.push(`${label}: affiliate_link is not recorded in ADS.md: ${affiliateLink}`);
    if (!disclosureRe.test(body))
      failures.push(`${label}: affiliate_link without an in-article ad disclosure`);
  }

  if (/\]\(\/(?!sns-affiliate-loop\/)(?!assets\/)/.test(body))
    failures.push(`${label}: internal link without baseurl prefix`);

  const refHeading = '## Manazarta';
  const refStart = body.indexOf(refHeading);
  if (refStart < 0) {
    failures.push(`${label}: missing "${refHeading}" section`);
    continue;
  }
  const refEnd = body.indexOf('\n## ', refStart + 1);
  const refSection = body.slice(refStart, refEnd < 0 ? body.length : refEnd);
  const refLines = refSection.split(/\r?\n/).filter((l) => /^\s*-\s+/.test(l) && /https?:\/\//.test(l));
  if (refLines.length === 0) failures.push(`${label}: reference section has no source URLs`);
  for (const line of refLines) {
    const urls = line.match(/https?:\/\/[^\s<>]+/g) || [];
    const clickable = /<https?:\/\/[^>]+>|\]\(https?:\/\/[^)]+\)/.test(line);
    if (!clickable) failures.push(`${label}: reference URL is not a Markdown link: ${urls[0] || line.slice(0, 60)}`);
    if (!checkedDateRe.test(line)) failures.push(`${label}: reference line lacks a checked date: ${urls[0] || line.slice(0, 60)}`);
  }

  // internal links must resolve to real posts
  const linkRe = /\]\(((?:https:\/\/lnd991\.github\.io)?\/sns-affiliate-loop\/[^)\s]*|\/[^)\s]*)\)/g;
  let lm;
  while ((lm = linkRe.exec(body)) !== null) {
    let link = lm[1].replace(/^https:\/\/lnd991\.github\.io/, '');
    if (!link.startsWith('/sns-affiliate-loop/')) {
      failures.push(`${label}: internal link missing baseurl prefix: ${lm[1]}`);
      continue;
    }
    link = link.slice('/sns-affiliate-loop'.length);
    const clean = link.split(/[?#]/)[0];
    if (clean === '' || clean === '/') continue;
    if (!validPostUrls.has(clean.replace(/\/?$/, '/')))
      failures.push(`${label}: broken internal link: ${lm[1]}`);
  }

  // Japanese URLs must not appear
  if (/\[\([^)]*\/2026\/\d\d\/\d\d\/[^)]*\)\]/.test(body))
    failures.push(`${label}: contains Japanese internal URL link`);
}

console.log(`Checked ${files.length} Hausa posts.`);
if (notes.length) notes.forEach((n) => console.log('note: ' + n));
if (failures.length) {
  console.error(`${failures.length} problem(s) found.`);
  for (const f of failures) console.error(`- ${f}`);
  process.exit(1);
}
console.log('All Hausa post checks passed.');
#!/usr/bin/env node
// Update head CTA strip text and add A/B test variant
// Usage: node scripts/update-head-cta.js [--dry-run]

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const dryRun = process.argv.includes('--dry-run');

// Head CTA text variants for A/B testing
const HEAD_CTA_VARIANTS = {
  default: '公式サイトで料金・在庫を確認する →',
  variant_a: '詳細・申し込みはこちら →',
  variant_b: '今すぐ公式サイトを見る →',
  variant_c: '料金プランを比較する →'
};

// Assign variant based on slug hash for consistent A/B testing
function getVariant(slug) {
  let hash = 0;
  for (let i = 0; i < slug.length; i++) {
    hash = ((hash << 5) - hash) + slug.charCodeAt(i);
    hash |= 0;
  }
  const variants = Object.keys(HEAD_CTA_VARIANTS);
  return variants[Math.abs(hash) % variants.length];
}

function parseFrontMatter(content) {
  const match = content.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!match) return { frontMatter: '', body: content, data: {} };
  const fmText = match[1];
  const data = {};
  for (const line of fmText.split(/\r?\n/)) {
    const m = line.match(/^([a-zA-Z_][\w-]*):\s*(.*)$/);
    if (m) {
      let val = m[2].trim();
      if (val.startsWith('"') && val.endsWith('"')) val = val.slice(1, -1);
      data[m[1]] = val;
    }
  }
  return {
    frontMatter: fmText,
    body: content.slice(match[0].length),
    data
  };
}

function stringifyFrontMatter(data) {
  const lines = ['---'];
  for (const [key, value] of Object.entries(data)) {
    if (value === '' || value === undefined || value === null) continue;
    const needsQuotes = /[":{}[\]#,]/.test(String(value)) || String(value).includes('\n');
    lines.push(`${key}: ${needsQuotes ? '"' + String(value).replace(/"/g, '\\"') + '"' : value}`);
  }
  lines.push('---');
  return lines.join('\n');
}

function slugFromFilename(filename) {
  return filename.replace(/^\d{4}-\d{2}-\d{2}-/, '').replace(/\.md$/, '');
}

const files = fs.readdirSync(postsDir).filter(f => f.endsWith('.md'));
let updated = 0;
let skipped = 0;

for (const file of files) {
  const slug = slugFromFilename(file);
  const filePath = path.join(postsDir, file);
  const content = fs.readFileSync(filePath, 'utf8');
  const parsed = parseFrontMatter(content);
  const data = parsed.data;

  // Only add head CTA if article has affiliate_link or sponsor_unit
  const hasAd = (data.affiliate_link && data.affiliate_link.trim() !== '') ||
                (data.sponsor_unit && data.sponsor_unit.trim() !== '');
  
  if (!hasAd) {
    skipped++;
    continue;
  }

  const variant = getVariant(slug);
  data.head_cta_text = HEAD_CTA_VARIANTS[variant];
  data.head_cta_variant = variant;

  const newContent = stringifyFrontMatter(data) + '\n' + parsed.body;

  if (!dryRun) {
    fs.writeFileSync(filePath, newContent, 'utf8');
  }
  updated++;
  console.log(`${dryRun ? '[DRY] ' : ''}Head CTA: ${variant} -> ${file}`);
}

console.log(`\nSummary: ${updated} updated, ${skipped} skipped`);
if (dryRun) console.log('DRY RUN - no files modified. Run without --dry-run to apply.');
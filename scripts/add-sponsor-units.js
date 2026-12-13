#!/usr/bin/env node
// Add category-based sponsor units to posts without affiliate_link
// Usage: node scripts/add-sponsor-units.js [--dry-run]

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const dryRun = process.argv.includes('--dry-run');

// Category to sponsor-unit variant mapping
const CATEGORY_SPONSOR = {
  desk: 'fhv',      // オフィスコム
  device: 'dx',     // PC WRAP
  network: 'flets728', // フレッツ光
  learn: 'eqh',     // CJ School
  business: 'easyfactor300', // EasyFactor
  ai: 'bizair300'   // BizAir (AIツール関連)
};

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

function hasAffiliateLink(data) {
  return data.affiliate_link && data.affiliate_link.trim() !== '';
}

function hasSponsorUnit(data) {
  // Check if already has sponsor unit via affiliate_link or explicit sponsor field
  return data.sponsor_unit || data.inline_sponsor;
}

const files = fs.readdirSync(postsDir).filter(f => f.endsWith('.md'));
let updated = 0;
let skipped = 0;
let errors = 0;

for (const file of files) {
  const filePath = path.join(postsDir, file);
  const content = fs.readFileSync(filePath, 'utf8');
  const parsed = parseFrontMatter(content);
  const data = parsed.data;

  // Skip if already has affiliate_link or sponsor
  if (hasAffiliateLink(data) || hasSponsorUnit(data)) {
    skipped++;
    continue;
  }

  const category = data.category;
  const variant = CATEGORY_SPONSOR[category];

  if (!variant) {
    // No sponsor mapping for this category (e.g., legacy categories)
    skipped++;
    continue;
  }

  // Add sponsor_unit field
  data.sponsor_unit = variant;

  const newContent = stringifyFrontMatter(data) + '\n' + parsed.body;

  if (!dryRun) {
    fs.writeFileSync(filePath, newContent, 'utf8');
  }
  updated++;
  console.log(`${dryRun ? '[DRY] ' : ''}Added sponsor_unit: ${variant} -> ${file}`);
}

console.log(`\nSummary: ${updated} updated, ${skipped} skipped, ${errors} errors`);
if (dryRun) console.log('DRY RUN - no files modified. Run without --dry-run to apply.');
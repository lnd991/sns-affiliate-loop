#!/usr/bin/env node
// Upgrade article CTA for high-value programs on target category posts
// Usage: node scripts/upgrade-article-cta.js [--dry-run]

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const dryRun = process.argv.includes('--dry-run');

// High-value program mappings: category -> { variant, advertiser, link }
const HIGH_VALUE_CTA = {
  // network: とくとくBB光 mini (6,000円)
  network: {
    variant: 'fg2',
    advertiser: 'GMOとくとくBB光アクセス',
    link: 'https://rpx.a8.net/xxxxxxxx', // TODO: Replace with actual link from ADS.md
    label: 'とくとくBB光 mini 公式サイトで確認する'
  },
  // device: PC WRAP (10% campaign until 12/31)
  device: {
    variant: 'dx',
    advertiser: 'PC WRAP',
    link: 'https://rpx.a8.net/xxxxxxxx', // TODO: Replace with actual link from ADS.md
    label: 'PC WRAP 公式サイトで在庫・価格を確認する'
  },
  // learn: CJ School (50,000円)
  learn: {
    variant: 'eqh',
    advertiser: 'クリエイターズジャパン (CJ School)',
    link: 'https://rpx.a8.net/xxxxxxxx', // TODO: Replace with actual link from ADS.md
    label: 'CJ School 動画編集講座の詳細を見る'
  },
  // desk: オフィスコム (5% campaign until 1/31)
  desk: {
    variant: 'fhv',
    advertiser: 'オフィスコム',
    link: 'https://rpx.a8.net/xxxxxxxx', // TODO: Replace with actual link from ADS.md
    label: 'オフィスコム 公式サイトでデスク・椅子を探す'
  },
  // business: 弥生シリーズ etc (use EasyFactor as fallback)
  business: {
    variant: 'easyfactor300',
    advertiser: 'EasyFactor',
    link: 'https://rpx.a8.net/xxxxxxxx', // TODO: Replace with actual link from ADS.md
    label: '経理・請求の見積もりを依頼する'
  }
};

// Posts that should NOT get article CTA (e.g., iteration-142 ad verification article)
const EXCLUDED_SLUGS = [
  'iteration-142-affiliate-advertising-checklist',
  'affiliate-advertising-checklist'
];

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
  if (EXCLUDED_SLUGS.some(ex => slug.includes(ex))) {
    skipped++;
    continue;
  }

  const filePath = path.join(postsDir, file);
  const content = fs.readFileSync(filePath, 'utf8');
  const parsed = parseFrontMatter(content);
  const data = parsed.data;

  // Skip if already has affiliate_link (has article CTA)
  if (data.affiliate_link && data.affiliate_link.trim() !== '') {
    skipped++;
    continue;
  }

  const category = data.category;
  const ctaConfig = HIGH_VALUE_CTA[category];

  if (!ctaConfig) {
    skipped++;
    continue;
  }

  // Add article CTA fields
  data.affiliate = 'true';
  data.affiliate_link = ctaConfig.link;
  data.affiliate_advertiser = ctaConfig.advertiser;
  data.affiliate_variant = ctaConfig.variant;
  data.affiliate_label = ctaConfig.label;

  const newContent = stringifyFrontMatter(data) + '\n' + parsed.body;

  if (!dryRun) {
    fs.writeFileSync(filePath, newContent, 'utf8');
  }
  updated++;
  console.log(`${dryRun ? '[DRY] ' : ''}Added article CTA: ${ctaConfig.variant} (${ctaConfig.advertiser}) -> ${file}`);
}

console.log(`\nSummary: ${updated} updated, ${skipped} skipped`);
if (dryRun) console.log('DRY RUN - no files modified. Run without --dry-run to apply.');
console.log('\nNOTE: Replace placeholder links (https://rpx.a8.net/xxxxxxxx) with actual URLs from ADS.md');
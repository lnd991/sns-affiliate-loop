#!/usr/bin/env node
// Amazon ASIN direct link helper - generates template for manual review
// Usage: node scripts/amazon-asin-link.js [--dry-run]

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const adsPath = path.join(root, 'ADS.md');
const dryRun = process.argv.includes('--dry-run');

// Load existing approved Amazon links from ADS.md
let approvedAmazonLinks = new Set();
if (fs.existsSync(adsPath)) {
  const adsContent = fs.readFileSync(adsPath, 'utf8');
  const urls = adsContent.match(/https:\/\/[^\s`"')<>]+/g) || [];
  for (const url of urls) {
    if (url.includes('amazon.co.jp') || url.includes('amzn.to')) {
      approvedAmazonLinks.add(url);
    }
  }
}

// Category to recommended ASINs mapping (examples - replace with actual research)
const CATEGORY_ASIN_SUGGESTIONS = {
  desk: [
    { asin: 'B07XYZ1234', name: 'デスク ワイド 120cm', price: '¥15,000〜' },
    { asin: 'B08ABC5678', name: 'オフィスチェア メッシュ', price: '¥25,000〜' },
    { asin: 'B09DEF9012', name: 'モニターアーム デュアル', price: '¥8,000〜' }
  ],
  device: [
    { asin: 'B07PC12345', name: 'ノートPC スタンド', price: '¥3,000〜' },
    { asin: 'B08USB6789', name: 'USB-C ハブ 7-in-1', price: '¥4,500〜' },
    { asin: 'B09KEY0123', name: 'メカニカルキーボード', price: '¥12,000〜' }
  ],
  network: [
    { asin: 'B07WIFI123', name: 'Wi-Fi 6 ルーター', price: '¥10,000〜' },
    { asin: 'B08MESH456', name: 'メッシュWi-Fi システム', price: '¥18,000〜' },
    { asin: 'B09LAN789', name: 'LANケーブル Cat6a 10m', price: '¥1,500〜' }
  ],
  learn: [
    { asin: 'B07BOOK123', name: '動画編集 入門書', price: '¥2,500〜' },
    { asin: 'B08SKILL456', name: 'プログラミング学習本', price: '¥3,000〜' },
    { asin: 'B09TOOL789', name: 'ノートPC 用外付けSSD', price: '¥8,000〜' }
  ],
  business: [
    { asin: 'B07BIZ1234', name: '請求書管理 ソフト', price: '¥5,000〜' },
    { asin: 'B08TAX5678', name: '確定申告 ガイドブック', price: '¥2,000〜' },
    { asin: 'B09STAMP901', name: '電子印鑑 セット', price: '¥3,500〜' }
  ]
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

function slugFromFilename(filename) {
  return filename.replace(/^\d{4}-\d{2}-\d{2}-/, '').replace(/\.md$/, '');
}

function buildAmazonUrl(asin) {
  return `https://www.amazon.co.jp/dp/${asin}?tag=loopbg-22`;
}

const files = fs.readdirSync(postsDir).filter(f => f.endsWith('.md'));
let candidates = [];
let skipped = 0;

for (const file of files) {
  const slug = slugFromFilename(file);
  const filePath = path.join(postsDir, file);
  const content = fs.readFileSync(filePath, 'utf8');
  const parsed = parseFrontMatter(content);
  const data = parsed.data;

  // Skip if already has affiliate_link
  if (data.affiliate_link && data.affiliate_link.trim() !== '') {
    skipped++;
    continue;
  }

  const category = data.category;
  const suggestions = CATEGORY_ASIN_SUGGESTIONS[category];

  if (!suggestions || suggestions.length === 0) {
    skipped++;
    continue;
  }

  // Build candidate entry
  const productLinks = suggestions.map(p => 
    `- ${p.name} (${p.price}): ${buildAmazonUrl(p.asin)}`
  ).join('\n');

  candidates.push({
    file,
    slug,
    category,
    suggestions: suggestions.map(p => ({
      asin: p.asin,
      name: p.name,
      price: p.price,
      url: buildAmazonUrl(p.asin)
    }))
  });
}

// Output as JSON for manual review / further automation
const outputPath = path.join(root, 'scripts', 'amazon-asin-candidates.json');
const output = {
  generatedAt: new Date().toISOString(),
  totalCandidates: candidates.length,
  trackingId: 'loopbg-22',
  note: 'ASINs are PLACEHOLDERS. Replace with actual researched ASINs before use.',
  candidates
};

if (!dryRun) {
  fs.writeFileSync(outputPath, JSON.stringify(output, null, 2), 'utf8');
  console.log(`Written ${candidates.length} candidates to ${outputPath}`);
} else {
  console.log(`[DRY] Would write ${candidates.length} candidates to ${outputPath}`);
}

console.log('\nSample candidates:');
candidates.slice(0, 10).forEach(c => {
  console.log(`  ${c.file} (${c.category})`);
  c.suggestions.forEach(s => console.log(`    ${s.name}: ${s.url}`));
});

console.log(`\nSkipped (already have affiliate_link or no category match): ${skipped}`);
console.log('\nNEXT STEPS:');
console.log('1. Review amazon-asin-candidates.json');
console.log('2. Replace placeholder ASINs with actual researched products');
console.log('3. Add approved URLs to ADS.md');
console.log('4. Run publish.sh with --affiliate-approved for each article');
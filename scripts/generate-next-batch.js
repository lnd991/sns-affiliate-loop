#!/usr/bin/env node
// Generate next batch of articles for SNS production (beyond pilot 18)
// Selects high-potential articles from the 1,561 article pool
// Usage: node scripts/generate-next-batch.js --count=20 --weeks=4

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const shotlistDir = path.join(root, 'drafts', 'sns', 'shotlists');
const outputDir = path.join(root, 'drafts', 'sns', 'batches');

if (!fs.existsSync(outputDir)) {
  fs.mkdirSync(outputDir, { recursive: true });
}

const args = process.argv.slice(2);
const count = parseInt(args.find(a => a.startsWith('--count='))?.split('=')[1] || '20');
const weeks = parseInt(args.find(a => a.startsWith('--weeks='))?.split('=')[1] || '4');
const excludeSlugs = new Set([
  'iteration-066-used-pc-windows11',
  'iteration-067-home-desk-checklist',
  'iteration-068-home-internet-line',
  'iteration-069-video-school-checklist',
  'iteration-070-home-office-expenses',
  'iteration-071-invoice-practice',
  'iteration-072-telework-work-hours',
  'iteration-073-home-wifi-security',
  'iteration-074-video-edit-pc',
  'iteration-075-home-office-security',
  'iteration-076-home-office-fraud',
  'iteration-077-home-office-chair',
  'iteration-078-home-office-pc-choice',
  'iteration-079-home-office-pc-maintenance',
  'iteration-080-home-office-website-checklist',
  'iteration-081-home-office-backup',
  'iteration-082-home-office-line-switch',
  'iteration-083-home-office-power'
]);

const CATEGORY_PRIORITY = {
  device: 10,
  desk: 9,
  network: 8,
  ai: 9,
  business: 7,
  learn: 6
};

// Scoring factors for article selection
function scoreArticle(fm, shotlistPath) {
  let score = 0;

  // Category priority
  score += CATEGORY_PRIORITY[fm.category] || 0;

  // Title quality signals
  const title = fm.title || '';
  if (title.includes('チェックリスト') || title.includes('チェック')) score += 5;
  if (title.includes('失敗') || title.includes('後悔') || title.includes('損')) score += 4;
  if (title.match(/\d+/) && (title.includes('選') || title.includes('個') || title.includes('ステップ'))) score += 3;
  if (title.includes('完全') || title.includes('徹底') || title.includes('決定版')) score += 3;
  if (title.includes('初心者') || title.includes('入門') || title.includes('やさし')) score += 2;

  // Tags
  const tags = fm.tags || [];
  if (tags.includes('高単価') || tags.includes('高報酬')) score += 5;
  if (tags.includes('継続')) score += 2;

  // Has shotlist (already processed)
  if (fs.existsSync(shotlistPath)) score += 10;

  // Description length (richer content)
  if (fm.description && fm.description.length > 100) score += 2;

  return score;
}

function extractFrontMatter(text, filename) {
  const match = text.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!match) return null;
  const front = match[1];
  const field = (key) => {
    const m = front.match(new RegExp(`^${key}:\\s*(.*)$`, 'm'));
    return m ? m[1].trim().replace(/^"(.*)"$/, '$1') : '';
  };
  // Extract slug from filename: 2026-12-09-iteration-066-used-pc-windows11.md -> iteration-066-used-pc-windows11
  const slugFromFile = filename.replace(/^\d{4}-\d{2}-\d{2}-/, '').replace(/\.md$/, '');
  return {
    title: field('title'),
    description: field('description'),
    category: field('category'),
    tags: field('tags')?.split(/\s*,\s*/).filter(Boolean) || [],
    slug: slugFromFile,
    date: field('date'),
    affiliate: field('affiliate') === 'true' || field('affiliate') === true
  };
}

// Get all Japanese articles (non-translated)
const allFiles = fs.readdirSync(postsDir).filter(f =>
  f.endsWith('.md') && !f.match(/-(zh|en|hi|es|fr|ar|ur|pt-br|bn|am|ru|id|de|it|tr|ko)\.md$/)
);

console.log(`Scanning ${allFiles.length} Japanese articles...`);

const candidates = [];

for (const file of allFiles) {
  const text = fs.readFileSync(path.join(postsDir, file), 'utf8');
  const fm = extractFrontMatter(text, file);
  if (!fm || !fm.slug) {
    console.log(`  No FM/slug: ${file}`);
    continue;
  }
  if (excludeSlugs.has(fm.slug)) continue;
  if (fm.affiliate !== true && fm.affiliate !== 'true') {
    console.log(`  No affiliate: ${fm.slug} (affiliate=${fm.affiliate})`);
    continue;
  }

  const shotlistPath = path.join(shotlistDir, `shotlist-${fm.slug}.md`);
  const score = scoreArticle(fm, shotlistPath);

  candidates.push({
    ...fm,
    shotlistExists: fs.existsSync(shotlistPath),
    score
  });
}

// Sort by score descending
candidates.sort((a, b) => b.score - a.score);

// Select top N ensuring category diversity
const selected = [];
const categoryCounts = {};

for (const c of candidates) {
  if (selected.length >= count) break;
  const catCount = categoryCounts[c.category] || 0;
  const maxPerCat = Math.ceil(count / 6) + 1;
  if (catCount < maxPerCat) {
    selected.push(c);
    categoryCounts[c.category] = catCount + 1;
  }
}

// Fill remaining if any category was capped
if (selected.length < count) {
  for (const c of candidates) {
    if (selected.length >= count) break;
    if (!selected.find(s => s.slug === c.slug)) {
      selected.push(c);
    }
  }
}

// Generate batch plan
const batchPlan = {
  generated: new Date().toISOString(),
  count: selected.length,
  weeks,
  articles: selected.map((a, i) => ({
    week: Math.floor(i / (count / weeks)) + 1,
    order: i + 1,
    slug: a.slug,
    title: a.title,
    category: a.category,
    score: a.score,
    hasShotlist: a.shotlistExists,
    suggestedFormats: suggestFormats(a.category)
  }))
};

function suggestFormats(category) {
  const base = ['Short'];
  if (['device', 'desk', 'network'].includes(category)) base.push('Long');
  if (['business', 'learn', 'ai'].includes(category)) base.push('Carousel');
  return base;
}

// Save batch plan
const planFile = path.join(outputDir, `batch_${new Date().toISOString().split('T')[0]}_${selected.length}articles.json`);
fs.writeFileSync(planFile, JSON.stringify(batchPlan, null, 2));
console.log(`\nBatch plan saved: ${planFile}`);

// Print summary
console.log(`\n=== NEXT BATCH: ${selected.length} Articles (${weeks} weeks) ===`);
console.log('\nCategory distribution:');
Object.entries(categoryCounts).forEach(([cat, cnt]) => console.log(`  ${cat}: ${cnt}`));

console.log('\nSelected articles:');
selected.forEach((a, i) => {
  const shotlistMark = a.shotlistExists ? '✓' : '✗';
  console.log(`  ${i+1}. [${a.category}] ${a.title} (${a.slug}) Score: ${a.score} Shotlist: ${shotlistMark}`);
});

// Generate commands to run for this batch
console.log('\n=== COMMANDS TO RUN ===');
console.log('# 1. Generate shotlists for missing ones');
selected.filter(a => !a.shotlistExists).forEach(a => {
  console.log(`node scripts/generate-shotlist.js --slug=${a.slug}`);
});

console.log('\n# 2. Generate AI prompts for all');
selected.forEach(a => {
  console.log(`node scripts/generate-ai-prompts.js --slug=${a.slug} --model=all`);
});

console.log('\n# 3. Generate pilot scripts (update generate-pilot-scripts.js first)');
console.log('# 4. Generate CapCut projects');
console.log(`node scripts/generate-capcut-xml.js`);

console.log('\n# 5. Generate thumbnail variants');
selected.forEach(a => {
  console.log(`node scripts/generate-thumbnail-variants.js --slug=${a.slug}`);
});

console.log('\n# 6. Export UTM URLs (update export-utm-csv.js slugs first)');
console.log('node scripts/export-utm-csv.js');

console.log('\n# 7. Update production tracker');
console.log('Edit docs/SNS_PRODUCTION_TRACKER.csv with new rows');
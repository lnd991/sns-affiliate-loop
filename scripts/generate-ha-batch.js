#!/usr/bin/env node
/**
 * Batch generator for Hausa (-ha.md) posts.
 * Usage: node scripts/generate-ha-batch.js <slug1> <slug2> ...
 *   or:  node scripts/generate-ha-batch.js --all   (all pending from ha300 list)
 *
 * What it does (front matter + structure only):
 *   - Reads the Japanese source .md
 *   - Copies: layout, category, date, image, translation_key,
 *             affiliate / affiliate_link / affiliate_advertiser
 *   - Sets: lang: ha, permalink: /ha/YYYY/MM/DD/slug/
 *   - Converts internal links: completed Hausa slugs get
 *     /sns-affiliate-loop/ha/YYYY/MM/DD/slug/ ; others become plain text
 *   - Adds ## Manazarta section with standard reference lines
 *   - Writes UTF-8 (no BOM), LF line endings
 *
 * What YOU must still fill in (human/LLM translation):
 *   - title, description (Hausa)
 *   - Body text (Hausa)
 *   - Affiliate disclosure sentence if affiliate_link present
 *
 * After running, verify with: node scripts/check-ha.js
 */

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const promptPath = path.join(root, 'prompts', '23-i18n-ha-translation.md');

// Standard reference block (copy from template)
const REFERENCES = [
  '- Hukumar Kare Masu Amfani ta Japan "Manufar Lakabin Tabbachi da Dokokin da ke da Alaƙa": [Shafi](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (ranar tabbatarwa: 2026-12-11)',
  '- Ma\'aikatar Lafiya, Aiki da Jin Daɗin Jama\'a ta Japan "Jagorar Inganta Gabatarwar Telework Dama": [Shafi](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (ranar tabbatarwa: 2026-12-11)',
];

// Disclosure sentence (Hausa)
const DISCLOSURE = 'Wannan labarin ya ƙumshi tallace-tallacen haɗin gwiwa (hanyoyin samfura).';

// ---- 1. Determine pending slugs ----
function getCompletedSlugs() {
  return fs.readdirSync(postsDir)
    .filter((f) => f.endsWith('-ha.md'))
    .map((f) => f.replace(/^\d{4}-\d{2}-\d{2}-/, '').replace(/-ha\.md$/, ''));
}

function getTargetSlugs() {
  const text = fs.readFileSync(promptPath, 'utf8');
  const lines = text.split('\n');
  const start = lines.findIndex((l) => l.startsWith('## 対象300本'));
  const end = lines.findIndex((l, i) => i > start && l.startsWith('## 完了済みスラッグ'));
  const block = lines.slice(start + 1, end);
  return block
    .filter((l) => /^[a-z0-9-]+\s*\|\s*\d{4}\/\d\d\/\d\d/.test(l))
    .map((l) => l.split('|')[0].trim());
}

const args = process.argv.slice(2);
let slugs;
if (args.includes('--all')) {
  slugs = getTargetSlugs();
} else {
  slugs = args;
}

const completed = new Set(getCompletedSlugs());
const pending = slugs.filter((s) => !completed.has(s));

if (pending.length === 0) {
  console.log('No pending slugs to process.');
  process.exit(0);
}

console.log(`Processing ${pending.length} slug(s): ${pending.join(', ')}`);

// ---- 2. Build completed-slug URL map for internal link conversion ----
// Map: slug -> /sns-affiliate-loop/ha/YYYY/MM/DD/slug/
const slugUrlMap = new Map();
for (const f of fs.readdirSync(postsDir).filter((x) => x.endsWith('-ha.md'))) {
  const text = fs.readFileSync(path.join(postsDir, f), 'utf8');
  const m = text.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!m) continue;
  const fm = m[1];
  const permalink = (fm.match(/^permalink:\s*(.*)$/m) || [])[1]?.trim().replace(/^"(.*)"$/, '$1');
  const slug = f.replace(/^\d{4}-\d{2}-\d{2}-/, '').replace(/-ha\.md$/, '');
  if (permalink) slugUrlMap.set(slug, permalink);
}

// ---- 3. Process each slug ----
let created = 0;
let skipped = 0;

for (const slug of pending) {
  // Find source file
  const sourceCandidates = fs
    .readdirSync(postsDir)
    .filter((f) => f.endsWith('.md') && !f.endsWith('-ha.md'))
    .filter((f) => {
      const base = f.replace(/^\d{4}-\d{2}-\d{2}-/, '').replace(/\.md$/, '');
      return base === slug;
    });

  if (sourceCandidates.length === 0) {
    console.log(`  SKIP (no source): ${slug}`);
    skipped++;
    continue;
  }

  const sourceFile = path.join(postsDir, sourceCandidates[0]);
  const sourceText = fs.readFileSync(sourceFile, 'utf8');

  // Parse front matter
  const fmMatch = sourceText.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!fmMatch) {
    console.log(`  SKIP (no front matter): ${slug}`);
    skipped++;
    continue;
  }
  const fm = fmMatch[1];
  const body = sourceText.slice(fmMatch[0].length);

  const field = (k) => {
    const m = fm.match(new RegExp(`^${k}:\\s*(.*)$`, 'm'));
    return m ? m[1].trim().replace(/^"(.*)"$/, '$1') : '';
  };

  const dateRaw = field('date') || '';
  const dateMatch = dateRaw.match(/^(\d{4}-\d{2}-\d{2})/);
  const dateYmd = dateMatch ? dateMatch[1] : '2026-12-11';
  const [y, mth, d] = dateYmd.split('-');

  const category = field('category') || 'desk';
  const image = field('image') || '';
  const affiliateLink = field('affiliate_link') || '';
  const affiliateAdvertiser = field('affiliate_advertiser') || '';
  const affiliate = field('affiliate') || (affiliateLink ? 'true' : '');

  // Build permalink
  const permalink = `/ha/${y}/${mth}/${d}/${slug}/`;

  // Convert internal links in body
  let newBody = body;
  // Pattern: [text](url) or (url)
  newBody = newBody.replace(
    /\]\(((?:https:\/\/lnd991\.github\.io)?\/sns-affiliate-loop\/[^)\s]*|\/[^)\s]*)\)/g,
    (match, url) => {
      let clean = url.replace(/^https:\/\/lnd991\.github\.io/, '');
      const hasBaseurl = clean.startsWith('/sns-affiliate-loop/');
      if (hasBaseurl) clean = clean.slice('/sns-affiliate-loop'.length);
      clean = clean.split(/[?#]/)[0].replace(/\/?$/, '/');
      // Extract slug from /YYYY/MM/DD/slug/
      const slugMatch = clean.match(/^\/\d{4}\/\d\d\/\d\d\/([a-z0-9-]+)\/$/);
      if (slugMatch && slugUrlMap.has(slugMatch[1])) {
        return `]( ${slugUrlMap.get(slugMatch[1])} )`.replace(/\s+/g, '');
      }
      // Otherwise strip to plain text (remove the link, keep text)
      // We need the link text; regex above only captured URL. Re-do:
      return match; // placeholder - handled below
    }
  );

  // Better: replace [text](url) -> text if not a completed Hausa slug
  newBody = newBody.replace(
    /\[([^\]]*)\]\(((?:https:\/\/lnd991\.github\.io)?\/sns-affiliate-loop\/[^)\s]*|\/[^)\s]*)\)/g,
    (match, text, url) => {
      let clean = url.replace(/^https:\/\/lnd991\.github\.io/, '');
      const hasBaseurl = clean.startsWith('/sns-affiliate-loop/');
      if (hasBaseurl) clean = clean.slice('/sns-affiliate-loop'.length);
      clean = clean.split(/[?#]/)[0].replace(/\/?$/, '/');
      const slugMatch = clean.match(/^\/\d{4}\/\d\d\/\d\d\/([a-z0-9-]+)\/$/);
      if (slugMatch && slugUrlMap.has(slugMatch[1])) {
        return `[${text}](${slugUrlMap.get(slugMatch[1])})`;
      }
      return text; // plain text
    }
  );

  // Remove any remaining /2026/... Japanese links not caught
  newBody = newBody.replace(/\]\([^)]*\/2026\/\d\d\/\d\d\/[^)]*\)/g, (m) => {
    const textMatch = m.match(/\[([^\]]*)\]/);
    return textMatch ? textMatch[1] : m;
  });

  // Build Hausa front matter
  const haFm = [
    '---',
    'layout: post',
    `title: "TRANSLATE_TITLE_FOR_${slug}"`,
    `description: "TRANSLATE_DESCRIPTION_FOR_${slug}"`,
    `category: ${category}`,
    `translation_key: ${slug}`,
    'lang: ha',
    `permalink: ${permalink}`,
    `date: ${dateYmd} 00:00:00 +0900`,
    image ? `image: ${image}` : '',
    affiliate ? 'affiliate: true' : '',
    affiliateLink ? `affiliate_link: "${affiliateLink}"` : '',
    affiliateAdvertiser ? `affiliate_advertiser: "${affiliateAdvertiser}"` : '',
    '---',
    '',
    // Body placeholder
    'TRANSLATE_BODY_FOR_' + slug,
    '',
  ];

  // Add disclosure if affiliate
  if (affiliateLink) {
    haFm.push(DISCLOSURE, '');
  }

  // Add references
  haFm.push('## Manazarta', '', ...REFERENCES, '');

  const haText = haFm.join('\n');
  const outFile = path.join(postsDir, `${dateYmd}-${slug}-ha.md`);

  // Check not already exists
  if (fs.existsSync(outFile)) {
    console.log(`  SKIP (exists): ${outFile}`);
    skipped++;
    continue;
  }

  fs.writeFileSync(outFile, haText, { encoding: 'utf-8' });
  console.log(`  CREATED: ${outFile}`);
  created++;
}

console.log(`\nDone. Created: ${created}, Skipped: ${skipped}.`);
console.log('\nNext steps:');
console.log('  1. Edit each created file: replace TRANSLATE_TITLE_FOR_*, TRANSLATE_DESCRIPTION_FOR_*,');
console.log('     TRANSLATE_BODY_FOR_* with actual Hausa translation.');
console.log('  2. Run: node scripts/check-ha.js');
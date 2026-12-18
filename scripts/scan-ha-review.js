const fs = require('fs');
const path = require('path');

const postsDir = 'docs/_posts';
const files = fs.readdirSync(postsDir).filter(f => f.endsWith('-ha.md')).sort();

// Residual character sets (non-Hausa scripts)
const residualChars = {
  // Japanese: Hiragana, Katakana, Kanji (CJK Unified Ideographs incl extensions)
  ja: /[\u3040-\u309F\u30A0-\u30FF\u4E00-\u9FFF\u3400-\u4DBF\uF900-\uFAFF\u31F0-\u31FF]/,
  // Chinese (CJK extensions beyond BMP)
  zh: /[\u{20000}-\u{2A6DF}\u{2A700}-\u{2B73F}\u{2B740}-\u{2B81F}\u{2B820}-\u{2CEAF}\u{2CEB0}-\u{2EBEF}\u{2F800}-\u{2FA1F}]/u,
  // Hangul
  ko: /[\uAC00-\uD7AF\u1100-\u11FF\u3130-\u318F\uA960-\uA97F\uD7B0-\uD7FF]/,
  // Cyrillic
  ru: /[\u0400-\u04FF\u0500-\u052F]/,
  // Vietnamese (specific tone-mark chars not in basic Latin)
  vi: /[\u1EA0-\u1EF9]/,
};

// Mojibake signatures
const mojibakeSig = /[\uFFFD\uE000-\uF8FF\uFF61-\uFF9F\u2001\u2181]/;
// Check for "ÁE" literal sequence
const aeSeq = /ÁE/;

// Front matter parsing
const fmRe = /^---\r?\n([\s\S]*?)\r?\n---\r?\n/;

function parseFm(content) {
  const m = content.match(fmRe);
  if (!m) return null;
  const lines = m[1].split(/\r?\n/);
  const fm = {};
  for (const line of lines) {
    const idx = line.indexOf(':');
    if (idx === -1) continue;
    const key = line.slice(0, idx).trim();
    const val = line.slice(idx + 1).trim();
    fm[key] = val;
  }
  return fm;
}

const slugFromFilename = (f) => f.replace(/^\d{4}-\d{2}-\d{2}-/, '').replace(/\.md$/, '');
const baseSlug = (slug) => slug.replace(/-ha$/, '');

const results = {
  total: files.length,
  residualCharFiles: [],
  mojibakeFiles: [],
  fmErrors: [],
  linkErrors: [],
  refErrors: [],
  encodingErrors: [],
};

let scanDetail = [];

for (const f of files) {
  const fullPath = path.join(postsDir, f);
  const raw = fs.readFileSync(fullPath);
  const hasBom = raw[0] === 0xEF && raw[1] === 0xBB && raw[2] === 0xBF;
  const content = raw.toString('utf8');
  const slug = slugFromFilename(f);
  const problems = [];

  // Encoding: BOM
  if (hasBom) problems.push('BOM present');
  // Encoding: CRLF
  if (/\r\n/.test(content)) problems.push('CRLF line endings');
  // Mojibake signatures
  if (mojibakeSig.test(content) || aeSeq.test(content)) {
    results.mojibakeFiles.push(f);
    problems.push('mojibake signature');
  }
  // Residual characters
  let residualFound = [];
  for (const [script, re] of Object.entries(residualChars)) {
    if (re.test(content)) residualFound.push(script);
  }
  if (residualFound.length > 0) {
    results.residualCharFiles.push(f + ' (' + residualFound.join(',') + ')');
    problems.push('residual chars: ' + residualFound.join(','));
  }

  // Front matter
  const fm = parseFm(content);
  if (!fm) {
    results.fmErrors.push(f + ': no front matter');
    problems.push('no front matter');
  } else {
    const fmProbs = [];
    if (fm.layout !== 'post') fmProbs.push('layout=' + fm.layout);
    if (fm.lang !== 'ha') fmProbs.push('lang=' + fm.lang);
    const expectedTranslationKey = baseSlug(slug);
    if (fm.translation_key !== expectedTranslationKey) fmProbs.push('translation_key=' + fm.translation_key + ' expected=' + expectedTranslationKey);
    // date and image should be original - we can't verify against original here, but check presence
    if (fm.affiliate !== undefined) fmProbs.push('affiliate present');
    if (fm.affiliate_link !== undefined) fmProbs.push('affiliate_link present');
    if (fm.affiliate_advertiser !== undefined) fmProbs.push('affiliate_advertiser present');
    // permalink check
    const permalinkRe = /^\/ha\/\d{4}\/\d{2}\/\d{2}\/[^/]+\/$/;
    if (!permalinkRe.test(fm.permalink || '')) fmProbs.push('permalink=' + fm.permalink);
    // category should exist
    if (fm.category === undefined) fmProbs.push('no category');
    if (fmProbs.length > 0) {
      results.fmErrors.push(f + ': ' + fmProbs.join(', '));
      problems.push('fm: ' + fmProbs.join(', '));
    }
  }

  // Internal links: check all /.../ links
  const linkRe = /\[([^\]]*)\]\(([^)]+)\)/g;
  let linkMatch;
  const existingHaSlugs = new Set(files.map(slugFromFilename));
  const existingBaseSlugs = new Set([...existingHaSlugs].map(s => baseSlug(s)));
  while ((linkMatch = linkRe.exec(content)) !== null) {
    const url = linkMatch[2];
    // Only check internal ha links
    const haLinkRe = /^\/sns-affiliate-loop\/ha\/\d{4}\/\d{2}\/\d{2}\/[^/]+\/$/;
    if (url.startsWith('/sns-affiliate-loop/ha/')) {
      if (!haLinkRe.test(url)) {
        results.linkErrors.push(f + ': bad ha link format: ' + url);
        problems.push('bad link: ' + url);
      } else {
        // Extract slug from link and check it exists
        const m = url.match(/^\/sns-affiliate-loop\/ha\/\d{4}\/\d{2}\/\d{2}\/([^/]+)\/$/);
        if (m && !existingBaseSlugs.has(m[1])) {
          results.linkErrors.push(f + ': link to non-existent ha article: ' + url);
          problems.push('link to missing: ' + url);
        }
      }
    }
  }

  // References section
  const hasManazarta = /^## Manazarta\s*$/m.test(content);
  if (!hasManazarta) {
    results.refErrors.push(f + ': no ## Manazarta');
    problems.push('no Manazarta section');
  }
  // Check no other h2 starts with Manazarta (duplicate)
  const h2ManazartaCount = (content.match(/^## Manazarta\s*$/gm) || []).length;
  if (h2ManazartaCount > 1) {
    results.refErrors.push(f + ': multiple Manazarta h2');
    problems.push('multiple Manazarta');
  }
  // Check reference lines end with (ranar tabbatarwa: YYYY-MM-DD)
  if (hasManazarta) {
    const refSection = content.split(/^## Manazarta\s*$/m)[1];
    const nextH2 = refSection.split(/\n## /)[0];
    const refLines = nextH2.split(/\r?\n/).filter(l => l.trim() && l.startsWith('- '));
    const refDateRe = /\(ranar tabbatarwa: \d{4}-\d{2}-\d{2}\)\s*$/;
    for (const rl of refLines) {
      if (!refDateRe.test(rl)) {
        results.refErrors.push(f + ': ref line missing date: ' + rl.slice(0, 60));
        problems.push('ref date missing');
        break;
      }
    }
  }

  scanDetail.push({ file: f, slug, problems });
}

const passFiles = scanDetail.filter(d => d.problems.length === 0).length;

console.log('=== 機械的スキャン結果 (ハウサ語 ' + results.total + '本) ===');
console.log('残留文字ファイル数: ' + results.residualCharFiles.length);
console.log('文字化けファイル数: ' + results.mojibakeFiles.length);
console.log('Front matter エラーファイル数: ' + results.fmErrors.length);
console.log('内部リンクエラーファイル数: ' + results.linkErrors.length);
console.log('参考資料エラーファイル数: ' + results.refErrors.length);
console.log('完全クリーンファイル数: ' + passFiles + ' / ' + results.total);

if (results.residualCharFiles.length > 0) {
  console.log('\n[残留文字]');
  results.residualCharFiles.forEach(x => console.log('  ' + x));
}
if (results.mojibakeFiles.length > 0) {
  console.log('\n[文字化け]');
  results.mojibakeFiles.forEach(x => console.log('  ' + x));
}
if (results.fmErrors.length > 0) {
  console.log('\n[Front matter]');
  results.fmErrors.forEach(x => console.log('  ' + x));
}
if (results.linkErrors.length > 0) {
  console.log('\n[内部リンク]');
  results.linkErrors.forEach(x => console.log('  ' + x));
}
if (results.refErrors.length > 0) {
  console.log('\n[参考資料]');
  results.refErrors.forEach(x => console.log('  ' + x));
}

const totalErrors = results.residualCharFiles.length + results.mojibakeFiles.length + results.fmErrors.length + results.linkErrors.length + results.refErrors.length;
console.log('\n総エラー数: ' + totalErrors);
process.exit(totalErrors > 0 ? 1 : 0);

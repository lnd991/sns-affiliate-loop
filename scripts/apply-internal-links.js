#!/usr/bin/env node
// Apply internal-link proposals (Phase 1 follow-up of PROMOTION.md) in a small,
// reviewable batch. For the top hub source articles, insert up to N links to
// orphan posts (highest proposal scores first) just before the "## まとめ"
// heading, in the existing site-relative format (/sns-affiliate-loop/.../).
// Dirty (uncommitted) post files are never edited. Dry-run by default:
//   node scripts/apply-internal-links.js --max-sources=10 --per-source=3           (plan only)
//   node scripts/apply-internal-links.js --max-sources=10 --per-source=3 --apply   (edit files)
// After applying, run: node scripts/check-posts.js && node scripts/audit-site.js

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const outputsDir = path.join(root, 'outputs');
const args = process.argv.slice(2);
const opt = (name, def) => {
  const hit = args.find((a) => a.startsWith(`--${name}=`));
  return hit ? hit.split('=')[1] : def;
};
const maxSources = Number(opt('max-sources', 10)) || 10;
const perSource = Number(opt('per-source', 3)) || 3;
const offset = Number(opt('offset', 0)) || 0;
const apply = args.includes('--apply');
const quiet = args.includes('--quiet');
const log = (...a) => { if (!quiet) console.log(...a); };

// Localized "related" label per language from docs/_data/ui/<lang>.yml.
const relatedTitles = {};
try {
  for (const f of fs.readdirSync(path.join(root, 'docs', '_data', 'ui'))) {
    if (!f.endsWith('.yml')) continue;
    const m = fs.readFileSync(path.join(root, 'docs', '_data', 'ui', f), 'utf8').match(/^related_title:\s*(.+)$/m);
    if (m) relatedTitles[f.replace(/\.yml$/, '').toLowerCase()] = m[1].trim();
  }
} catch { /* fall back to English label */ }

// References headings per language (mirrors scripts/check-posts.js).
const REF_HEADINGS = {
  en: '## References', 'zh-CN': '## 参考资料', fr: '## Références', hi: '## संदर्भ',
  es: '## Referencias', ar: '## المراجع', ur: '## حوالہ جات', 'pt-BR': '## Referências',
  bn: '## সূত্র', ru: '## Источники', am: '## ምንጮች', id: '## Referensi',
  de: '## Quellen', it: '## Fonti', ja: '## 参考資料',
};
const escapeRe = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

function latestProposals() {
  const files = fs.readdirSync(outputsDir).filter((f) => /^link-proposals-\d{4}-\d{2}-\d{2}\.json$/.test(f)).sort();
  if (!files.length) throw new Error('no outputs/link-proposals-*.json found; run propose-internal-links.js first');
  return path.join(outputsDir, files[files.length - 1]);
}

function dirtyPosts() {
  try {
    const out = execSync('git status --porcelain=v1 -- docs/_posts', { cwd: root, encoding: 'utf8' });
    return new Set(out.split(/\r?\n/).filter(Boolean).map((l) => path.basename(l.slice(3).trim().replace(/^"|"$/g, ''))));
  } catch { return new Set(); }
}

const proposalsPath = opt('proposals', latestProposals());
const data = JSON.parse(fs.readFileSync(proposalsPath, 'utf8'));
const dirty = dirtyPosts();

// Reverse map: sourceFile -> candidate orphan links.
const bySource = new Map();
for (const pr of data.proposals) {
  for (const s of pr.suggestions) {
    if (!bySource.has(s.sourceFile)) bySource.set(s.sourceFile, []);
    bySource.get(s.sourceFile).push({ orphan: pr.orphan, anchor: s.anchor, score: s.score });
  }
}
const rankedSources = [...bySource.entries()]
  .map(([file, cands]) => ({ file, cands: cands.sort((a, b) => b.score - a.score) }))
  .sort((a, b) => b.cands.length - a.cands.length);

const clean = (s) => String(s).replace(/[\[\]]/g, '').trim();
const claimed = new Set(); // orphans already linked by an earlier file in this run
let plannedFiles = 0, plannedLinks = 0;
for (const { file, cands } of rankedSources.slice(offset, offset + maxSources)) {
  if (dirty.has(file)) { log(`skip dirty: ${file}`); continue; }
  const full = path.join(postsDir, file);
  const text = fs.readFileSync(full, 'utf8');
  const lang = (text.match(/^lang:\s*(\S+)/m) || [])[1] || 'ja';
  const relatedTitle = relatedTitles[lang.toLowerCase()] || 'Related articles';
  const picks = [];
  for (const c of cands) {
    if (picks.length >= perSource) break;
    if (text.includes(c.orphan)) continue; // already linked from this file
    if (claimed.has(c.orphan)) continue; // already linked by an earlier file in this run
    if (picks.some((p) => p.orphan === c.orphan)) continue;
    picks.push(c);
  }
  if (!picks.length) { log(`skip (no new links): ${file}`); continue; }
  // Decide insertion mode before claiming targets (so skipped files do not claim).
  const existingJa = lang === 'ja' ? text.match(/関連する記事として、[^\n]*?も合わせて確認できます。/) : null;
  const existingLine = existingJa ? null : text.match(new RegExp(`^${escapeRe(relatedTitle)}:[^\\n]*$`, 'm'));
  const refHeading = REF_HEADINGS[lang] || REF_HEADINGS.ja;
  const hasRef = new RegExp(`^${escapeRe(refHeading)}$`, 'm').test(text);
  const headings = [...text.matchAll(/^##\s+.+$/gm)];
  const mode = existingJa ? 'append-ja' : existingLine ? 'append-line' : hasRef ? 'insert-ref' : headings.length ? 'insert-last' : 'append-eof';
  for (const pk of picks) claimed.add(pk.orphan);
  const sep = lang === 'ja' ? '、' : ', ';
  const links = picks.map((c) => `[${clean(c.anchor)}](/sns-affiliate-loop${c.orphan}/)`).join(sep);
  log(`${apply ? 'apply' : 'plan'}: ${file} (+${picks.length} links, ${mode})`);
  if (!quiet) for (const c of picks) console.log(`    -> ${c.orphan} (score ${c.score})`);
  plannedFiles++; plannedLinks += picks.length;
  if (!apply) continue;
  if (mode === 'append-ja') {
    const merged = existingJa[0].replace(/も合わせて確認できます。$/, `、${links}も合わせて確認できます。`);
    fs.writeFileSync(full, text.replace(existingJa[0], merged));
  } else if (mode === 'append-line') {
    fs.writeFileSync(full, text.replace(existingLine[0], `${existingLine[0]}, ${links}`));
  } else if (mode === 'insert-ref') {
    const re = new RegExp(`^${escapeRe(refHeading)}$`, 'm');
    fs.writeFileSync(full, text.replace(re, `${relatedTitle}: ${links}\n\n$&`));
  } else if (mode === 'insert-last') {
    const last = headings[headings.length - 1];
    const idx = last.index;
    const out = text.slice(0, idx) + `${relatedTitle}: ${links}\n\n` + text.slice(idx);
    fs.writeFileSync(full, out);
  } else {
    fs.writeFileSync(full, text.replace(/\s*$/, `\n\n${relatedTitle}: ${links}\n`));
  }
}
console.log(`\n${apply ? 'applied' : 'dry-run'}: ${plannedFiles} files, ${plannedLinks} links${apply ? '' : ' (re-run with --apply to edit)'}`);
if (apply) console.log('verify: node scripts/check-posts.js && node scripts/audit-site.js');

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
  if (dirty.has(file)) { console.log(`skip dirty: ${file}`); continue; }
  const full = path.join(postsDir, file);
  const text = fs.readFileSync(full, 'utf8');
  const picks = [];
  for (const c of cands) {
    if (picks.length >= perSource) break;
    if (text.includes(c.orphan)) continue; // already linked from this file
    if (claimed.has(c.orphan)) continue; // already linked by an earlier file in this run
    if (picks.some((p) => p.orphan === c.orphan)) continue;
    picks.push(c);
  }
  for (const pk of picks) claimed.add(pk.orphan);
  if (!picks.length) { console.log(`skip (no new links): ${file}`); continue; }
  const marker = /\r?\n## まとめ\r?\n/;
  if (!marker.test(text)) { console.log(`skip (no summary heading): ${file}`); continue; }
  const links = picks.map((c) => `[${clean(c.anchor)}](/sns-affiliate-loop${c.orphan}/)`).join('、');
  console.log(`${apply ? 'apply' : 'plan'}: ${file} (+${picks.length} links)`);
  for (const c of picks) console.log(`    -> ${c.orphan} (score ${c.score})`);
  plannedFiles++; plannedLinks += picks.length;
  if (!apply) continue;
  // Append into an existing related-links paragraph when present; otherwise add a new one before ## まとめ.
  const existing = text.match(/関連する記事として、[^\n]*?も合わせて確認できます。/);
  if (existing) {
    const merged = existing[0].replace(/も合わせて確認できます。$/, `、${links}も合わせて確認できます。`);
    fs.writeFileSync(full, text.replace(existing[0], merged));
  } else {
    const paragraph = `\n関連する記事として、${links}も合わせて確認できます。\n`;
    fs.writeFileSync(full, text.replace(marker, `${paragraph}$&`));
  }
}
console.log(`\n${apply ? 'applied' : 'dry-run'}: ${plannedFiles} files, ${plannedLinks} links${apply ? '' : ' (re-run with --apply to edit)'}`);
if (apply) console.log('verify: node scripts/check-posts.js && node scripts/audit-site.js');

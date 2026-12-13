#!/usr/bin/env node
// Reuse-draft generator for Loop Blog (Phase 2 of PROMOTION.md).
// Picks the latest Japanese post per category and writes a SHORT teaser
// draft (headings + lead + canonical link to the original) for Zenn/note
// style republication. Affiliate links are never copied; every draft is
// marked as a human-review draft: rewrite in your own words, add PR
// disclosure if needed, and post manually. No auto-posting.
// Usage: node scripts/make-reuse-drafts.js [--per-category N] [--categories a,b]
// Output: outputs/reuse/<slug>.md

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const outDir = path.join(root, 'outputs', 'reuse');
const args = process.argv.slice(2);
const opt = (name, def) => {
  const hit = args.find((a) => a.startsWith(`--${name}=`));
  return hit ? hit.split('=')[1] : def;
};
const perCategory = Number(opt('per-category', 1)) || 1;
const onlyCats = (opt('categories', '') || '').split(',').map((s) => s.trim()).filter(Boolean);
const SITE = 'https://lnd991.github.io/sns-affiliate-loop';

function frontMatter(text) {
  const m = text.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!m) return { fm: {}, body: text };
  const fm = {};
  for (const line of m[1].split(/\r?\n/)) {
    const kv = line.match(/^([A-Za-z_][\w-]*):\s*(.*)$/);
    if (kv) fm[kv[1]] = kv[2].trim().replace(/^"(.*)"$/, '$1');
  }
  return { fm, body: text.slice(m[0].length) };
}

const stripLinks = (s) => s.replace(/\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/<[^>]+>/g, '').trim();

const ja = [];
for (const f of fs.readdirSync(postsDir).filter((x) => x.endsWith('.md'))) {
  const text = fs.readFileSync(path.join(postsDir, f), 'utf8');
  const { fm, body } = frontMatter(text);
  if ((fm.lang || 'ja') !== 'ja') continue;
  const dm = f.match(/^(\d{4}-\d{2}-\d{2})-(.+)\.md$/);
  if (!dm) continue;
  ja.push({ file: f, date: dm[1], slug: dm[2], fm, body });
}
ja.sort((a, b) => b.date.localeCompare(a.date) || b.file.localeCompare(a.file));

const selected = [];
const counts = {};
for (const p of ja) {
  const cat = p.fm.category || '(none)';
  if (onlyCats.length && !onlyCats.includes(cat)) continue;
  counts[cat] = counts[cat] || 0;
  if (counts[cat] >= perCategory) continue;
  counts[cat]++;
  selected.push(p);
}

fs.mkdirSync(outDir, { recursive: true });
const today = new Date().toISOString().slice(0, 10);
for (const p of selected) {
  const headings = [...p.body.matchAll(/^##\s+(.+)$/gm)].map((m) => stripLinks(m[1])).slice(0, 6);
  const leadPara = p.body.split(/\r?\n\r?\n/).map((s) => s.trim()).find((s) => s && !s.startsWith('#') && !s.startsWith('---')) || '';
  const lead = stripLinks(leadPara).slice(0, 240);
  const canonical = SITE + (p.fm.permalink || `/${p.date.replace(/-/g, '/')}/${p.fm.translation_key || p.slug}/`);
  const draft = [
    '---',
    `title: "${(p.fm.title || p.slug).replace(/"/g, '')}（要約・チェックリスト版 下書き）"`,
    `source_url: ${canonical}`,
    `source_title: "${(p.fm.title || '').replace(/"/g, '')}"`,
    `category: ${p.fm.category || ''}`,
    `generated: ${today}`,
    'status: draft-needs-human-review',
    '---',
    '',
    '> ⚠️ これは再利用用の下書きです。自動投稿はしないでください。',
    '> 掲載前に自分の言葉で書き直し、出典（正本）へのリンクと、必要に応じてPR表記を確認してください。',
    '',
    '## この記事で扱うこと',
    '',
    ...headings.map((h) => `- ${h}`),
    '',
    '## 冒頭の要約（要リライト）',
    '',
    lead,
    '',
    '## 詳しくは正本で',
    '',
    `- [${p.fm.title || p.slug}](${canonical})`,
    '',
  ].join('\n');
  fs.writeFileSync(path.join(outDir, `${p.slug}.md`), draft);
  console.log(`draft: outputs/reuse/${p.slug}.md (${p.fm.category || '-'})`);
}
console.log(`selected: ${selected.length} posts (per-category=${perCategory})`);

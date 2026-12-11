#!/usr/bin/env node
/**
 * 翻訳カバレッジの確認。
 * 日本語記事ごとに、公開済み各言語の翻訳があるかを一覧する。
 *
 * 使い方:
 *   node scripts/translation-status.js                  # 言語別サマリー
 *   node scripts/translation-status.js --lang=bn        # bn の未翻訳記事を列挙
 *   node scripts/translation-status.js --lang=bn --limit=20
 *   node scripts/translation-status.js --json           # JSON 出力
 */
const fs = require('fs');
const path = require('path');

const root = path.join(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const localesFile = path.join(root, 'docs', '_data', 'locales.yml');

function readLocales() {
  const text = fs.readFileSync(localesFile, 'utf8').replace(/\r\n/g, '\n');
  const entries = [];
  let cur = null;
  for (const line of text.split('\n')) {
    const m = line.match(/^- code:\s*(\S+)/);
    if (m) {
      cur = { code: m[1], published: false };
      entries.push(cur);
      continue;
    }
    if (!cur) continue;
    const p = line.match(/^\s+published:\s*(true|false)/);
    if (p) cur.published = p[1] === 'true';
  }
  return entries;
}

function frontMatter(text) {
  const m = text.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!m) return {};
  const fm = {};
  for (const line of m[1].split(/\r?\n/)) {
    const kv = line.match(/^([A-Za-z_][\w-]*):\s*(.*)$/);
    if (kv) fm[kv[1]] = kv[2].trim().replace(/^"(.*)"$/, '$1');
  }
  return fm;
}

const files = fs.readdirSync(postsDir).filter((f) => f.endsWith('.md'));
const posts = files.map((f) => {
  const fm = frontMatter(fs.readFileSync(path.join(postsDir, f), 'utf8'));
  const base = f.replace(/\.md$/, '');
  const lang = fm.lang || 'ja';
  const dateMatch = base.match(/^(\d{4}-\d{2}-\d{2})-(.*)$/);
  const slug = dateMatch ? dateMatch[2] : base;
  return {
    file: f,
    lang,
    date: fm.date || (dateMatch ? dateMatch[1] : ''),
    translationKey: fm.translation_key || null,
    permalink: fm.permalink || null,
    slug,
  };
});

const jaPosts = posts.filter((p) => p.lang === 'ja');
const published = readLocales().filter((l) => l.published && l.code !== 'ja');

// 日本語記事の translation_key（なければスラッグ）で他言語版を照合する
function keyOf(p) {
  return p.translationKey || p.slug;
}

const byLang = {};
for (const loc of published) byLang[loc.code] = new Set();
for (const p of posts) {
  if (p.lang !== 'ja' && byLang[p.lang]) byLang[p.lang].add(keyOf(p));
}

const args = process.argv.slice(2);
const langArg = (args.find((a) => a.startsWith('--lang=')) || '').split('=')[1];
const limitArg = parseInt((args.find((a) => a.startsWith('--limit=')) || '').split('=')[1], 10);
const asJson = args.includes('--json');

const report = {};
for (const loc of published) {
  const have = byLang[loc.code];
  const missing = jaPosts.filter((p) => !have.has(keyOf(p)));
  report[loc.code] = { translated: jaPosts.length - missing.length, total: jaPosts.length, missing };
}

if (asJson) {
  const out = {};
  for (const [code, r] of Object.entries(report)) {
    out[code] = { translated: r.translated, total: r.total, missing: r.missing.map((p) => p.slug) };
  }
  console.log(JSON.stringify(out, null, 2));
} else if (langArg) {
  const r = report[langArg];
  if (!r) {
    console.error('未対応または未公開の言語です: ' + langArg);
    process.exit(1);
  }
  console.log(`[${langArg}] ${r.translated}/${r.total} 翻訳済み（未翻訳 ${r.missing.length}本）`);
  for (const p of r.missing.slice(0, limitArg > 0 ? limitArg : undefined)) {
    console.log(`- ${p.file} (${p.date})${p.translationKey ? '' : ' [translation_key 未設定]'}`);
  }
} else {
  console.log(`日本語記事: ${jaPosts.length}本`);
  for (const [code, r] of Object.entries(report)) {
    console.log(`${code}: ${r.translated}/${r.total}（未翻訳 ${r.missing.length}）`);
  }
}

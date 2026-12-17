const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const root = path.join(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const tracked = new Set(execSync('git ls-files docs/_posts', { cwd: root, encoding: 'utf8' }).split(/\r?\n/).map(l => path.basename(l)).filter(Boolean));

const LANG_SUFFIX = { 'zh-CN': 'zh', 'pt-BR': 'pt-br' };
function suffixFor(lang) { return LANG_SUFFIX[lang] || lang.toLowerCase(); }

const LINK = /\[([^\]]+)\]\(\/sns-affiliate-loop\/([a-zA-Z-]+)\/(\d{4})\/(\d{2})\/(\d{2})\/([a-z0-9-]+)\/\)/g;

let changed = 0;
let fixed = 0;
let removed = 0;

for (const file of tracked) {
  const p = path.join(postsDir, file);
  if (!fs.existsSync(p)) continue;
  let text = fs.readFileSync(p, 'utf8');
  const orig = text;

  text = text.replace(LINK, (whole, label, lang, y, m, d, slug) => {
    const date = `${y}-${m}-${d}`;
    const target = `${date}-${slug}-${suffixFor(lang)}.md`;
    if (tracked.has(target)) return whole; // リンク先が存在
    const ja = `${date}-${slug}.md`;
    if (tracked.has(ja)) {
      fixed++;
      return `[${label}](/sns-affiliate-loop/${y}/${m}/${d}/${slug}/)`;
    }
    removed++;
    return label; // 存在しないのでリンクを外す
  });

  if (text !== orig) {
    fs.writeFileSync(p, text, 'utf8');
    changed++;
  }
}

console.log(`changed: ${changed} files, retargeted to ja: ${fixed}, removed: ${removed}`);

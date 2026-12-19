// Repair posts whose front matter has an affiliate token merged into the
// image line (missing newline), e.g.:
//   image: /assets/img/post-066.svgaffiliate: true
//   image: "/assets/img/post-60068.svg"affiliate: true
// Inserts the missing newline. Idempotent; safe to re-run while a concurrent
// bulk editor is active. Scans ALL posts (every language) each run.
// Usage: node scripts/fix-merged-frontmatter.js
const fs = require('fs');
const path = require('path');
const POSTS = path.join(__dirname, '..', 'docs', '_posts');
const mergedRe = /(image:[^\r\n]*?\.(?:svg|png|jpe?g|gif|webp)["']?)(affiliate(?:_link|_advertiser)?:)/g;
let fixed = 0;
const byLang = {};
for (const f of fs.readdirSync(POSTS)) {
  if (!f.endsWith('.md')) continue;
  const p = path.join(POSTS, f);
  let text;
  try { text = fs.readFileSync(p, 'utf8'); } catch (e) { continue; }
  if (!mergedRe.test(text)) continue;
  const lm = text.slice(0, 4000).match(/^lang:\s*"?([^"\s]+)"?/m);
  const lang = lm ? lm[1] : 'ja';
  const before = text;
  text = text.replace(mergedRe, '$1\n$2');
  if (text !== before) {
    fs.writeFileSync(p, text, 'utf8');
    fixed++;
    byLang[lang] = (byLang[lang] || 0) + 1;
  }
}
console.log(`fixed: ${fixed} ${JSON.stringify(byLang)}`);

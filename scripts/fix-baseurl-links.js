const fs = require('fs');
const path = require('path');

const postsDir = path.join(__dirname, '..', 'docs', '_posts');
const files = fs.readdirSync(postsDir).filter(f => f.endsWith('.md'));
const langPrefix = /\]\(\/(am|ar|bn|de|en|es|fr|hi|id|it|ko|pt-BR|ru|tr|ur|zh-CN)\//;
let fixed = 0;

for (const file of files) {
  const p = path.join(postsDir, file);
  const text = fs.readFileSync(p, 'utf8');
  if (!langPrefix.test(text)) continue;
  const out = text.replace(/\]\(\/(am|ar|bn|de|en|es|fr|hi|id|it|ko|pt-BR|ru|tr|ur|zh-CN)\//g, '](/sns-affiliate-loop/$1/');
  if (out !== text) {
    fs.writeFileSync(p, out);
    fixed++;
    console.log('fixed:', file);
  }
}
console.log(`done: ${fixed} files`);

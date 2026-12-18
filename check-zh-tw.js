const fs = require('fs');
const path = require('path');
const postsDir = path.join('C:\\Users\\chi\\Downloads\\loop\\docs', '_posts');
const files = fs.readdirSync(postsDir)
  .filter((name) => name.endsWith('.md') && name.startsWith('2026-12-09-iteration-') && name.endsWith('-zh-TW.md'));

console.log(`Checking ${files.length} zh-TW files...\n`);

let totalErrors = 0;

for (const name of files) {
  const filePath = path.join(postsDir, name);
  const text = fs.readFileSync(filePath, 'utf8');
  
  // Check YAML front matter
  const fmMatch = text.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!fmMatch) {
    console.log(`${name}: MISSING YAML front matter`);
    totalErrors++;
    continue;
  }
  const front = fmMatch[1];
  
  // Check lang
  const langMatch = front.match(/^lang:\s*(\S+)/m);
  const lang = langMatch ? langMatch[1] : 'unknown';
  
  // Check reference section
  const refHeading = lang === 'zh-TW' ? '## 參考資料' : '## 参考资料';
  const refStart = body.indexOf(refHeading);
  
  // Check for 確認日付 vs 確認日期
  const hasOldDate = /確認日付/.test(text);
  const hasNewDate = /確認日期/.test(text);
  
  // Check internal links
  const internalLinkRe = /\]\(((?:https:\/\/lnd991\.github\.io)?\/sns-affiliate-loop\/[^)\s]*|\/[^)\s]*)\)/g;
  let linkMatch;
  let hasInternalLinks = false;
  while ((linkMatch = internalLinkRe.exec(text)) !== null) {
    hasInternalLinks = true;
    const rawLink = linkMatch[1];
  }
  
  // Check for affiliate fields in front matter
  const affiliateMatch = front.match(/affiliate\s*:.*/m);
  const affiliateLinkMatch = front.match(/affiliate_link\s*:.*/m);
  
  console.log(`${name}:`);
  console.log(`  lang: ${lang}`);
  console.log(`  has 確認日付: ${hasOldDate}`);
  console.log(`  has 確認日期: ${hasNewDate}`);
  console.log(`  has affiliate in fm: ${!!affiliateMatch}`);
  console.log(`  has affiliate_link in fm: ${!!affiliateLinkMatch}`);
  console.log(`  has internal links: ${hasInternalLinks}`);
  console.log();
  
  totalErrors += (hasOldDate ? 1 : 0) + (affiliateMatch ? 1 : 0) + (affiliateLinkMatch ? 1 : 0);
}

console.log(`Total issues: ${totalErrors}`);
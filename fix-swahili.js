const fs = require('fs');
const path = require('path');

const postsDir = 'C:/Users/chi/Downloads/loop/docs/_posts';
const files = fs.readdirSync(postsDir).filter(f => f.endsWith('-sw.md'));

for (const file of files) {
  const filepath = path.join(postsDir, file);
  let content = fs.readFileSync(filepath, 'utf8');
  
  // Remove BOM if present
  if (content.charCodeAt(0) === 0xFEFF) {
    content = content.slice(1);
  }
  
  // Normalize line endings to LF
  content = content.replace(/\r\n/g, '\n').replace(/\r/g, '\n');
  
  // Fix permalink in front matter: ensure it's /sw/ not /sns-affiliate-loop/sw/
  content = content.replace(/permalink:\s*\/sns-affiliate-loop\/sw\//g, 'permalink: /sw/');
  
  // Ensure internal links in body have /sns-affiliate-loop/ prefix
  content = content.replace(/\(\/sw\//g, '(/sns-affiliate-loop/sw/');
  
  // Convert links to non-existent articles to plain text
  const nonExistentSlugs = [
    'iteration-117-home-office-focus',
    'iteration-119-home-office-research',
    'iteration-121-home-office-knowledge',
    'iteration-115-home-office-freelance-business',
    'iteration-101-home-office-plants',
    'iteration-141-home-office-hp',
    'iteration-103-home-office-drawer-organization',
    'iteration-105-home-office-peripherals',
    'iteration-093-home-office-wrist-rest',
    'iteration-106-home-office-posture',
    'iteration-099-home-office-blue-light',
    'iteration-102-home-office-stretch',
    'iteration-100-home-office-pc-maintenance',
    'internet-contract-penalty-checklist'
  ];
  
  for (const slug of nonExistentSlugs) {
    const linkPattern = new RegExp(`\\[([^\\]]+)\\]\\(/sns-affiliate-loop/sw/\\d{4}/\\d{2}/\\d{2}/${slug}/\\)`, 'g');
    content = content.replace(linkPattern, '$1');
  }
  
  // Write with UTF-8 (no BOM) and LF endings
  fs.writeFileSync(filepath, content, { encoding: 'utf8' });
  console.log(`Fixed: ${file}`);
}

console.log('Done!');
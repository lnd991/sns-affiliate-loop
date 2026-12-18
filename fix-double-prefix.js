const fs = require('fs');
const path = require('path');

const postsDir = 'C:/Users/chi/Downloads/loop/docs/_posts';
const files = fs.readdirSync(postsDir).filter(f => f.endsWith('-sw.md'));

for (const file of files) {
  const filepath = path.join(postsDir, file);
  let content = fs.readFileSync(filepath, 'utf8');
  
  // Fix double /sns-affiliate-loop/ prefix in internal links
  content = content.replace(/\/sns-affiliate-loop\/sns-affiliate-loop\//g, '/sns-affiliate-loop/');
  
  // Write with UTF-8 (no BOM) and LF endings
  fs.writeFileSync(filepath, content, { encoding: 'utf8' });
  console.log(`Fixed double prefix: ${file}`);
}

console.log('Done!');
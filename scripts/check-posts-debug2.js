const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');

const files = fs.readdirSync(postsDir).filter((name) => name.endsWith('.md'));

for (const name of files) {
  if (!name.endsWith('-tr.md')) continue;
  
  const text = fs.readFileSync(path.join(postsDir, name), 'utf8');
  const match = text.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!match) {
    console.log(name, ': No front matter');
    continue;
  }
  const front = match[1];
  const body = text.slice(match[0].length);
  
  const field = (key) => {
    const m = front.match(new RegExp(`^${key}:\\s*(.*)$`, 'm'));
    return m ? m[1].trim().replace(/^"(.*)"$/, '$1') : '';
  };
  
  const lang = field('lang') || 'ja';
  if (lang !== 'tr') continue;
  
  const refHeading = '## Kaynaklar';
  const refStart = body.indexOf(refHeading);
  
  if (refStart < 0) {
    console.log('MISSING:', name);
    // Debug: show first 200 chars of body
    console.log('  Body start:', body.substring(0, 200).replace(/\n/g, '\\n'));
  }
}
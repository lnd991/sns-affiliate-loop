#!/usr/bin/env node
// Fix Persian articles: replace ``` with --- in front matter closing

const fs = require('fs');
const path = require('path');

const postsDir = path.join(__dirname, '..', 'docs', '_posts');

const faFiles = fs.readdirSync(postsDir)
  .filter(name => name.endsWith('-fa.md'))
  .sort();

let fixed = 0;
let checked = 0;

for (const filename of faFiles) {
  const filepath = path.join(postsDir, filename);
  const content = fs.readFileSync(filepath, 'utf8');
  
  // Check if front matter closes with ``` instead of ---
  const lines = content.split('\n');
  if (lines.length > 11 && lines[10].trim() === '```') {
    lines[10] = '---';
    const newContent = lines.join('\n');
    fs.writeFileSync(filepath, newContent, 'utf8');
    console.log(`Fixed: ${filename}`);
    fixed++;
  }
  checked++;
}

console.log(`\nChecked: ${checked} files, Fixed: ${fixed} files`);
const fs = require('fs');
const path = require('path');

const postsDir = 'C:/Users/chi/Downloads/loop/docs/_posts';
const allFiles = fs.readdirSync(postsDir).filter(f => f.endsWith('.md'));

// Language suffixes to exclude
const langSuffixes = ['-en', '-ar', '-zh', '-ko', '-fr', '-de', '-es', '-it', '-pt-br', '-ru', '-hi', '-bn', '-id', '-tr', '-ur', '-am', '-sw', '-pl', '-th', '-vi', '-zh-TW', '-fa', '-ha'];

// Japanese source articles (no language suffix)
const japaneseSources = allFiles.filter(f => {
  const base = f.replace('.md', '');
  return !langSuffixes.some(suffix => base.endsWith(suffix));
}).sort();

// Existing Swahili articles
const swahiliFiles = allFiles.filter(f => f.endsWith('-sw.md')).map(f => f.replace('-sw.md', '.md')).sort();

console.log('=== Japanese source articles ===');
japaneseSources.forEach((f, i) => console.log(`${i+1}. ${f}`));

console.log('\n=== Already translated to Swahili ===');
swahiliFiles.forEach((f, i) => console.log(`${i+1}. ${f}`));

// Find untranslated
const untranslated = japaneseSources.filter(f => !swahiliFiles.includes(f));

console.log('\n=== Untranslated (need Swahili) ===');
untranslated.forEach((f, i) => console.log(`${i+1}. ${f}`));

console.log(`\nTotal Japanese sources: ${japaneseSources.length}`);
console.log(`Already translated: ${swahiliFiles.length}`);
console.log(`Remaining: ${untranslated.length}`);

// Show next 50
console.log('\n=== Next 50 to translate ===');
untranslated.slice(0, 50).forEach((f, i) => console.log(`${i+1}. ${f}`));
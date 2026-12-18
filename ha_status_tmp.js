const fs = require('fs');
const path = require('path');
const postsDir = 'docs/_posts';
const files = fs.readdirSync(postsDir).filter(f => f.endsWith('.md'));
// done ha slugs: filename pattern YYYY-MM-DD-<slug>-ha.md
const doneFiles = files.filter(f => /-ha\.md$/.test(f)).sort();
const doneSlugs = new Set(doneFiles.map(f => {
  const m = f.match(/^\d{4}-\d{2}-\d{2}-(.+)-ha\.md$/);
  return m ? m[1] : f;
}));
console.log('HA done count:', doneFiles.length);
console.log('--- done files ---');
console.log(doneFiles.join('\n'));

// prompt target list: first occurrence per slug wins (top section lines 51-350, plus completed section duplicates)
const promptText = fs.readFileSync('prompts/23-i18n-ha-translation.md', 'utf8');
const lines = promptText.split(/\r?\n/);
const targetAll = [];
for (const l of lines) {
  const m = l.match(/^([a-z0-9-]+)\|(\d{4}\/\d{2}\/\d{2})$/);
  if (m) targetAll.push({ slug: m[1], date: m[2] });
}
// unique preserving first order
const seen = new Set();
const target = [];
for (const t of targetAll) {
  if (!seen.has(t.slug)) { seen.add(t.slug); target.push(t); }
}
console.log('\nPrompt unique target slugs:', target.length);
const remainingPrompt = target.filter(t => !doneSlugs.has(t.slug));
console.log('Remaining in prompt order:', remainingPrompt.length);
console.log('--- next 60 in PROMPT order ---');
remainingPrompt.slice(0, 60).forEach((t, i) => console.log((i+1) + '. ' + t.date + ' ' + t.slug));

// global japanese originals without lang suffix
const langSuffixes = ['-en','-zh-CN','-zh-tw','-ko','-fr','-es','-de','-it','-pt-BR','-ru','-ar','-hi','-bn','-th','-vi','-id','-tr','-pl','-fa','-sw','-ha','-am','-ur','-tl','-ne'];
function isLangFile(name) {
  const base = name.replace(/\.md$/, '');
  // japanese original: YYYY-MM-DD-slug.md where slug does not end with a lang suffix
  return langSuffixes.some(s => base.toLowerCase().endsWith(s.toLowerCase()));
}
const jpFiles = files.filter(f => /^\d{4}-\d{2}-\d{2}-.+\.md$/.test(f) && !isLangFile(f)).sort();
console.log('\nJP originals total:', jpFiles.length);
// mapping slug -> jp file (first by date)
const jpBySlug = new Map();
for (const f of jpFiles) {
  const m = f.match(/^(\d{4}-\d{2}-\d{2})-(.+)\.md$/);
  const slug = m[2];
  if (!jpBySlug.has(slug)) jpBySlug.set(slug, f);
}
const untranslatedGlobal = jpFiles.filter(f => {
  const m = f.match(/^(\d{4}-\d{2}-\d{2})-(.+)\.md$/);
  return !doneSlugs.has(m[2]);
}).sort();
console.log('Global untranslated JP files:', untranslatedGlobal.length);
console.log('--- first 60 global date/slug order ---');
untranslatedGlobal.slice(0, 60).forEach((f, i) => console.log((i+1) + '. ' + f));

// check next prompt candidates exist as JP files?
console.log('\n--- prompt-next-50 JP file existence ---');
const next50 = remainingPrompt.slice(0, 50);
for (const t of next50) {
  const d = t.date.replace(/\//g, '-');
  const expected = d + '-' + t.slug + '.md';
  console.log(t.slug + ' | expected ' + expected + ' | exists=' + fs.existsSync(path.join(postsDir, expected)) + ' | bySlug=' + (jpBySlug.get(t.slug) || 'MISSING'));
}
fs.writeFileSync('ha_next50.json', JSON.stringify(next50, null, 2), 'utf8');
console.log('\nwrote ha_next50.json');

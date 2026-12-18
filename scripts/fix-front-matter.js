const fs = require('fs');
const path = require('path');

const postsDir = path.join(__dirname, '..', 'docs', '_posts');

function parseFilename(filename) {
  // Expect format: YYYY-MM-DD-slug-ha.md
  const match = filename.match(/^(\d{4})-(\d{2})-(\d{2})-([a-z0-9-]+)-ha\.md$/);
  if (!match) return null;
  const [, year, month, day, slug] = match;
  return { year, month, day, slug };
}

function getFrontMatter(fileContent) {
  const lines = fileContent.split('\n');
  let i = 0;
  // Skip BOM if present
  if (lines[0].charCodeAt(0) === 0xFEFF) i++;
  // Find start of front matter
  while (i < lines.length && lines[i].trim() !== '---') i++;
  if (i >= lines.length) return null; // No front matter
  const start = i;
  i++; // skip first ---
  while (i < lines.length && lines[i].trim() !== '---') i++;
  if (i >= lines.length) return null; // No end
  const end = i;
  const yaml = lines.slice(start + 1, end).join('\n');
  return yaml;
}

function hasFrontMatter(fileContent) {
  return getFrontMatter(fileContent) !== null;
}

function addFrontMatter(fileContent, year, month, day, slug) {
  const datePart = `${year}/${month}/${day}`;
  const frontMatter = `---\nlang: ha\ntranslation_key: ${slug}\npermalink: /ha/${datePart}/${slug}/\ndate: ${year}-${month}-${day}\n---\n`;
  return frontMatter + fileContent;
}

function processFile(filePath) {
  const content = fs.readFileSync(filePath, 'utf8');
  if (hasFrontMatter(content)) {
    console.log(`✓ ${path.basename(filePath)} already has front matter`);
    return;
  }
  const filename = path.basename(filePath);
  const parsed = parseFilename(filename);
  if (!parsed) {
    console.error(`⚠ ${filename} does not match expected filename pattern`);
    return;
  }
  const newContent = addFrontMatter(content, parsed.year, parsed.month, parsed.day, parsed.slug);
  fs.writeFileSync(filePath, newContent, 'utf8');
  console.log(`✓ Added front matter to ${filename}`);
}

fs.readdirSync(postsDir)
  .filter(f => f.endsWith('.ha.md'))
  .forEach(file => {
    processFile(path.join(postsDir, file));
  });
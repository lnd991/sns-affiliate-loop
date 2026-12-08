#!/usr/bin/env node
// Static checks for published posts. No network, no dependencies.
// Usage: node scripts/check-posts.js

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const editorialPath = path.join(root, 'docs', '_data', 'editorial.yml');

const failures = [];
const notes = [];

function fail(file, message) {
  failures.push(`${file}: ${message}`);
}

if (!fs.existsSync(editorialPath)) {
  console.error('Error: docs/_data/editorial.yml not found.');
  process.exit(1);
}

const categories = new Set(
  fs
    .readFileSync(editorialPath, 'utf8')
    .split(/\r?\n/)
    .map((line) => line.match(/^\s*-\s*key:\s*([a-z0-9-]+)\s*$/))
    .filter(Boolean)
    .map((m) => m[1])
);

if (categories.size === 0) {
  console.error('Error: no categories found in editorial.yml.');
  process.exit(1);
}

const files = fs.readdirSync(postsDir).filter((name) => name.endsWith('.md'));
if (files.length === 0) {
  console.error('Error: no posts found.');
  process.exit(1);
}

for (const name of files) {
  const text = fs.readFileSync(path.join(postsDir, name), 'utf8');
  const match = text.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?/);
  if (!match) {
    fail(name, 'missing YAML front matter');
    continue;
  }
  const front = match[1];
  const body = text.slice(match[0].length);

  const field = (key) => {
    const m = front.match(new RegExp(`^${key}:\\s*(.*)$`, 'm'));
    return m ? m[1].trim().replace(/^"(.*)"$/, '$1') : '';
  };

  const title = field('title');
  const description = field('description');
  const category = field('category');
  const date = field('date');
  const image = field('image');

  if (!title) fail(name, 'missing title');
  if (!description) fail(name, 'missing description');
  if (!date) fail(name, 'missing date');
  if (!category) {
    fail(name, 'missing category');
  } else if (!categories.has(category)) {
    fail(name, `category "${category}" is not defined in editorial.yml`);
  }

  if (image) {
    const imagePath = path.join(root, 'docs', image.replace(/^\//, ''));
    if (!fs.existsSync(imagePath)) fail(name, `image not found: ${image}`);
  } else {
    notes.push(`${name}: no image (fallback cover will be used)`);
  }

  if (/^affiliate:\s*true\s*$/m.test(front) || /^affiliate_link:/m.test(front)) {
    fail(name, 'affiliate field present without recorded ad approval (see ADS.md)');
  }

  for (const marker of ['## Article', '## Review', '## Draft']) {
    if (new RegExp(`^${marker}\\s*$`, 'm').test(body)) {
      fail(name, `draft marker "${marker}" leaked into published body`);
    }
  }

  if (/\b(TODO|TBD)\b/.test(text) || /プレースホルダー|placeholder/i.test(text)) {
    fail(name, 'unresolved placeholder text');
  }

  const refStart = body.indexOf('## 参考資料');
  if (refStart < 0) {
    fail(name, 'missing "## 参考資料" section');
    continue;
  }
  const refEnd = body.indexOf('\n## ', refStart + 1);
  const refSection = body.slice(refStart, refEnd < 0 ? body.length : refEnd);
  const refLines = refSection
    .split(/\r?\n/)
    .filter((line) => /^\s*-\s+/.test(line) && /https?:\/\//.test(line));

  if (refLines.length === 0) {
    fail(name, 'reference section has no source URLs');
    continue;
  }

  for (const line of refLines) {
    const urls = line.match(/https?:\/\/[^\s<>]+/g) || [];
    const clickable = /<https?:\/\/[^>]+>|\]\(https?:\/\/[^)]+\)/.test(line);
    if (!clickable) {
      fail(name, `reference URL is not a Markdown link: ${urls[0] || line.slice(0, 60)}`);
    }
    if (!/確認日:\s*\d{4}-\d{2}-\d{2}/.test(line)) {
      fail(name, `reference line lacks a checked date: ${urls[0] || line.slice(0, 60)}`);
    }
  }
}

const summary = `Checked ${files.length} posts, ${categories.size} categories.`;
if (notes.length > 0 && process.env.VERBOSE === 'true') {
  for (const note of notes) console.log(`note: ${note}`);
}

if (failures.length > 0) {
  console.error(`${failures.length} problem(s) found.`);
  for (const item of failures) console.error(`- ${item}`);
  process.exit(1);
}

console.log(`${summary} All checks passed.`);

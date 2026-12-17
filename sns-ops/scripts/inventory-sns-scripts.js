#!/usr/bin/env node
'use strict';

const fs = require('fs');
const path = require('path');

const snsRoot = path.resolve(__dirname, '..');
const repoRoot = path.resolve(snsRoot, '..');
const ROOT_PATTERN = /^(sns|social|browser_poster|setup_social|ig_upload|upload_video|gen_upload|send_base64|test_file_upload|content_generator|free_ai)/i;
const WORKFLOW_DIRS = ['youtube-workflow', 'instagram-workflow', 'tiktok-workflow'];

function describe(name) {
  if (/^sns_auto_post\.py$/.test(name)) return 'browser-automation posting (browse MCP)';
  if (/^sns_auto_post_standalone\.py$/.test(name)) return 'browser-automation posting (Playwright/CDP)';
  if (/^sns_auto_post_final\.js$/.test(name)) return 'browser-automation posting (JS, browse MCP)';
  if (/^sns_auto_poster\.py$/.test(name)) return 'orchestrator: generate content then post to multiple platforms';
  if (/^social_poster\.py$/.test(name)) return 'API posting: instagrapi / tiktok_uploader / YouTube API';
  if (/^browser_poster\.py$/.test(name)) return 'browser posting helper class';
  if (/^setup_social\.py$/.test(name)) return 'credential/config setup helper';
  if (/^content_generator\.py$/.test(name)) return 'SNS content generation';
  if (/^free_ai\.py$/.test(name)) return 'free AI client used by social_poster';
  if (/^social_config\.json$/.test(name)) return 'credential config (placeholders; never print secrets)';
  if (/^tiktok_cookies\.json$/.test(name)) return 'cookie file (secret; never print)';
  if (/upload|base64/i.test(name)) return 'upload/encoding helper';
  return 'SNS-related script';
}

function statLine(fullPath) {
  const st = fs.statSync(fullPath);
  return {
    bytes: st.size,
    modified: st.mtime.toISOString().slice(0, 19).replace('T', ' ')
  };
}

const rows = [];
for (const name of fs.readdirSync(repoRoot)) {
  const full = path.join(repoRoot, name);
  if (!fs.statSync(full).isFile() || !ROOT_PATTERN.test(name)) continue;
  const st = statLine(full);
  rows.push({ type: 'file', path: name, ...st, note: describe(name) });
}

for (const dir of WORKFLOW_DIRS) {
  const full = path.join(repoRoot, dir);
  if (!fs.existsSync(full) || !fs.statSync(full).isDirectory()) continue;
  const files = fs.readdirSync(full).filter((n) => fs.statSync(path.join(full, n)).isFile());
  rows.push({
    type: 'dir',
    path: `${dir}/`,
    bytes: '',
    modified: fs.statSync(full).mtime.toISOString().slice(0, 19).replace('T', ' '),
    note: `${files.length} files; API workflow (not modified)`
  });
}

for (const dir of ['docs', 'drafts/sns']) {
  const full = path.join(repoRoot, dir);
  if (!fs.existsSync(full)) continue;
  for (const name of fs.readdirSync(full)) {
    const p = path.join(full, name);
    if (!fs.statSync(p).isFile() || !/SNS/i.test(name)) continue;
    const st = statLine(p);
    rows.push({ type: 'file', path: `${dir}/${name}`, ...st, note: 'SNS spec/queue/tracker asset (not modified)' });
  }
}

console.log('# Existing SNS scripts and assets (inventory only)');
console.log('');
console.log(`Repository: ${repoRoot}`);
console.log('');
console.log('| Type | Path | Bytes | Modified | Note |');
console.log('|---|---|---|---|---|');
for (const row of rows) {
  console.log(`| ${row.type} | \`${row.path}\` | ${row.bytes} | ${row.modified} | ${row.note} |`);
}
console.log('');
console.log('No file in this inventory was modified by the inventory.');

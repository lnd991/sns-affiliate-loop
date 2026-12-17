#!/usr/bin/env node
'use strict';

const fs = require('fs');
const path = require('path');
const { validateQueue } = require('../lib/gate');

const snsRoot = path.resolve(__dirname, '..');
const repoRoot = path.resolve(snsRoot, '..');
const args = process.argv.slice(2);
const arg = (name, fallback) => {
  const found = args.find((a) => a.startsWith(`--${name}=`));
  return found ? found.slice(name.length + 3) : fallback;
};

const queuePath = path.resolve(arg('queue', path.join(snsRoot, 'queue', '3day-dryrun.json')));
const logPath = path.resolve(arg('log', path.join(snsRoot, 'log', 'post-log.csv')));
const postsDir = path.resolve(arg('posts', path.join(repoRoot, 'docs', '_posts')));
const outDir = path.resolve(arg('out', path.join(snsRoot, 'out')));
const configPath = path.join(snsRoot, 'config', 'platforms.json');

const queue = JSON.parse(fs.readFileSync(queuePath, 'utf8'));
const platformsConfig = JSON.parse(fs.readFileSync(configPath, 'utf8'));
const result = validateQueue(queue, { postsDir, platformsConfig, logPath });

const byPlatform = {};
const byDay = {};
const byPattern = {};
const byIntent = {};
for (const entry of result.entries) {
  byPlatform[entry.platform] = (byPlatform[entry.platform] || 0) + 1;
  byDay[entry.day] = (byDay[entry.day] || 0) + 1;
  byPattern[entry.titlePattern] = (byPattern[entry.titlePattern] || 0) + 1;
  byIntent[entry.intent] = (byIntent[entry.intent] || 0) + 1;
}

const report = {
  generatedAt: new Date().toISOString(),
  mode: 'dry-run-only',
  posted: false,
  queuePath,
  logPath,
  postsDir,
  verdict: result.ok ? 'PASS' : 'FAIL',
  summary: {
    entries: result.entries.length,
    byPlatform,
    byDay,
    byPattern,
    byIntent,
    errors: result.errors.length,
    warnings: result.warnings.length
  },
  errors: result.errors,
  warnings: result.warnings,
  entries: result.entries.map((entry) => ({
    id: entry.id,
    day: entry.day,
    platform: entry.platform,
    articleSlug: entry.articleSlug,
    postType: entry.postType,
    utmContent: entry.utmContent,
    titlePattern: entry.titlePattern,
    patternLabel: entry.patternLabel,
    intent: entry.intent,
    selection_reason: entry.selection_reason,
    title: entry.title,
    hook: entry.hook,
    detail: entry.detail,
    utmUrl: entry.utmUrl,
    errors: entry.errors
  }))
};

fs.mkdirSync(outDir, { recursive: true });
const jsonPath = path.join(outDir, 'dry-run-report.json');
const mdPath = path.join(outDir, 'dry-run-report.md');
fs.writeFileSync(jsonPath, `${JSON.stringify(report, null, 2)}\n`, 'utf8');

const md = [];
md.push('# SNS 3-day dry run report');
md.push('');
md.push(`- Generated: ${report.generatedAt}`);
md.push('- Mode: **dry run only** (no post was made)');
md.push(`- Queue: \`${queuePath}\``);
md.push(`- Log: \`${logPath}\``);
md.push(`- Verdict: **${report.verdict}**`);
md.push(`- Entries: ${report.summary.entries} / errors: ${report.summary.errors} / warnings: ${report.summary.warnings}`);
md.push('');
md.push('## Per-platform count');
md.push('');
md.push('| Platform | Entries |');
md.push('|---|---|');
for (const [platform, count] of Object.entries(byPlatform)) md.push(`| ${platform} | ${count} |`);
md.push('');
md.push('## Per-day count');
md.push('');
md.push('| Day | Entries |');
md.push('|---|---|');
for (const [day, count] of Object.entries(byDay)) md.push(`| ${day} | ${count} |`);
md.push('');
md.push('## Entries');
md.push('');
md.push('| Day | Platform | Pattern | Intent | Article | Title | Hook (2s) |');
md.push('|---|---|---|---|---|---|---|');
for (const entry of report.entries) {
  const cell = (value) => String(value || '').replace(/\|/g, '\\|');
  md.push(`| ${cell(entry.day)} | ${cell(entry.platform)} | ${cell(entry.patternLabel)} | ${cell(entry.intent)} | ${cell(entry.articleSlug)} | ${cell(entry.title)} | ${cell(entry.hook)} |`);
}
md.push('');
md.push('## Details, UTM and selection reason');
for (const entry of report.entries) {
  md.push('');
  md.push(`### ${entry.id}`);
  md.push('');
  md.push(`- UTM: ${entry.utmUrl || '(none)'}`);
  md.push(`- Detail: ${entry.detail}`);
  md.push(`- Selection reason: ${entry.selection_reason}`);
}
if (result.errors.length) {
  md.push('');
  md.push('## Errors');
  md.push('');
  for (const error of result.errors) md.push(`- ${error}`);
}
if (result.warnings.length) {
  md.push('');
  md.push('## Warnings');
  md.push('');
  for (const warning of result.warnings) md.push(`- ${warning}`);
}
fs.writeFileSync(mdPath, `${md.join('\n')}\n`, 'utf8');

console.log('DRY RUN ONLY - no post was made.');
console.log(`entries=${report.summary.entries} platforms=${JSON.stringify(byPlatform)} days=${JSON.stringify(byDay)} patterns=${JSON.stringify(byPattern)} intents=${JSON.stringify(byIntent)}`);
console.log(`verdict=${report.verdict} errors=${report.summary.errors} warnings=${report.summary.warnings}`);
console.log(`report: ${mdPath}`);
process.exit(result.ok ? 0 : 1);

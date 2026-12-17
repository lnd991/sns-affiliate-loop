#!/usr/bin/env node
'use strict';

const fs = require('fs');
const path = require('path');
const { validateLogEntry } = require('../lib/gate');
const { appendLog } = require('../lib/log');

const snsRoot = path.resolve(__dirname, '..');
const args = process.argv.slice(2);
const arg = (name, fallback) => {
  const found = args.find((a) => a.startsWith(`--${name}=`));
  return found ? found.slice(name.length + 3) : fallback;
};
const has = (name) => args.includes(`--${name}`);

const logPath = path.resolve(arg('log', path.join(snsRoot, 'log', 'post-log.csv')));
const configPath = path.join(snsRoot, 'config', 'platforms.json');
const platformsConfig = JSON.parse(fs.readFileSync(configPath, 'utf8'));

let entry;
if (arg('file')) {
  entry = JSON.parse(fs.readFileSync(path.resolve(arg('file')), 'utf8'));
} else if (arg('entry')) {
  entry = JSON.parse(arg('entry'));
} else {
  console.error('Usage: node sns-ops/scripts/append-log.js --entry=<json> [--dry-run]');
  console.error('   or: node sns-ops/scripts/append-log.js --file=<entry.json> [--dry-run]');
  process.exit(1);
}

entry.logged_at = entry.logged_at || new Date().toISOString();
const check = validateLogEntry(entry, { platformsConfig, logPath });
if (!check.ok) {
  for (const error of check.errors) console.error(`ERROR ${error}`);
  process.exit(1);
}

if (has('dry-run')) {
  console.log('DRY RUN - log entry is valid but was not appended.');
  console.log(JSON.stringify(entry, null, 2));
  process.exit(0);
}

const row = appendLog(logPath, entry);
console.log(`appended to ${logPath}`);
console.log(row.join(','));

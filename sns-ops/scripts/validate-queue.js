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
const configPath = path.join(snsRoot, 'config', 'platforms.json');

const queue = JSON.parse(fs.readFileSync(queuePath, 'utf8'));
const platformsConfig = JSON.parse(fs.readFileSync(configPath, 'utf8'));
const result = validateQueue(queue, { postsDir, platformsConfig, logPath });

console.log(`queue: ${queuePath}`);
console.log(`log:   ${logPath}`);
console.log(`entries: ${result.entries.length}`);
for (const warning of result.warnings) console.log(`WARN  ${warning}`);
for (const error of result.errors) console.log(`ERROR ${error}`);
console.log(result.ok ? 'RESULT: PASS' : 'RESULT: FAIL');
process.exit(result.ok ? 0 : 1);

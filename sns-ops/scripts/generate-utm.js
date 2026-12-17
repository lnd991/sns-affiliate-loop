#!/usr/bin/env node
'use strict';

const fs = require('fs');
const path = require('path');
const { generateEntryUtm } = require('../lib/utm');
const { validateQueue } = require('../lib/gate');

const snsRoot = path.resolve(__dirname, '..');
const repoRoot = path.resolve(snsRoot, '..');
const args = process.argv.slice(2);
const arg = (name, fallback) => {
  const found = args.find((a) => a.startsWith(`--${name}=`));
  return found ? found.slice(name.length + 3) : fallback;
};

const postsDir = path.resolve(arg('posts', path.join(repoRoot, 'docs', '_posts')));
const configPath = path.join(snsRoot, 'config', 'platforms.json');
const platformsConfig = JSON.parse(fs.readFileSync(configPath, 'utf8'));

const queuePath = arg('queue');
if (queuePath) {
  const queue = JSON.parse(fs.readFileSync(path.resolve(queuePath), 'utf8'));
  const logPath = path.resolve(arg('log', path.join(snsRoot, 'log', 'post-log.csv')));
  const result = validateQueue(queue, { postsDir, platformsConfig, logPath });
  for (const entry of result.entries) {
    console.log(`${entry.id}\t${entry.platform}\t${entry.utmUrl || '(UTM generation failed)'}`);
  }
  process.exit(result.ok ? 0 : 1);
}

const slug = arg('slug');
const platform = arg('platform');
const content = arg('content');
if (!slug || !platform || !content) {
  console.error('Usage: node sns-ops/scripts/generate-utm.js --slug=<article-slug> --platform=<youtube|instagram|tiktok> --content=<utm_content>');
  console.error('   or: node sns-ops/scripts/generate-utm.js --queue=sns-ops/queue/3day-dryrun.json');
  process.exit(1);
}

try {
  const result = generateEntryUtm({ articleSlug: slug, platform, utmContent: content }, { postsDir, platformsConfig });
  console.log(result.url);
} catch (error) {
  console.error(`ERROR ${error.message}`);
  process.exit(1);
}

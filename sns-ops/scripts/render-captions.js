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
const outDir = path.resolve(arg('out', path.join(snsRoot, 'captions')));
const configPath = path.join(snsRoot, 'config', 'platforms.json');

const queue = JSON.parse(fs.readFileSync(queuePath, 'utf8'));
const platformsConfig = JSON.parse(fs.readFileSync(configPath, 'utf8'));
const result = validateQueue(queue, { postsDir, platformsConfig, logPath });
if (!result.ok) {
  for (const error of result.errors) console.error(`ERROR ${error}`);
  process.exit(1);
}

fs.mkdirSync(outDir, { recursive: true });
const index = [];

for (const entry of result.entries) {
  const articlePath = path.join(postsDir, entry.articleFile);
  const article = fs.readFileSync(articlePath, 'utf8');
  const hasAffiliate = /^affiliate_link:\s*\S+/m.test(article);
  const cta = entry.platform === 'youtube'
    ? '概要欄のURLからどうぞ。'
    : 'キャプションのURLからどうぞ。';
  const lines = [
    entry.hook,
    '',
    entry.detail,
    '',
    cta,
    `記事はこちら: ${entry.utmUrl}`
  ];
  lines.push('', `PR：広告を含む場合があります。#PR${hasAffiliate ? '（リンク先の記事にはアフィリエイト広告を含みます）' : ''}`);
  const caption = `${lines.join('\n')}\n`;

  const platformConfig = platformsConfig.platforms[entry.platform] || {};
  if (platformConfig.captionMax && caption.length > platformConfig.captionMax) {
    console.error(`ERROR ${entry.id}: caption is ${caption.length} chars; ${platformConfig.captionMax} max`);
    process.exit(1);
  }

  const file = path.join(outDir, `${entry.id}.txt`);
  fs.writeFileSync(file, caption, 'utf8');
  index.push({
    id: entry.id,
    day: entry.day,
    platform: entry.platform,
    articleSlug: entry.articleSlug,
    intent: entry.intent,
    titlePattern: entry.titlePattern,
    hook: entry.hook,
    utmUrl: entry.utmUrl,
    hasAffiliate,
    prDisclosure: `PR：広告を含む場合があります。#PR${hasAffiliate ? '（リンク先の記事にはアフィリエイト広告を含みます）' : ''}`,
    captionChars: caption.length,
    captionPath: path.relative(repoRoot, file).replace(/\\/g, '/')
  });
}

fs.writeFileSync(path.join(outDir, 'index.json'), `${JSON.stringify(index, null, 2)}\n`, 'utf8');
for (const row of index) {
  console.log(`${row.id}\t${row.platform}\tchars=${row.captionChars}\tPR=${row.hasAffiliate ? 'yes' : 'no'}\t${row.captionPath}`);
}

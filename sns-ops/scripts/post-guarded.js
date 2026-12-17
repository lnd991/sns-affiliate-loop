#!/usr/bin/env node
'use strict';

// Guarded posting wrapper.
// - reads one queue entry
// - enforces the queue gate (1/day/platform, UTM, duplicates, log)
// - checks the caption and video
// - calls a pluggable adapter command (no posting by default)
// - stops on warning/login/2FA/identity/CAPTCHA signals
// - never retries automatically
// - appends the result to the append-only log
//
// The adapter receives these placeholders:
//   {id} {platform} {file} {captionFile} {title} {hook} {utm}
// Example:
//   --adapter="python sns_auto_post_standalone.py {platform} {file} {captionFile}"
//
// `sns_auto_post.py` itself needs Code Mode browse tools, so it cannot run as a
// plain scheduled shell command. The standalone browser script is the runnable
// equivalent; this wrapper stays adapter-agnostic.

const fs = require('fs');
const path = require('path');
const { spawnSync, execFileSync } = require('child_process');
const { validateQueue, validateLogEntry } = require('../lib/gate');
const { appendLog } = require('../lib/log');

const snsRoot = path.resolve(__dirname, '..');
const repoRoot = path.resolve(snsRoot, '..');
const args = process.argv.slice(2);
const arg = (name, fallback) => {
  const found = args.find((a) => a.startsWith(`--${name}=`));
  return found ? found.slice(name.length + 3) : fallback;
};
const has = (name) => args.includes(`--${name}`);

const id = arg('id');
const queuePath = path.resolve(arg('queue', path.join(snsRoot, 'queue', '3day-dryrun.json')));
const logPath = path.resolve(arg('log', path.join(snsRoot, 'log', 'post-log.csv')));
const postsDir = path.resolve(arg('posts', path.join(repoRoot, 'docs', '_posts')));
const captionsDir = path.resolve(arg('captions', path.join(snsRoot, 'captions')));
const assetsPath = path.resolve(arg('assets', path.join(snsRoot, 'video-assets.json')));
const configPath = path.join(snsRoot, 'config', 'platforms.json');
const adapter = arg('adapter');
const execute = has('execute');
const skipMediaCheck = has('skip-media-check');
const verifyUrl = has('verify-url');
const timeoutMs = Number(arg('timeout-ms', '600000'));

const STOP_PATTERNS = [
  { re: /\bCAPTCHA\b/i, label: 'CAPTCHA' },
  { re: /二段階認証|2段階認証|\b2FA\b/i, label: '2段階認証' },
  { re: /本人確認|identity verification/i, label: '本人確認' },
  { re: /ログイン(画面|が必要|してください)|sign in to continue/i, label: 'ログイン確認' },
  { re: /警告|ポリシー違反|community guidelines/i, label: '警告' },
  { re: /投稿制限|アカウント制限|action.?block|checkpoint|challenge required/i, label: '投稿制限/チャレンジ' }
];

function fail(message, extra = {}) {
  console.log(JSON.stringify({ status: 'error', message, ...extra }, null, 2));
  process.exit(1);
}

function resolveRepoPath(value) {
  return path.isAbsolute(value) ? value : path.resolve(repoRoot, value);
}

function fillTemplate(template, vars) {
  return template.replace(/\{(\w+)\}/g, (match, key) => (vars[key] === undefined ? match : vars[key]));
}

function probeVideo(file) {
  const out = execFileSync('ffprobe', [
    '-v', 'error', '-select_streams', 'v:0',
    '-show_entries', 'stream=width,height,duration',
    '-of', 'json', file
  ]);
  const stream = JSON.parse(String(out)).streams[0];
  return { width: Number(stream.width), height: Number(stream.height), duration: Number(stream.duration) };
}

function extractPostedUrl(output) {
  const lines = String(output || '').split(/\r?\n/).filter(Boolean);
  for (let i = lines.length - 1; i >= 0; i -= 1) {
    try {
      const value = JSON.parse(lines[i]);
      if (value && (value.posted_url || value.url)) return value.posted_url || value.url;
    } catch {
      // not JSON
    }
  }
  const urls = String(output || '').match(/https?:\/\/[^\s"'<>）)]+/g);
  return urls ? urls[urls.length - 1] : null;
}

function stopSignal(output) {
  return STOP_PATTERNS.find((item) => item.re.test(String(output || ''))) || null;
}

function makeRow(entry, slot, overrides = {}) {
  return {
    logged_at: new Date().toISOString(),
    record_type: 'post',
    post_id: entry.id,
    day: slot,
    platform: entry.platform,
    article_slug: entry.articleSlug,
    utm_url: entry.utmUrl,
    posted_url: '',
    title: entry.title,
    hook: entry.hook,
    status: 'posted',
    note: '',
    ...overrides
  };
}

async function main() {
  if (!id) fail('--id is required');

  const queue = JSON.parse(fs.readFileSync(queuePath, 'utf8'));
  const platformsConfig = JSON.parse(fs.readFileSync(configPath, 'utf8'));
  const assets = JSON.parse(fs.readFileSync(assetsPath, 'utf8'));
  const validation = validateQueue(queue, { postsDir, platformsConfig, logPath });
  const entry = validation.entries.find((item) => item.id === id);
  if (!entry) fail(`queue entry not found: ${id}`);
  if (entry.errors.length) fail('queue entry failed validation', { errors: entry.errors });

  const slot = entry.date || entry.day;
  const captionFile = path.join(captionsDir, `${id}.txt`);
  if (!fs.existsSync(captionFile)) fail(`caption not found: ${captionFile}`);

  const videoFile = resolveRepoPath(arg('video', assets[id] || ''));
  if (!videoFile || !fs.existsSync(videoFile)) fail(`video not found for ${id}: ${videoFile}`);

  let media = null;
  if (!skipMediaCheck) {
    media = probeVideo(videoFile);
    if (['instagram', 'tiktok'].includes(entry.platform) && media.height <= media.width) {
      fail('Instagram/TikTok need a vertical video', { video: videoFile, media });
    }
  }

  const plan = {
    status: 'planned',
    id,
    date: slot,
    platform: entry.platform,
    article: entry.articleSlug,
    title: entry.title,
    hook: entry.hook,
    utm: entry.utmUrl,
    captionFile,
    videoFile,
    media,
    adapter: adapter || null,
    execute
  };

  if (!execute) {
    console.log(JSON.stringify(plan, null, 2));
    return;
  }
  if (!adapter) fail('--adapter is required with --execute');

  const caption = fs.readFileSync(captionFile, 'utf8');
  const command = fillTemplate(adapter, {
    id,
    platform: entry.platform,
    file: videoFile,
    captionFile,
    title: entry.title,
    hook: entry.hook,
    utm: entry.utmUrl
  });

  const run = spawnSync(command, {
    shell: true,
    cwd: repoRoot,
    encoding: 'utf8',
    timeout: timeoutMs,
    maxBuffer: 10 * 1024 * 1024
  });
  const output = `${run.stdout || ''}\n${run.stderr || ''}`.trim();
  const postedUrl = extractPostedUrl(output);
  const stop = stopSignal(output);

  if (stop) {
    const row = makeRow(entry, slot, postedUrl
      ? { status: 'posted', posted_url: postedUrl, note: `stopped: ${stop.label}; URL found, do not retry` }
      : { status: 'failed', note: `stopped: ${stop.label}; no URL, check before retry` });
    appendLog(logPath, row);
    console.log(JSON.stringify({ status: 'stopped', reason: stop.label, postedUrl, output: output.slice(-2000) }, null, 2));
    process.exit(2);
  }

  if (run.status !== 0) {
    const row = makeRow(entry, slot, postedUrl
      ? { status: 'posted', posted_url: postedUrl, note: 'adapter failed but URL found; manual verify, do not retry' }
      : { status: 'failed', note: 'adapter failed; no URL found, check the account before retry' });
    appendLog(logPath, row);
    console.log(JSON.stringify({ status: 'failed', exitCode: run.status, postedUrl, output: output.slice(-2000) }, null, 2));
    process.exit(1);
  }

  if (!postedUrl) {
    console.log(JSON.stringify({
      status: 'needs-manual-check',
      message: 'adapter succeeded but no post URL was found; not logging a posted row and not retrying',
      output: output.slice(-2000)
    }, null, 2));
    process.exit(3);
  }

  let verification = null;
  if (verifyUrl) {
    try {
      const response = await fetch(postedUrl, { method: 'HEAD', signal: AbortSignal.timeout(10000) });
      verification = `HTTP ${response.status}`;
    } catch (error) {
      verification = `verify failed: ${error.message}`;
    }
  }

  const row = makeRow(entry, slot, {
    status: 'posted',
    posted_url: postedUrl,
    note: verification ? `url check: ${verification}` : ''
  });
  const logCheck = validateLogEntry(row, { platformsConfig, logPath });
  if (!logCheck.ok) fail('log row failed validation', { errors: logCheck.errors, row });
  appendLog(logPath, row);

  console.log(JSON.stringify({ status: 'posted', postedUrl, verification, log: logPath }, null, 2));
}

main().catch((error) => fail(error.message, { stack: error.stack }));

'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { spawnSync } = require('child_process');

const { validateQueue, validateLogEntry } = require('../lib/gate');
const { generateEntryUtm } = require('../lib/utm');
const { LOG_HEADER, csvRow, ensureLogFile, readLog, appendLog } = require('../lib/log');
const { validateTitle } = require('../lib/title');

const snsRoot = path.resolve(__dirname, '..');
const repoRoot = path.resolve(snsRoot, '..');
const postsDir = path.join(repoRoot, 'docs', '_posts');
const platformsConfig = JSON.parse(fs.readFileSync(path.join(snsRoot, 'config', 'platforms.json'), 'utf8'));

const tempDirs = [];
test.after(() => {
  for (const dir of tempDirs) fs.rmSync(dir, { recursive: true, force: true });
});

function tempDir() {
  const base = fs.existsSync('R:\\Temp\\opencode') ? 'R:\\Temp\\opencode' : os.tmpdir();
  const dir = fs.mkdtempSync(path.join(base, 'sns-ops-test-'));
  tempDirs.push(dir);
  return dir;
}

function makeLog(dir, rows = []) {
  const logPath = path.join(dir, 'post-log.csv');
  const lines = [csvRow(LOG_HEADER), ...rows.map((row) => csvRow(LOG_HEADER.map((name) => row[name] || '')))];
  fs.writeFileSync(logPath, `${lines.join('\n')}\n`, 'utf8');
  return logPath;
}

function baseEntry(overrides = {}) {
  return {
    id: 'e1',
    day: 'day-1',
    platform: 'youtube',
    articleSlug: 'monitor-arm-checklist',
    postType: 'short',
    utmContent: 'description',
    titlePattern: 'failure-avoidance',
    problem: 'モニターアームが自分の環境に合うか分からない',
    failure: '画面サイズ・重さ・VESA規格を見ずに買って後悔',
    conclusion: '取り付け前に確認すれば合わない製品を避けられる',
    hook: 'モニターアームは買う前に規格を見ます。',
    selection_reason: 'テスト用の選定理由。',
    intent: '高',
    ...overrides
  };
}

function queue(entries) {
  return { version: 2, days: ['day-1', 'day-2', 'day-3'], entries };
}

test('the committed 3-day dry-run queue passes', () => {
  const dir = tempDir();
  const logPath = makeLog(dir);
  const q = JSON.parse(fs.readFileSync(path.join(snsRoot, 'queue', '3day-dryrun.json'), 'utf8'));
  const result = validateQueue(q, { postsDir, platformsConfig, logPath });
  assert.equal(result.ok, true, result.errors.join('\n'));
  assert.equal(result.entries.length, 9);
});

test('rejects a second post on the same platform and same day', () => {
  const dir = tempDir();
  const logPath = makeLog(dir);
  const result = validateQueue(queue([
    baseEntry({ id: 'a' }),
    baseEntry({
      id: 'b',
      articleSlug: 'desk-mat-checklist',
      titlePattern: 'question-conclusion',
      problem: 'デスクマットは必要か',
      failure: 'サイズを測らずに買って机からはみ出す',
      conclusion: '天板サイズと用途を先に決めれば失敗しにくい',
      hook: 'デスクマットは必要ですか？'
    })
  ]), { postsDir, platformsConfig, logPath });
  assert.equal(result.ok, false);
  assert.ok(result.errors.some((e) => e.includes('daily limit')));
});

test('rejects X because it is excluded', () => {
  const dir = tempDir();
  const logPath = makeLog(dir);
  const result = validateQueue(queue([baseEntry({ platform: 'x' })]), { postsDir, platformsConfig, logPath });
  assert.equal(result.ok, false);
  assert.ok(result.errors.some((e) => e.includes('excluded')));
});

test('rejects a missing utmContent', () => {
  const dir = tempDir();
  const logPath = makeLog(dir);
  const entry = baseEntry();
  delete entry.utmContent;
  const result = validateQueue(queue([entry]), { postsDir, platformsConfig, logPath });
  assert.equal(result.ok, false);
  assert.ok(result.errors.some((e) => e.includes('utmContent is required')));
});

test('rejects a duplicate UTM URL', () => {
  const dir = tempDir();
  const logPath = makeLog(dir);
  const result = validateQueue(queue([
    baseEntry({ id: 'a', day: 'day-1' }),
    baseEntry({
      id: 'b',
      day: 'day-2',
      titlePattern: 'question-conclusion',
      problem: 'モニターアームは何を確認する',
      conclusion: '規格を先に見れば合わない製品を避けられる',
      hook: 'モニターアームは何から確認しますか？'
    })
  ]), { postsDir, platformsConfig, logPath });
  assert.equal(result.ok, false);
  assert.ok(result.errors.some((e) => e.includes('duplicate UTM URL')));
});

test('rejects a title/hook without all three parts', () => {
  const check = validateTitle(baseEntry({ conclusion: '' }), {});
  assert.equal(check.ok, false);
  assert.ok(check.errors.some((e) => e.includes('conclusion')));
});

test('rejects a repeated title pattern on the same platform across consecutive days', () => {
  const dir = tempDir();
  const logPath = makeLog(dir);
  const result = validateQueue(queue([
    baseEntry({ id: 'a', day: 'day-1', titlePattern: 'failure-avoidance' }),
    baseEntry({
      id: 'b',
      day: 'day-2',
      articleSlug: 'desk-mat-checklist',
      titlePattern: 'failure-avoidance',
      problem: 'デスクマットは必要か',
      failure: 'サイズを測らずに買って机からはみ出す',
      conclusion: '天板サイズと用途を先に決めれば失敗しにくい',
      hook: 'デスクマットは必要ですか？'
    })
  ]), { postsDir, platformsConfig, logPath });
  assert.equal(result.ok, false);
  assert.ok(result.errors.some((e) => e.includes('repeats on consecutive days')));
});

test('rejects a hook longer than the 2-second limit', () => {
  const check = validateTitle(baseEntry({ hook: 'あ'.repeat(41) }), { hookMax: 40 });
  assert.equal(check.ok, false);
  assert.ok(check.errors.some((e) => e.includes('2-second read')));
});

test('rejects a multi-sentence hook', () => {
  const check = validateTitle(baseEntry({ hook: '一文目です。二文目です。' }), {});
  assert.equal(check.ok, false);
  assert.ok(check.errors.some((e) => e.includes('one sentence')));
});

test('rejects a specific title without enough specifics', () => {
  const check = validateTitle(baseEntry({ titlePattern: 'specific' }), {});
  assert.equal(check.ok, false);
  assert.ok(check.errors.some((e) => e.includes('at least 2 specifics')));
});

test('rejects missing selection_reason and an invalid intent', () => {
  const dir = tempDir();
  const logPath = makeLog(dir);
  const result = validateQueue(queue([baseEntry({ selection_reason: '', intent: '最高' })]), { postsDir, platformsConfig, logPath });
  assert.equal(result.ok, false);
  assert.ok(result.errors.some((e) => e.includes('selection_reason is required')));
  assert.ok(result.errors.some((e) => e.includes('intent must be one of')));
});

test('rejects when the log already has a posted row for the platform and day', () => {
  const dir = tempDir();
  const logPath = makeLog(dir, [{
    logged_at: '2026-12-16T00:00:00Z',
    day: 'day-1',
    platform: 'youtube',
    article_slug: 'monitor-arm-checklist',
    utm_url: 'https://example.test/?utm_source=youtube&utm_medium=social&utm_campaign=monitor-arm-checklist&utm_content=description',
    posted_url: 'https://youtube.example/post',
    title: 't',
    hook: 'h',
    status: 'posted',
    note: ''
  }]);
  const result = validateQueue(queue([baseEntry()]), { postsDir, platformsConfig, logPath });
  assert.equal(result.ok, false);
  assert.ok(result.errors.some((e) => e.includes('log already has a posted')));
});

test('rejects when the log file is missing', () => {
  const dir = tempDir();
  const logPath = path.join(dir, 'missing.csv');
  const result = validateQueue(queue([baseEntry()]), { postsDir, platformsConfig, logPath });
  assert.equal(result.ok, false);
  assert.ok(result.errors.some((e) => e.includes('log file not found')));
});

test('UTM generation sets source, medium, campaign and content', () => {
  const result = generateEntryUtm(baseEntry(), { postsDir, platformsConfig });
  const url = new URL(result.url);
  assert.equal(url.searchParams.get('utm_source'), 'youtube');
  assert.equal(url.searchParams.get('utm_medium'), 'social');
  assert.equal(url.searchParams.get('utm_campaign'), 'monitor-arm-checklist');
  assert.equal(url.searchParams.get('utm_content'), 'description');
});

test('appendLog is append-only and keeps earlier rows', () => {
  const dir = tempDir();
  const logPath = path.join(dir, 'post-log.csv');
  ensureLogFile(logPath);
  appendLog(logPath, { logged_at: 'a', day: 'day-1', platform: 'youtube', article_slug: 'a', utm_url: 'u', posted_url: 'p', title: 't', hook: 'h', status: 'posted' });
  appendLog(logPath, { logged_at: 'b', day: 'day-2', platform: 'tiktok', article_slug: 'b', utm_url: 'u2', posted_url: 'p2', title: 't2', hook: 'h2', status: 'posted' });
  const rows = readLog(logPath);
  assert.equal(rows.length, 2);
  assert.equal(rows[0].article_slug, 'a');
  assert.equal(rows[1].article_slug, 'b');
  const text = fs.readFileSync(logPath, 'utf8');
  assert.equal(text.split(/\r?\n/).filter(Boolean)[0], csvRow(LOG_HEADER));
  assert.equal(text.match(/logged_at/g).length, 1);
});

test('validateLogEntry accepts a metrics row with a post_id and no posted_url', () => {
  const dir = tempDir();
  const logPath = makeLog(dir);
  const check = validateLogEntry({
    record_type: 'metrics',
    post_id: 'd1-youtube',
    day: 'day-1',
    platform: 'youtube',
    status: 'metrics',
    video_views: '120',
    hook_retention: '0.62',
    avg_view_sec: '9.4',
    completion_rate: '0.18',
    saves: '3',
    shares: '1',
    profile_views: '40',
    profile_link_clicks: '5',
    utm_sessions: '12',
    engaged_sessions: '7',
    pages_per_session: '1.8',
    affiliate_clicks: '1',
    exported_at: '2026-12-20T00:00:00Z',
    source_note: 'manual export'
  }, { platformsConfig, logPath });
  assert.equal(check.ok, true, check.errors.join('\n'));
});

test('validateLogEntry rejects a metrics row without a post_id', () => {
  const dir = tempDir();
  const logPath = makeLog(dir);
  const check = validateLogEntry({
    record_type: 'metrics',
    day: 'day-1',
    platform: 'youtube',
    status: 'metrics',
    video_views: '120'
  }, { platformsConfig, logPath });
  assert.equal(check.ok, false);
  assert.ok(check.errors.some((e) => e.includes('post_id')));
});

function runWrapper(id, logPath, mode, extra = []) {
  return spawnSync('node', [
    path.join(snsRoot, 'scripts', 'post-guarded.js'),
    `--id=${id}`,
    `--log=${logPath}`,
    '--skip-media-check',
    '--adapter=node sns-ops/tests/fixtures/fake-adapter.js',
    ...extra
  ], {
    cwd: repoRoot,
    encoding: 'utf8',
    env: { ...process.env, FAKE_MODE: mode }
  });
}

test('guarded wrapper dry-run does not write to the log', () => {
  const dir = tempDir();
  const logPath = makeLog(dir);
  const run = runWrapper('d1-instagram', logPath, 'success');
  assert.equal(run.status, 0, run.stdout + run.stderr);
  assert.match(run.stdout, /"status": "planned"/);
  assert.equal(readLog(logPath).length, 0);
});

test('guarded wrapper logs a successful post and then blocks the same platform/day', () => {
  const dir = tempDir();
  const logPath = makeLog(dir);
  const run = runWrapper('d1-instagram', logPath, 'success', ['--execute']);
  assert.equal(run.status, 0, run.stdout + run.stderr);
  const rows = readLog(logPath);
  assert.equal(rows.length, 1);
  assert.equal(rows[0].status, 'posted');
  assert.equal(rows[0].posted_url, 'https://example.test/post/100');

  const second = runWrapper('d1-instagram', logPath, 'success', ['--execute']);
  assert.equal(second.status, 1);
  assert.match(second.stdout, /log already has a posted/);
});

test('guarded wrapper stops on CAPTCHA and does not log a posted row', () => {
  const dir = tempDir();
  const logPath = makeLog(dir);
  const run = runWrapper('d1-tiktok', logPath, 'captcha', ['--execute']);
  assert.equal(run.status, 2, run.stdout + run.stderr);
  assert.match(run.stdout, /"status": "stopped"/);
  const rows = readLog(logPath);
  assert.equal(rows.length, 1);
  assert.equal(rows[0].status, 'failed');
  assert.equal(rows[0].posted_url, '');
});

test('guarded wrapper treats a failed adapter with a URL as posted to block retries', () => {
  const dir = tempDir();
  const logPath = makeLog(dir);
  const run = runWrapper('d2-instagram', logPath, 'fail-with-url', ['--execute']);
  assert.equal(run.status, 1, run.stdout + run.stderr);
  const rows = readLog(logPath);
  assert.equal(rows.length, 1);
  assert.equal(rows[0].status, 'posted');
  assert.equal(rows[0].posted_url, 'https://example.test/post/200');
});

test('validateLogEntry rejects a second posted row for the same platform and day', () => {
  const dir = tempDir();
  const logPath = makeLog(dir, [{
    logged_at: '2026-12-16T00:00:00Z',
    day: 'day-1',
    platform: 'youtube',
    article_slug: 'monitor-arm-checklist',
    utm_url: 'https://example.test/?utm_source=youtube&utm_medium=social&utm_campaign=monitor-arm-checklist&utm_content=description',
    posted_url: 'https://youtube.example/post',
    title: 't',
    hook: 'h',
    status: 'posted'
  }]);
  const check = validateLogEntry({
    day: 'day-1',
    platform: 'youtube',
    article_slug: 'monitor-arm-checklist',
    utm_url: 'https://example.test/?utm_source=youtube&utm_medium=social&utm_campaign=monitor-arm-checklist&utm_content=description',
    posted_url: 'https://youtube.example/post2',
    title: 't2',
    hook: 'h2',
    status: 'posted'
  }, { platformsConfig, logPath });
  assert.equal(check.ok, false);
  assert.ok(check.errors.some((e) => e.includes('already has a posted')));
});

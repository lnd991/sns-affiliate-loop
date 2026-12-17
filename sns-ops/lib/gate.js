'use strict';

const { validateTitle, TITLE_PATTERNS } = require('./title');
const { generateEntryUtm } = require('./utm');
const { readLog, postedKeys } = require('./log');

const LOG_STATUSES = new Set(['posted', 'failed', 'skipped', 'metrics']);
const LOG_RECORD_TYPES = new Set(['post', 'metrics']);
const METRIC_FIELDS = [
  'video_views', 'hook_retention', 'avg_view_sec', 'completion_rate', 'saves', 'shares',
  'profile_views', 'profile_link_clicks',
  'utm_sessions', 'engaged_sessions', 'pages_per_session', 'affiliate_clicks'
];
const DEFAULT_INTENTS = ['高', '中', '低'];

function isExcluded(platform, platformsConfig) {
  return Boolean(platformsConfig.excluded && platformsConfig.excluded[platform]);
}

function validatePlatform(platform, platformsConfig) {
  const errors = [];
  if (!platform) errors.push('platform is required');
  else if (isExcluded(platform, platformsConfig)) {
    errors.push(`platform "${platform}" is excluded: ${platformsConfig.excluded[platform]}`);
  } else if (!(platformsConfig.allowed || []).includes(platform)) {
    errors.push(`platform "${platform}" is not allowed`);
  }
  return errors;
}

function validateQueue(queue, { postsDir, platformsConfig, logPath }) {
  const errors = [];
  const warnings = [];
  const entries = [];

  if (!queue || !Array.isArray(queue.entries)) {
    return { ok: false, errors: ['queue.entries must be an array'], warnings, entries };
  }

  const days = new Set(Array.isArray(queue.days) ? queue.days : []);
  const dayOrder = new Map((queue.days || []).map((day, index) => [day, index]));
  const limit = platformsConfig.dailyLimitPerPlatform || 1;
  const intents = platformsConfig.intents || DEFAULT_INTENTS;

  let logRows = [];
  try {
    logRows = readLog(logPath);
  } catch (error) {
    errors.push(`log: ${error.message}`);
  }
  const posted = postedKeys(logRows);

  const dayPlatformCounts = new Map();
  const seenUrl = new Map();
  const seenTitle = new Map();
  const seenHook = new Map();
  const platformPatterns = new Map();

  queue.entries.forEach((raw, index) => {
    const label = raw.id || `entries[${index}]`;
    const entryErrors = [];
    const day = typeof raw.day === 'string' ? raw.day.trim() : '';
    const platform = typeof raw.platform === 'string' ? raw.platform.trim() : '';

    if (!day) entryErrors.push('day is required');
    else if (days.size && !days.has(day)) entryErrors.push(`day "${day}" is not listed in queue.days`);

    const platformErrors = validatePlatform(platform, platformsConfig);
    entryErrors.push(...platformErrors);
    const platformOk = platformErrors.length === 0;

    const slot = (typeof raw.date === 'string' && raw.date.trim()) || day;
    if (slot && platform) {
      const key = `${platform}::${slot}`;
      const count = (dayPlatformCounts.get(key) || 0) + 1;
      dayPlatformCounts.set(key, count);
      if (count > limit) {
        entryErrors.push(`daily limit: ${platform} already has ${count - 1} post(s) on ${slot}`);
      }
      if (posted.has(key)) entryErrors.push(`log already has a posted ${platform} entry on ${slot}`);
    }

    if (!raw.selection_reason || !String(raw.selection_reason).trim()) {
      entryErrors.push('selection_reason is required');
    }
    if (!raw.intent) entryErrors.push('intent is required');
    else if (!intents.includes(raw.intent)) {
      entryErrors.push(`intent must be one of: ${intents.join(', ')}`);
    }

    const platformConfig = platformsConfig.platforms[platform] || {};
    const titleCheck = validateTitle(raw, platformConfig);
    entryErrors.push(...titleCheck.errors);
    warnings.push(...titleCheck.warnings.map((w) => `${label}: ${w}`));

    if (titleCheck.title && seenTitle.has(titleCheck.title)) {
      entryErrors.push(`duplicate title: same as ${seenTitle.get(titleCheck.title)}`);
    } else if (titleCheck.title) {
      seenTitle.set(titleCheck.title, label);
    }
    if (titleCheck.hook && seenHook.has(titleCheck.hook)) {
      entryErrors.push(`duplicate hook: same as ${seenHook.get(titleCheck.hook)}`);
    } else if (titleCheck.hook) {
      seenHook.set(titleCheck.hook, label);
    }

    if (day && platform && TITLE_PATTERNS.includes(raw.titlePattern)) {
      if (!platformPatterns.has(platform)) platformPatterns.set(platform, []);
      platformPatterns.get(platform).push({
        day,
        pattern: raw.titlePattern,
        order: dayOrder.has(day) ? dayOrder.get(day) : Number.MAX_SAFE_INTEGER
      });
    }

    let utm = null;
    if (!raw.utmContent) {
      entryErrors.push('utmContent is required');
    } else if (platformOk) {
      try {
        utm = generateEntryUtm(raw, { postsDir, platformsConfig });
        if (seenUrl.has(utm.url)) {
          entryErrors.push(`duplicate UTM URL: same as ${seenUrl.get(utm.url)}`);
        } else {
          seenUrl.set(utm.url, label);
        }
      } catch (error) {
        entryErrors.push(`utm: ${error.message}`);
      }
    }

    errors.push(...entryErrors.map((e) => `${label}: ${e}`));
    entries.push({
      ...raw,
      title: titleCheck.title,
      hook: titleCheck.hook,
      detail: titleCheck.detail,
      patternLabel: titleCheck.patternLabel,
      utmUrl: utm ? utm.url : null,
      baseUrl: utm ? utm.baseUrl : null,
      articleFile: utm ? utm.articleFile : null,
      errors: entryErrors
    });
  });

  for (const [platform, list] of platformPatterns) {
    list.sort((a, b) => a.order - b.order);
    for (let i = 1; i < list.length; i += 1) {
      if (list[i].pattern === list[i - 1].pattern) {
        errors.push(`${platform}: titlePattern "${list[i].pattern}" repeats on consecutive days (${list[i - 1].day} -> ${list[i].day})`);
      }
    }
  }

  return { ok: errors.length === 0, errors, warnings, entries };
}

function validateLogEntry(entry, { platformsConfig, logPath }) {
  const errors = [];
  const warnings = [];

  if (!entry) return { ok: false, errors: ['entry is required'], warnings };
  const recordType = entry.record_type || 'post';

  for (const field of ['day', 'platform', 'status']) {
    if (!entry[field]) errors.push(`${field} is required`);
  }
  if (!LOG_RECORD_TYPES.has(recordType)) {
    errors.push(`record_type must be one of: ${[...LOG_RECORD_TYPES].join(', ')}`);
  }

  errors.push(...validatePlatform(entry.platform, platformsConfig));
  if (entry.status && !LOG_STATUSES.has(entry.status)) {
    errors.push(`status must be one of: ${[...LOG_STATUSES].join(', ')}`);
  }

  if (recordType === 'post') {
    for (const field of ['article_slug', 'utm_url', 'title', 'hook']) {
      if (!entry[field]) errors.push(`${field} is required for a post row`);
    }
    if (entry.status === 'posted' && !entry.posted_url) errors.push('posted_url is required for a posted entry');
    if (entry.status === 'metrics') errors.push('post rows cannot use status=metrics');
  } else {
    if (!entry.post_id) errors.push('post_id is required for a metrics row');
    if (entry.status !== 'metrics') errors.push('metrics rows must use status=metrics');
    if (!METRIC_FIELDS.some((field) => entry[field] !== undefined && entry[field] !== '')) {
      errors.push(`metrics row needs at least one of: ${METRIC_FIELDS.join(', ')}`);
    }
  }

  if (entry.utm_url) {
    try {
      const url = new URL(entry.utm_url);
      if (url.searchParams.get('utm_source') !== entry.platform) errors.push('utm_source must match platform');
      if (url.searchParams.get('utm_medium') !== 'social') errors.push('utm_medium must be social');
      if (url.searchParams.get('utm_campaign') !== entry.article_slug) errors.push('utm_campaign must match article_slug');
      if (!url.searchParams.get('utm_content')) errors.push('utm_content is required');
    } catch {
      errors.push('utm_url must be a valid URL');
    }
  }

  try {
    const posted = postedKeys(readLog(logPath));
    if (entry.day && entry.platform && entry.status === 'posted' && posted.has(`${entry.platform}::${entry.day}`)) {
      errors.push(`log already has a posted ${entry.platform} entry on ${entry.day}`);
    }
  } catch (error) {
    errors.push(`log: ${error.message}`);
  }

  return { ok: errors.length === 0, errors, warnings };
}

module.exports = { validateQueue, validateLogEntry, validatePlatform, isExcluded };

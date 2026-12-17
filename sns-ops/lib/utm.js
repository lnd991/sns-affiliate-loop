'use strict';

const fs = require('fs');
const path = require('path');

const SITE_ORIGIN = 'https://lnd991.github.io';
const SITE_BASE = '/sns-affiliate-loop';
const LANGUAGE_SUFFIX = /-(en|zh|hi|es|fr|ar|ur|pt-br|bn|am|ru|id|de|it|tr|ko)\.md$/i;

function listPostFiles(postsDir) {
  return fs.readdirSync(postsDir).filter((name) => name.endsWith('.md'));
}

function findArticleFile(postsDir, slug) {
  const wanted = String(slug || '').trim();
  if (!wanted) throw new Error('article slug is required');

  const matches = listPostFiles(postsDir).filter((name) => {
    if (LANGUAGE_SUFFIX.test(name)) return false;
    const m = name.match(/^(\d{4})-(\d{2})-(\d{2})-(.+)\.md$/);
    return Boolean(m) && m[4] === wanted;
  });

  if (matches.length === 0) throw new Error(`article not found for slug: ${wanted}`);
  if (matches.length > 1) throw new Error(`article slug is ambiguous: ${wanted} (${matches.join(', ')})`);
  return matches[0];
}

function articlePermalink(fileName) {
  const m = fileName.match(/^(\d{4})-(\d{2})-(\d{2})-(.+)\.md$/);
  if (!m) throw new Error(`unexpected post filename: ${fileName}`);
  return `${SITE_ORIGIN}${SITE_BASE}/${m[1]}/${m[2]}/${m[3]}/${m[4]}/`;
}

function buildUtmUrl(baseUrl, { source, medium = 'social', campaign, content }) {
  if (!source) throw new Error('utm_source is required');
  if (!campaign) throw new Error('utm_campaign is required');
  if (!content) throw new Error('utm_content is required');

  const url = new URL(baseUrl);
  url.searchParams.set('utm_source', source);
  url.searchParams.set('utm_medium', medium);
  url.searchParams.set('utm_campaign', campaign);
  url.searchParams.set('utm_content', content);
  return url.toString();
}

function platformSource(platform, platformsConfig) {
  const cfg = platformsConfig.platforms && platformsConfig.platforms[platform];
  if (!cfg || !cfg.utmSource) throw new Error(`no UTM source configured for platform: ${platform}`);
  return cfg.utmSource;
}

function generateEntryUtm(entry, { postsDir, platformsConfig }) {
  const file = findArticleFile(postsDir, entry.articleSlug);
  const baseUrl = articlePermalink(file);
  const source = platformSource(entry.platform, platformsConfig);
  const content = entry.utmContent;
  if (!content) throw new Error('utmContent is required');
  const allowed = platformsConfig.platforms[entry.platform].allowedUtmContent || [];
  if (allowed.length && !allowed.includes(content)) {
    throw new Error(`utmContent "${content}" is not allowed for ${entry.platform}`);
  }
  const url = buildUtmUrl(baseUrl, {
    source,
    medium: 'social',
    campaign: entry.articleSlug,
    content
  });
  return { url, baseUrl, articleFile: file, source };
}

module.exports = {
  SITE_ORIGIN,
  SITE_BASE,
  findArticleFile,
  articlePermalink,
  buildUtmUrl,
  generateEntryUtm,
  platformSource
};

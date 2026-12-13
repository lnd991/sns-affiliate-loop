#!/usr/bin/env node
// Export UTM URLs to CSV for production tracker
// Usage: node scripts/export-utm-csv.js

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const outputFile = path.join(root, 'docs', 'SNS_UTM_URLS.csv');

const pilotSlugs = [
  'iteration-066-used-pc-windows11',
  'iteration-067-home-desk-checklist',
  'iteration-068-home-internet-line',
  'iteration-069-video-school-checklist',
  'iteration-070-home-office-expenses'
];

const CONTENT_TYPES = {
  youtube: ['description', 'pinned_comment', 'community_post'],
  tiktok: ['profile_link', 'caption', 'pinned_comment'],
  instagram: ['profile_link', 'reel_caption', 'story_link', 'story_highlight', 'feed_caption'],
  linkedin: ['feed_caption', 'profile_link'],
};

function slugToPermalink(slug) {
  const files = fs.readdirSync(postsDir).filter(f => f.endsWith('.md') && f.includes(slug) && !f.match(/-(zh|en|hi|es|fr|ar|ur|pt-br|bn|am|ru|id|de|it|tr|ko)\.md$/));
  if (files.length === 0) return null;
  const file = files[0];
  return `https://lnd991.github.io/sns-affiliate-loop/${file.replace(/^(\d{4})-(\d{2})-(\d{2})-(.+)\.md$/, '$1/$2/$3/$4/')}`;
}

function buildUrl(baseUrl, utmParams) {
  const params = new URLSearchParams(utmParams);
  return `${baseUrl}?${params.toString()}`;
}

const csvLines = ['Article Slug,Category,Platform,Content Type,UTM URL'];

for (const slug of pilotSlugs) {
  const baseUrl = slugToPermalink(slug);
  if (!baseUrl) continue;

  // Get category from filename
  const files = fs.readdirSync(postsDir).filter(f => f.endsWith('.md') && f.includes(slug) && !f.match(/-(zh|en|hi|es|fr|ar|ur|pt-br|bn|am|ru|id|de|it|tr|ko)\.md$/));
  const file = files[0];
  const categoryMatch = file.match(/iteration-\d+-(.+)\.md/);
  const category = categoryMatch ? categoryMatch[1].split('-')[0] : 'unknown';

  for (const [platform, contents] of Object.entries(CONTENT_TYPES)) {
    for (const content of contents) {
      const utm = {
        utm_source: platform,
        utm_medium: 'social',
        utm_campaign: slug,
        utm_content: content,
      };
      const url = buildUrl(baseUrl, utm);
      csvLines.push(`${slug},${category},${platform},${content},${url}`);
    }
  }
}

fs.writeFileSync(outputFile, csvLines.join('\n'));
console.log(`Exported ${csvLines.length - 1} UTM URLs to ${outputFile}`);
#!/usr/bin/env node
// Generate UTM-tagged URLs for SNS posts
// Usage: node scripts/generate-utm-urls.js --slug=iteration-066-used-pc-windows11

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');

const args = process.argv.slice(2);
const targetSlug = args.find(a => a.startsWith('--slug='))?.split('=')[1];
const allFlag = args.includes('--all');
const platform = args.find(a => a.startsWith('--platform='))?.split('=')[1] || 'all';
const content = args.find(a => a.startsWith('--content='))?.split('=')[1];

const PLATFORMS = ['youtube', 'tiktok', 'instagram', 'linkedin'];
const CONTENT_TYPES = {
  youtube: ['description', 'pinned_comment', 'community_post'],
  tiktok: ['profile_link', 'caption', 'pinned_comment'],
  instagram: ['profile_link', 'reel_caption', 'story_link', 'story_highlight', 'feed_caption'],
  linkedin: ['feed_caption', 'profile_link'],
};

function slugToPermalink(slug) {
  // Find the actual file to get the date prefix
  const files = fs.readdirSync(postsDir).filter(f => f.endsWith('.md') && f.includes(slug) && !f.match(/-(zh|en|hi|es|fr|ar|ur|pt-br|bn|am|ru|id|de|it|tr|ko)\.md$/));
  if (files.length === 0) return null;
  const file = files[0];
  return `https://lnd991.github.io/sns-affiliate-loop/${file.replace(/^(\d{4})-(\d{2})-(\d{2})-(.+)\.md$/, '$1/$2/$3/$4/')}`;
}

function buildUrl(baseUrl, utmParams) {
  const params = new URLSearchParams(utmParams);
  return `${baseUrl}?${params.toString()}`;
}

function generateForSlug(slug) {
  const baseUrl = slugToPermalink(slug);
  if (!baseUrl) {
    console.error(`Article not found: ${slug}`);
    return null;
  }

  const results = {};
  const platforms = platform === 'all' ? PLATFORMS : [platform];

  for (const p of platforms) {
    const contents = content ? [content] : (CONTENT_TYPES[p] || ['profile_link']);
    results[p] = {};
    for (const c of contents) {
      const utm = {
        utm_source: p,
        utm_medium: 'social',
        utm_campaign: slug,
        utm_content: c,
      };
      results[p][c] = buildUrl(baseUrl, utm);
    }
  }

  return { slug, baseUrl, urls: results };
}

function printResults(data) {
  if (!data) return;
  console.log(`\n=== ${data.slug} ===`);
  console.log(`Base: ${data.baseUrl}\n`);
  for (const [p, contents] of Object.entries(data.urls)) {
    console.log(`  ${p.toUpperCase()}:`);
    for (const [c, url] of Object.entries(contents)) {
      console.log(`    ${c}: ${url}`);
    }
    console.log('');
  }
}

// Main
if (targetSlug) {
  const data = generateForSlug(targetSlug);
  printResults(data);
} else if (allFlag) {
  const files = fs.readdirSync(postsDir).filter(f => f.endsWith('.md') && !f.match(/-(zh|en|hi|es|fr|ar|ur|pt-br|bn|am|ru|id|de|it|tr|ko)\.md$/));
  const slugs = files.map(f => f.replace(/^\d{4}-\d{2}-\d{2}-/, '').replace(/\.md$/, ''));
  for (const slug of slugs) {
    const data = generateForSlug(slug);
    printResults(data);
  }
} else {
  // Default: pilot 5 articles
  const pilotSlugs = [
    'iteration-066-used-pc-windows11',
    'iteration-067-home-desk-checklist',
    'iteration-068-home-internet-line',
    'iteration-069-video-school-checklist',
    'iteration-070-home-office-expenses'
  ];
  for (const slug of pilotSlugs) {
    const data = generateForSlug(slug);
    printResults(data);
  }
}
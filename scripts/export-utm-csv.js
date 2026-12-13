#!/usr/bin/env node
// Export UTM URLs to CSV for production tracker
// Usage: node scripts/export-utm-csv.js

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const outputFile = path.join(root, 'docs', 'SNS_UTM_URLS.csv');

const pilotSlugs = [
  // Week 1-4 Pilot (18 articles)
  'iteration-066-used-pc-windows11',
  'iteration-067-home-desk-checklist',
  'iteration-068-home-internet-line',
  'iteration-069-video-school-checklist',
  'iteration-070-home-office-expenses',
  'iteration-071-invoice-practice',
  'iteration-072-telework-work-hours',
  'iteration-073-home-wifi-security',
  'iteration-074-video-edit-pc',
  'iteration-075-home-office-security',
  'iteration-076-home-office-fraud',
  'iteration-077-home-office-chair',
  'iteration-078-home-office-pc-choice',
  'iteration-079-home-office-pc-maintenance',
  'iteration-080-home-office-website-checklist',
  'iteration-081-home-office-backup',
  'iteration-082-home-office-line-switch',
  'iteration-083-home-office-power',
  // Week 5-8 Batch 2 (24 articles)
  'router-ipv6-mld-ssm-address-selection-checklist',
  'microphone-noise-reduction-checklist',
  'usb-c-to-rs232-adapter-power-checklist',
  'router-ipv6-mld-ssm-querier-checklist',
  'screen-distance-checklist',
  'ai-family-kids-use-checklist',
  'iteration-144-web-meeting-audio-check',
  'backup-restore-drill-checklist',
  'home-office-eye-strain-checklist',
  'router-ipv6-dhcpv6-rapid-checklist',
  'router-ipv6-mdns-checklist',
  'router-ipv6-mld-dad-checklist',
  'iteration-143-work-start-check',
  'chair-caster-wheels-checklist',
  'chair-gas-cylinder-checklist',
  'desk-chair-monitor-height-measurement-checklist',
  'learning-app-selection-checklist',
  'ai-business-card-management-checklist',
  'ai-contract-review-work-checklist',
  'ai-copyright-work-checklist',
  'ai-credit-check-checklist',
  'learning-ai-flashcard-mixed-checklist',
  'learning-ai-flashcard-summary-checklist',
  'screen-recording-checklist'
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
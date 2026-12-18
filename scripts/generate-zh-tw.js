// Generated i18n translation script for Japanese Loop Blog → Traditional Chinese (zh-TW)
// This script creates 16 zh-TW articles following the established pattern

const fs = require('fs');
const path = require('path');

const root = 'C:\\Users\\chi\\Downloads\\loop';
const postsDir = path.join(root, 'docs', '_posts');

// Japanese source articles (stem -> {title, description, category, body, references})
// I'll read the originals and create translations

// For now, let's process each file manually
// The pattern is: 2026-12-XX-iteration-NNN-description.md

const japaneseStems = [
  '2026-12-09-iteration-066-used-pc-windows11',
  '2026-12-09-iteration-067-home-desk-checklist',
  '2026-12-09-iteration-068-home-internet-line',
  '2026-12-09-iteration-069-video-school-checklist',
  '2026-12-09-iteration-070-home-office-expenses',
  '2026-12-09-iteration-071-invoice-practice',
  '2026-12-09-iteration-072-telework-work-hours',
  '2026-12-09-iteration-073-home-wifi-security',
  '2026-12-09-iteration-074-video-edit-pc',
  '2026-12-09-iteration-075-home-office-security',
  '2026-12-09-iteration-076-home-office-fraud',
  '2026-12-09-iteration-077-home-office-chair',
  '2026-12-09-iteration-078-home-office-pc-choice',
  '2026-12-09-iteration-079-home-office-pc-maintenance',
  '2026-12-09-iteration-080-home-office-website-checklist',
  '2026-12-09-iteration-081-home-office-backup'
];

// Category mapping (unchanged from original)
const categories = new Set([
  'device', 'desk', 'network', 'learn', 'business', 'market', 'ai'
]);

// Language map for institutions/terms
const japaneseToTraditionalChinese = {
  '厚生労働省': '勞動部',
  '消費者庁': '消費者委員會',
  '国税庁': '稅務廳',
  'Microsoft': '微軟',
  'NTT東日本': 'NTT東日本',
  '特定商取引法': '特定商業取引法',
  '消費者庁のガイドライン': '消費者委員會的指引',
  'いいえ': '不',  // not really needed
  // Add more as needed
};

// Number/unit mapping - keep as-is
// Japanese measurement units to keep as-is

function translateText(text) {
  // Simple translation pass - replace Japanese institutions/terms
  let result = text;
  // Translate specific Japanese terms
  result = result.replace(/厚生労働省/g, '勞動部');
  result = result.replace(/消費者庁/g, '消費者委員會');
  result = result.replace(/国税庁/g, '稅務廳');
  result = result.replace(/特定商取引法/g, '特定商業取引法');
  result = result.replace(/ガイドライン/g, '指引');
  result = result.replace/../g, '（');
  // ... more translations
  return result;
}

function translateTitle(text) {
  // Translate article titles
  return text; // Placeholder - will be replaced with proper translation
}

function translateDescription(text) {
  // Translate descriptions
  return text; // Placeholder
}

// For each Japanese stem, create the zh-TW file
for (const stem of japaneseStems) {
  const japaneseFile = path.join(postsDir, stem + '.md');
  const zhTwFile = path.join(postsDir, stem + '-zh-TW.md');
  
  // Read the original Japanese file
  if (!fs.existsSync(japaneseFile)) {
    console.log(`SKIP: ${japaneseFile} not found`);
    continue;
  }
  
  const originalText = fs.readFileSync(japaneseFile, 'utf8');
  
  // Extract front matter
  const fmMatch = originalText.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!fmMatch) {
    console.log(`SKIP: ${stem} - no front matter`);
    continue;
  }
  const frontMatter = fmMatch[1];
  
  // Parse front matter fields
  const parseField = (key) => {
    const m = frontMatter.match(new RegExp(`^${key}:\\s*(.*)$`, 'm'));
    return m ? m[1].trim().replace(/^"(.*)"$/, '$1') : '';
  };
  
  const origTitle = parseField('title') || '';
  const origDescription = parseField('description') || '';
  const origCategory = parseField('category') || 'desk';
  const origDate = parseField('date') || '2026-12-09 00:00:00 +0900';
  const origImage = parseField('image') || `/assets/img/post-${stem.match(/\d+/}[0]+.svg`;
  const origTranslationKey = parseField('translation_key') || stem.replace(/^\d{4}-\d{2}-\d{2}-/, '');
  
  // Translate title to Traditional Chinese
  const translatedTitle = translateTitleJaToZhTw(origTitle);
  const translatedDescription = translateDescriptionJaToZhTw(origDescription);
  
  // Extract body (after front matter)
  const bodyStart = originalText.indexOf('---', fmMatch[0].length);
  const body = originalText.slice(bodyStart + 3);
  
  // Translate body (basic translation pass)
  const translatedBody = translateBodyJaToZhTw(body);
  
  // Build permalink
  // stem: 2026-12-09-iteration-066-used-pc-windows11
  // date parts: 2026, 12, 09
  // slug: iteration-066-used-pc-windows11 (stem without date prefix)
  const dateMatch = stem.match(/^(\d{4})-(\d{2})-(\d{2})-(.+)$/);
  let slug = dateMatch ? dateMatch[4] : stem;
  const permalink = `/zh-tw/${dateMatch[1]}/${dateMatch[2]}/${dateMatch[3]}/${slug}/`;
  
  // Build front matter (NO affiliate fields!)
  const frontMatterNew = 
`layout: post
title: "${translatedTitle}"
description: "${translatedDescription}"
category: ${origCategory}
translation_key: ${origTranslationKey}
lang: zh-TW
permalink: ${permalink}
date: ${origDate}
image: ${origImage}
`;
  
  // Build the full file content
  const fileContent = frontMatterNew + '\n---\n' + translatedBody;
  
  // Write the file
  fs.writeFileSync(zhTwFile, fileContent, 'utf8');
  console.log(`CREATE: ${zhTwFile}`);
}

console.log('Done!');

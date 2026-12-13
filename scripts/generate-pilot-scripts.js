#!/usr/bin/env node
// Generate pilot scripts for 5 articles: short, long, carousel
// Uses external template files to avoid escaping issues

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const outputDir = path.join(root, 'drafts', 'sns', 'scripts');
const templatesDir = path.join(root, 'scripts', 'templates');

if (!fs.existsSync(outputDir)) {
  fs.mkdirSync(outputDir, { recursive: true });
}
if (!fs.existsSync(templatesDir)) {
  fs.mkdirSync(templatesDir, { recursive: true });
}

function extractFrontMatter(text) {
  const match = text.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!match) return null;
  const front = match[1];
  const field = (key) => {
    const m = front.match(new RegExp('^' + key + ':\\s*(.*)$', 'm'));
    return m ? m[1].trim().replace(/^"(.*)"$/, '$1') : '';
  };
  return {
    title: field('title'),
    description: field('description'),
    category: field('category'),
    tags: field('tags')?.split(/\s*,\s*/).filter(Boolean) || [],
    image: field('image'),
    affiliate_link: field('affiliate_link'),
    affiliate_advertiser: field('affiliate_advertiser'),
    slug: field('permalink')?.replace(/^\//, '').replace(/\/$/, '').split('/').pop() || '',
    lang: field('lang') || 'ja',
  };
}

function extractBodySections(text) {
  const body = text.replace(/^---\r?\n[\s\S]*?\r?\n---\r?\n?/, '');
  const sections = [];
  const headingRe = /^##\s+(.+)$/gm;
  let match;
  let lastIdx = 0;
  let lastHeading = 'イントロ';
  while ((match = headingRe.exec(body)) !== null) {
    const heading = match[1].trim();
    const content = body.slice(lastIdx, match.index).trim();
    if (content) sections.push({ heading: lastHeading, content });
    lastHeading = heading;
    lastIdx = match.index + match[0].length;
  }
  const remaining = body.slice(lastIdx).trim();
  if (remaining) sections.push({ heading: lastHeading, content: remaining });
  return sections;
}

function render(template, data) {
  return template.replace(/\{\{(\w+)\}\}/g, (_, key) => {
    const val = data[key];
    return val !== undefined ? val : '{{' + key + '}}';
  });
}

function renderArray(template, items, itemRenderer) {
  return items.map(itemRenderer).join('\n');
}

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

const categoryColors = {
  desk: '#3b82f6', device: '#a855f7', network: '#f97316',
  learn: '#22c55e', business: '#ef4444', ai: '#06b6d4'
};

const categoryLabels = {
  desk: 'デスク環境', device: 'PC・機器', network: '回線・通信',
  learn: '学び・スキル', business: '実務・事業', ai: 'AI活用'
};

const categoryIcons = {
  desk: '🪑', device: '💻', network: '🌐',
  learn: '🎓', business: '💼', ai: '🤖'
};

// Load templates
const shortTemplate = fs.readFileSync(path.join(templatesDir, 'short-template.md'), 'utf8');
const longTemplate = fs.readFileSync(path.join(templatesDir, 'long-template.md'), 'utf8');
const carouselTemplate = fs.readFileSync(path.join(templatesDir, 'carousel-template.md'), 'utf8');

for (const slug of pilotSlugs) {
  const files = fs.readdirSync(postsDir).filter(f => f.endsWith('.md') && f.includes(slug) && !f.match(/-(zh|en|hi|es|fr|ar|ur|pt-br|bn|am|ru|id|de|it|tr|ko)\.md$/));
  if (files.length === 0) {
    console.log('Not found: ' + slug);
    continue;
  }

  const file = files[0];
  const text = fs.readFileSync(path.join(postsDir, file), 'utf8');
  const fm = extractFrontMatter(text);
  const sections = extractBodySections(text);
  const catColor = categoryColors[fm.category] || '#6b7280';
  const catLabel = categoryLabels[fm.category] || fm.category;
  const catIcon = categoryIcons[fm.category] || '📄';
  const permalink = 'https://lnd991.github.io/sns-affiliate-loop/' + file.replace(/^(\d{4})-(\d{2})-(\d{2})-(.+)\.md$/, '$1/$2/$3/$4/');

  // Prepare data for templates
  const checklistSections = sections.filter(s =>
    s.content.toLowerCase().includes('チェック') ||
    s.content.toLowerCase().includes('確認') ||
    /^[\s]*[-*]\s+/.test(s.content)
  );

  const keySections = checklistSections.length > 0 ? checklistSections.slice(0, 3) : sections.slice(0, 3);
  const mainSections = sections.filter(s => s.heading !== 'イントロ' && s.content.length > 200).slice(0, 5);
  const wordCount = sections.reduce((sum, s) => sum + s.content.length, 0);
  const targetMinutes = Math.max(5, Math.min(15, Math.round(wordCount / 300)));

  // Build cuts for short
  let cuts = '';
  keySections.forEach((sec, i) => {
    const items = sec.content.match(/^[\s]*[-*]\s+(.+)$/gm) ||
                  sec.content.match(/^[\s]*\d+\.\s+(.+)$/gm) ||
                  [sec.content.slice(0, 100)];
    const itemText = items.slice(0, 2).map(x => x.replace(/^[\s]*[-*]\s+|^[\s]*\d+\.\s+/, '')).join(' / ');
    cuts += '### Cut ' + (i+1) + '\n' +
      '> **台詞/テキスト**: ' + sec.heading + ' — ' + itemText + '\n' +
      '> **画面**: 手元実演（' + sec.heading + ' の確認動作）\n' +
      '> **字幕**: ' + sec.heading + '\n' +
      '> **Bロール/素材**: チェックリスト項目のアップ・メモ書き・設定画面操作\n\n';
  });
  const fillTopics = ['互換性', '将来性', 'コスパ', 'サポート'];
  for (let i = keySections.length; i < 4; i++) {
    cuts += '### Cut ' + (i+1) + '\n' +
      '> **台詞/テキスト**: ' + catLabel + ' 選びで見落としがちな「' + fillTopics[i%4] + '」の確認\n' +
      '> **画面**: 比較スライド（Before/After または ✓/✗）\n' +
      '> **字幕**: 見落としチェック：' + fillTopics[i%4] + '\n' +
      '> **Bロール/素材**: 記事内の比較表・判断軸スライド\n\n';
  }

  // Build chapters for long
  let chapters = '';
  let timeAccum = 45;
  mainSections.forEach((sec, i) => {
    const startMin = Math.floor(timeAccum / 60);
    const startSec = timeAccum % 60;
    const duration = Math.max(60, Math.min(180, sec.content.length / 2));
    timeAccum += duration;
    const endMin = Math.floor(timeAccum / 60);
    const endSec = timeAccum % 60;
    chapters += '### ' + sec.heading + ' (' + startMin + ':' + String(startSec).padStart(2,'0') + '-' + endMin + ':' + String(endSec).padStart(2,'0') + ')\n' +
      '> **台詞**: ' + sec.heading + ' について解説します。' + sec.content.slice(0, 300) + '...\n' +
      '> **画面**: ' + sec.heading + ' の実演・スライド・画面収録\n' +
      '> **Bロール/素材**: 手元操作・設定画面・比較表・チェックリスト\n' +
      '> **字幕/テロップ**: ' + sec.heading + ' の判断軸・手順\n' +
      '> **チャプター**: ' + startMin + ':' + String(startSec).padStart(2,'0') + ' ' + sec.heading + '\n\n';
  });
  const summaryStart = Math.floor(timeAccum/60) + ':' + String(timeAccum%60).padStart(2,'0');
  timeAccum += 90;
  const thumbnailConcept = catIcon + ' ' + catLabel + ' | "' + fm.title.slice(0,20) + '" | 表情＋デスク全景＋「3つの確認ポイント」大文字テロップ';

  // Build slides for carousel
  const carouselKeySections = checklistSections.length > 0 ? checklistSections.slice(0, 5) : sections.slice(1, 6);
  const slideCount = Math.min(8, 2 + carouselKeySections.length);
  let slides = '';

  // Slide 1
  slides += '### Slide 1: Cover (カバー・サムネイル)\n' +
    '> **見出し**: ' + fm.title + '\n' +
    '> **サブテキスト**: ' + catLabel + ' で失敗しない ' + carouselKeySections.length + ' の判断軸・チェックリスト\n' +
    '> **ビジュアル指定**: デスク全景＋' + catIcon + ' アイコン＋「' + carouselKeySections.length + 'STEP」大文字\n' +
    '> **カテゴリバッジ**: ' + catLabel + ' (' + catColor + ')\n' +
    '> **CTA**: 「保存して後で見返す 👉」 / 「右へスワイプで全手順」\n\n';

  // Slide 2
  slides += '### Slide 2: Problem / Hook (共感・課題提示)\n' +
    '> **見出し**: 「' + catLabel + ' 選び、どこを見てますか？」\n' +
    '> **本文**: 価格・スペックだけで決めて「後で後悔」してませんか？\n' +
    '> **ビジュアル**: ✗ ダメ例（遅い・合わない・サポート切れ）vs ✓ 良い例\n' +
    '> **データ/根拠**: 記事の比較表・判断軸から抽出\n\n';

  // Slide 3
  const steps = carouselKeySections.map((s, i) => (i+1) + '. ' + s.heading).join('\n> ');
  slides += '### Slide 3: Solution Overview (全体像・' + carouselKeySections.length + ' ステップ)\n' +
    '> **見出し**: 「' + catLabel + ' 失敗ゼロの ' + carouselKeySections.length + ' ステップ」\n' +
    '> **ステップ一覧**:\n> ' + steps + '\n' +
    '> **ビジュアル**: フローチャート / 番号付きボックス / アイコン並べ（' + catColor + ' アクセント）\n\n';

  // Detail slides
  carouselKeySections.forEach((sec, i) => {
    const items = sec.content.match(/^[\s]*[-*]\s+(.+)$/gm) ||
                  sec.content.match(/^[\s]*\d+\.\s+(.+)$/gm) ||
                  [sec.content.slice(0, 80)];
    const checks = items.slice(0, 3).map(x => '✅ ' + x.replace(/^[\s]*[-*]\s+|^[\s]*\d+\.\s+/, '')).join('\n> ');
    slides += '### Slide ' + (i+4) + ': ' + sec.heading + '\n' +
      '> **見出し**: ' + sec.heading + '\n' +
      '> **本文**:\n> ' + checks + '\n' +
      '> **ビジュアル**: 手元実演写真・設定画面スクショ・比較表切り出し（' + catColor + ' 左バー 4px）\n' +
      '> **カテゴリ色アクセント**: 上部 4px ライン (' + catColor + ')\n\n';
  });

  // Last slide
  slides += '### Slide ' + slideCount + ': CTA + Profile Link\n' +
    '> **見出し**: 「全チェックリスト・判断軸・参考資料はブログで」\n' +
    '> **本文**: 「プロフィールのリンク 👉 @loop_blog / リンクインバイオから詳細へ」\n' +
    '> **ビジュアル**: 記事サムネイル画像 or /links/ ページスクショ\n' +
    '> **ハンドル表示**: @loop_blog / #在宅ワーク #副業 #' + catLabel + '\n' +
    '> **CTAボタン風**: 「ブログで読む →」\n\n';

  // Render templates
  const shortData = {
    title: fm.title,
    slug: slug,
    permalink: permalink,
    catLabel: catLabel,
    catColor: catColor,
    catIcon: catIcon,
    hookText: catIcon + ' ' + fm.title + ' — 失敗しない ' + catLabel + ' の判断軸を 30 秒で',
    hookVisual: 'デスク全景 → 手元クローズアップ（チェックリストを指差す）',
    hookCaption: '「' + catLabel + ' で後悔しないための 3 ポイント」',
    cuts: cuts,
    tags: fm.tags.join(', '),
    file: file,
    date: new Date().toISOString().split('T')[0]
  };

  const longData = {
    title: fm.title,
    slug: slug,
    permalink: permalink,
    catLabel: catLabel,
    catColor: catColor,
    catIcon: catIcon,
    targetMinutes: targetMinutes,
    thumbnailConcept: thumbnailConcept,
    description: fm.description,
    chapters: chapters,
    summaryStart: summaryStart,
    mainSections: mainSections.map((s, i) => {
      const t = 45 + i * 120;
      const m = Math.floor(t/60);
      const s_ = t%60;
      return m + ':' + String(s_).padStart(2,'0') + ' ' + s.heading;
    }).join('\n'),
    tags: fm.tags.join(', '),
    file: file,
    date: new Date().toISOString().split('T')[0]
  };

  const carouselData = {
    title: fm.title,
    slug: slug,
    permalink: permalink,
    catLabel: catLabel,
    catColor: catColor,
    catIcon: catIcon,
    slideCount: slideCount,
    slides: slides,
    tags: fm.tags.join(', '),
    file: file,
    date: new Date().toISOString().split('T')[0]
  };

  fs.writeFileSync(path.join(outputDir, 'short-' + slug + '.md'), render(shortTemplate, shortData));
  console.log('Generated: short-' + slug + '.md');

  fs.writeFileSync(path.join(outputDir, 'long-' + slug + '.md'), render(longTemplate, longData));
  console.log('Generated: long-' + slug + '.md');

  fs.writeFileSync(path.join(outputDir, 'carousel-' + slug + '.md'), render(carouselTemplate, carouselData));
  console.log('Generated: carousel-' + slug + '.md');
}

console.log('\nDone. All pilot scripts generated in drafts/sns/scripts/');
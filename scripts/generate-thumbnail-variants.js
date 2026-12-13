#!/usr/bin/env node
// Generate thumbnail A/B test variant prompts from article data
// Usage: node scripts/generate-thumbnail-variants.js --slug=iteration-066-used-pc-windows11

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const outputDir = path.join(root, 'drafts', 'sns', 'thumbnails');

if (!fs.existsSync(outputDir)) {
  fs.mkdirSync(outputDir, { recursive: true });
}

const args = process.argv.slice(2);
const targetSlug = args.find(a => a.startsWith('--slug='))?.split('=')[1];
const allFlag = args.includes('--all');

const CATEGORY_STYLES = {
  desk: { color: '#3b82f6', bg: '#eff6ff', label: 'デスク環境', icon: '🪑' },
  device: { color: '#a855f7', bg: '#faf5ff', label: 'PC・機器', icon: '💻' },
  network: { color: '#f97316', bg: '#fff7ed', label: '回線・通信', icon: '🌐' },
  learn: { color: '#22c55e', bg: '#f0fdf4', label: '学び・スキル', icon: '🎓' },
  business: { color: '#ef4444', bg: '#fef2f2', label: '実務・事業', icon: '💼' },
  ai: { color: '#06b6d4', bg: '#ecfeff', label: 'AI活用', icon: '🤖' }
};

function extractFrontMatter(text) {
  const match = text.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!match) return null;
  const front = match[1];
  const field = (key) => {
    const m = front.match(new RegExp(`^${key}:\\s*(.*)$`, 'm'));
    return m ? m[1].trim().replace(/^"(.*)"$/, '$1') : '';
  };
  return {
    title: field('title'),
    description: field('description'),
    category: field('category'),
    tags: field('tags')?.split(/\s*,\s*/).filter(Boolean) || [],
    slug: field('permalink')?.replace(/^\//, '').replace(/\/$/, '').split('/').pop() || '',
  };
}

function generateVariants(fm) {
  const style = CATEGORY_STYLES[fm.category] || CATEGORY_STYLES.desk;
  const shortTitle = fm.title.length > 30 ? fm.title.slice(0, 30) + '…' : fm.title;
  
  const variants = [
    {
      id: 'A',
      name: '顔出し・表情重視',
      concept: '作業者の表情＋デスク環境＋大きな数字/ベネフィット',
      midjourney: `${fm.title}, professional remote worker at desk, confident expression, ${style.icon} ${style.label} setup, ${style.color} accent lighting, clean minimal background, text space for "3つの確認ポイント", 16:9, photorealistic, 8k --ar 16:9 --v 6.1 --stylize 750`,
      flux: `A professional remote worker sitting at a clean desk setup, confident smile, ${style.label} environment, ${style.color} LED accent lighting, modern ergonomic chair, dual monitors, text overlay area at top for "${shortTitle}", photorealistic, cinematic lighting, 8k resolution`,
      text_overlay: {
        headline: shortTitle,
        subtext: '3つの確認ポイント',
        badge: style.label,
        badge_color: style.color
      }
    },
    {
      id: 'B',
      name: '環境全景・俯瞰',
      concept: 'デスク全景俯瞰＋アイコン＋ステップ数',
      midjourney: `Top-down view of perfect desk setup, ${style.label}, ${style.icon} icon floating, ${style.color} color theme, mechanical keyboard, vertical monitor, notebook, coffee, plant, step numbers "1 2 3" floating, text space for title, clean minimal, 16:9 --ar 16:9 --v 6.1 --stylize 500`,
      flux: `Bird's eye view of organized desk setup for ${style.label}, ${style.color} themed accessories, mechanical keyboard, monitor arm, notebook with checklist, coffee mug, green plant, floating step indicators "STEP 1, STEP 2, STEP 3", space for title text "${shortTitle}", photorealistic, bright natural lighting`,
      text_overlay: {
        headline: shortTitle,
        subtext: '失敗ゼロの 3 STEP',
        badge: style.label,
        badge_color: style.color
      }
    },
    {
      id: 'C',
      name: '手元クローズアップ・アクション',
      concept: '手元アクション（キーボード・チェックリスト・マウス）＋吹き出し',
      midjourney: `Close-up hands on mechanical keyboard, checking checklist on notebook, ${style.color} pen writing checkmark, ${style.label} context, shallow depth of field, speech bubble "確認完了!", text space for title, cinematic macro shot --ar 16:9 --v 6.1 --stylize 750`,
      flux: `Macro close-up of hands typing on mechanical keyboard, checking items on a printed checklist with ${style.color} pen, ${style.label} setup blurred in background, floating checkmark animation, speech bubble saying "チェック完了", space for "${shortTitle}" text overlay, photorealistic, dramatic lighting`,
      text_overlay: {
        headline: shortTitle,
        subtext: '今すぐチェック',
        badge: style.label,
        badge_color: style.color
      }
    },
    {
      id: 'D',
      name: 'Before/After 分割',
      concept: 'Before（悩み）vs After（解決）の分割画面',
      midjourney: `Split screen: Left side messy desk stressed worker, right side clean ${style.label} setup happy worker, ${style.color} divider line, "Before → After" arrow, text "${shortTitle}" at top, dramatic contrast, cinematic lighting --ar 16:9 --v 6.1 --stylize 750`,
      flux: `Split screen comparison: Left - cluttered desk with stressed person, cable mess, bad posture. Right - organized ${style.label} setup, clean cable management, ergonomic posture, ${style.color} accent. Center divider with transformation arrow. Title "${shortTitle}" at top. Photorealistic, storytelling composition.`,
      text_overlay: {
        headline: shortTitle,
        subtext: 'Before → After',
        badge: style.label,
        badge_color: style.color
      }
    },
    {
      id: 'E',
      name: '数字・データ可視化',
      concept: '具体的数字（節約額・時間短縮・速度等）を大きく表示',
      midjourney: `Clean desk with floating 3D numbers "90%節約" "3時間短縮" "10倍速", ${style.color} neon glow, ${style.label} setup, futuristic UI elements, ${style.icon} holographic, text "${shortTitle}" integrated, high tech aesthetic --ar 16:9 --v 6.1 --stylize 1000`,
      flux: `Modern ${style.label} desk with augmented reality data visualization: floating 3D metrics "コスト 90%削減", "作業 3時間短縮", "速度 10倍", ${style.color} cyan glow effects, holographic UI, clean background, title "${shortTitle}" as AR overlay, photorealistic with sci-fi elements`,
      text_overlay: {
        headline: shortTitle,
        subtext: '90%削減・3時間短縮',
        badge: style.label,
        badge_color: style.color
      }
    }
  ];
  
  return { slug: fm.slug, title: fm.title, category: fm.category, style, variants };
}

function generateMarkdown(data) {
  const { slug, title, category, style, variants } = data;
  const lines = [
    `# Thumbnail A/B Test Variants: ${title}`,
    '',
    `**Slug**: ${slug}`,
    `**Category**: ${style.label} (${style.color})`,
    `**Generated**: ${new Date().toISOString().split('T')[0]}`,
    '',
    '---',
    '',
    '## Variant Overview',
    '',
    '| Variant | Concept | Best For |',
    '|---------|---------|----------|',
    '| A | 顔出し・表情重視 | 信頼感・親近感・クリック率重視 |',
    '| B | 環境全景・俯瞰 | 整理整頓・憧れ・保存率重視 |',
    '| C | 手元クローズアップ・アクション | 実用性・即実行・シェア率重視 |',
    '| D | Before/After 分割 | 変化・解決・ストーリー性重視 |',
    '| E | 数字・データ可視化 | 具体的ベネフィット・CVR重視 |',
    '',
    '---',
    ''
  ];
  
  variants.forEach(v => {
    lines.push(`## Variant ${v.id}: ${v.name}`);
    lines.push('');
    lines.push(`**Concept**: ${v.concept}`);
    lines.push('');
    lines.push('### Midjourney v6.1 Prompt');
    lines.push('```');
    lines.push(v.midjourney);
    lines.push('```');
    lines.push('');
    lines.push('### FLUX.1 Prompt');
    lines.push('```');
    lines.push(v.flux);
    lines.push('```');
    lines.push('');
    lines.push('### Text Overlay Spec');
    lines.push('```json');
    lines.push(JSON.stringify(v.text_overlay, null, 2));
    lines.push('```');
    lines.push('');
    lines.push('### Canva/Figma Template Spec');
    lines.push('- **Canvas**: 1280x720 (16:9) / 1920x1080');
    lines.push(`- **Category Badge**: Top-left, ${style.color} bg, white text, rounded-full`);
    lines.push(`- **Headline**: ${v.text_overlay.headline}, Noto Sans JP Bold, 48-56pt, white + black stroke`);
    lines.push(`- **Subtext**: ${v.text_overlay.subtext}, Noto Sans JP Medium, 28-32pt, white + black stroke`);
    lines.push(`- **Accent Color**: ${style.color} (bars, icons, highlights)`);
    lines.push('- **Safe Zone**: Center 1024x576 (avoid YouTube overlay areas)');
    lines.push('');
    lines.push('---');
    lines.push('');
  });
  
  lines.push('## A/B Test Plan');
  lines.push('');
  lines.push('| Phase | Variants | Duration | Metric | Decision Rule |');
  lines.push('|-------|----------|----------|--------|---------------|');
  lines.push('| 1 | A vs B | 48h | CTR | Winner → Phase 2 |');
  lines.push('| 2 | Winner vs C | 48h | CTR | Winner → Phase 3 |');
  lines.push('| 3 | Winner vs D | 48h | CTR | Winner → Phase 4 |');
  lines.push('| 4 | Winner vs E | 48h | CTR + CVR | Final winner |');
  lines.push('');
  lines.push('## Usage');
  lines.push('');
  lines.push('1. Generate 4 images per variant (Midjourney/FLUX)');
  lines.push('2. Apply text overlays in Canva/Figma using specs above');
  lines.push('3. Export 1280x720 JPG/PNG (< 2MB for YouTube)');
  lines.push('4. Upload to YouTube Studio → Thumbnail A/B test (or manual rotation)');
  lines.push('5. Track CTR in YouTube Analytics → Apply winner to future videos');
  lines.push('');
  lines.push('---');
  lines.push(`*Generated by scripts/generate-thumbnail-variants.js*`);
  
  return lines.join('\n');
}

const pilotSlugs = [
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
  'iteration-083-home-office-power'
];

const slugs = targetSlug ? [targetSlug] : (allFlag ? pilotSlugs : pilotSlugs.slice(0, 5));

for (const slug of slugs) {
  const files = fs.readdirSync(postsDir).filter(f => f.endsWith('.md') && f.includes(slug) && !f.match(/-(zh|en|hi|es|fr|ar|ur|pt-br|bn|am|ru|id|de|it|tr|ko)\.md$/));
  if (files.length === 0) {
    console.log(`Not found: ${slug}`);
    continue;
  }
  
  const file = files[0];
  const text = fs.readFileSync(path.join(postsDir, file), 'utf8');
  const fm = extractFrontMatter(text);
  if (!fm) continue;
  
  const data = generateVariants(fm);
  const markdown = generateMarkdown(data);
  const outFile = path.join(outputDir, `${slug}-thumbnails.md`);
  fs.writeFileSync(outFile, markdown);
  console.log(`Generated: ${outFile}`);
}

console.log('\nDone. Thumbnail variant specs in drafts/sns/thumbnails/');
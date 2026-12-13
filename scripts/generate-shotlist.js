#!/usr/bin/env node
// Generate shooting shot list from published articles
// Usage: node scripts/generate-shotlist.js [--slug=article-slug] [--all]

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const outputDir = path.join(root, 'drafts', 'sns', 'shotlists');

const args = process.argv.slice(2);
const targetSlug = args.find(a => a.startsWith('--slug='))?.split('=')[1];
const allFlag = args.includes('--all');

if (!fs.existsSync(outputDir)) {
  fs.mkdirSync(outputDir, { recursive: true });
}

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

function analyzeForShots(fm, sections) {
  const shots = [];
  const categoryColors = {
    desk: '#3b82f6', device: '#a855f7', network: '#f97316',
    learn: '#22c55e', business: '#ef4444', ai: '#06b6d4'
  };
  const catColor = categoryColors[fm.category] || '#6b7280';

  // 1. Hero / Environment shot (always needed)
  shots.push({
    id: 'hero',
    type: 'environment',
    priority: 'high',
    description: 'デスク全景・作業環境のワイドショット',
    visual: 'デスク全体・椅子・モニター・照明・配線が綺麗に見えるアングル',
    duration: '5-8s',
    category_color: catColor,
    notes: '記事のヒーローSVGの配色と合わせる。朝・昼・夜の照明バリエーションがあると良い',
    article_section: 'イントロ'
  });

  // 2. Hands-on / Close-up shots based on content
  sections.forEach((sec, idx) => {
    const content = sec.content.toLowerCase();
    const heading = sec.heading;

    // Checklist items -> close-up actions
    if (content.includes('チェック') || content.includes('確認') || /^\s*[-*]\s+/.test(sec.content)) {
      shots.push({
        id: `checklist-${idx}`,
        type: 'hands_on',
        priority: 'high',
        description: `チェックリスト実演: ${heading}`,
        visual: '手元クローズアップ：キーボード・マウス・ケーブル・スイッチ・メモ帳への書き込み等',
        duration: '3-5s per item',
        category_color: catColor,
        notes: 'チェックリストの各項目を1アクション1ショットで。人物の顔は映さず手元のみ',
        article_section: heading
      });
    }

    // Comparison / decision criteria -> split screen or side-by-side
    if (content.includes('比較') || content.includes('判断') || content.includes('選び方') || content.includes('メリット') || content.includes('デメリット')) {
      shots.push({
        id: `compare-${idx}`,
        type: 'comparison',
        priority: 'medium',
        description: `比較・判断軸の可視化: ${heading}`,
        visual: '2-3アイテムを並べて比較（実物またはスライド）。左「before/ダメ例」右「after/良い例」',
        duration: '4-6s',
        category_color: catColor,
        notes: 'テキストテロップで「確認ポイント」を重ねる',
        article_section: heading
      });
    }

    // Step-by-step procedure -> sequential hands-on
    if (content.includes('手順') || content.includes('ステップ') || /^\s*\d+\./.test(sec.content)) {
      shots.push({
        id: `steps-${idx}`,
        type: 'procedure',
        priority: 'high',
        description: `手順実演: ${heading}`,
        visual: '画面操作録画＋手元の切り替え。設定画面・アプリ・接続作業等',
        duration: '2-4s per step',
        category_color: catColor,
        notes: 'ステップ番号を画面左上に常時表示',
        article_section: heading
      });
    }

    // Gear / product close-ups
    if (content.includes('モニター') || content.includes('キーボード') || content.includes('マウス') ||
        content.includes('椅子') || content.includes('デスク') || content.includes('ライト') ||
        content.includes('ケーブル') || content.includes('ハブ') || content.includes('スタンド')) {
      shots.push({
        id: `gear-${idx}`,
        type: 'product_closeup',
        priority: 'medium',
        description: `ギア・機器のクローズアップ: ${heading}`,
        visual: '製品の質感・ポート・ボタン・刻印・ケーブル取り回し等のマクロ撮影',
        duration: '3-4s',
        category_color: catColor,
        notes: 'アフィリエイト商品の場合、ロゴ・型番が映り込まないよう注意（ブログ誘導に集約）',
        article_section: heading
      });
    }

    // Screen recording candidates
    if (content.includes('設定') || content.includes('設定画面') || content.includes('アプリ') ||
        content.includes('ブラウザ') || content.includes('ショートカット') || content.includes('自動化')) {
      shots.push({
        id: `screen-${idx}`,
        type: 'screen_recording',
        priority: 'medium',
        description: `画面操作・設定画面: ${heading}`,
        visual: 'OBS/QuickTime で画面収録。マウスカーソル・クリック表示ON',
        duration: '5-10s',
        category_color: catColor,
        notes: '個人情報・アカウント名はモザイク・ぼかし処理',
        article_section: heading
      });
    }
  });

  // 3. B-roll / Atmosphere shots (always useful)
  shots.push(
    {
      id: 'broll-typing',
      type: 'broll',
      priority: 'low',
      description: 'タイピング・作業風景（汎用ストック）',
      visual: '横顔・手元・キーボード・思考する表情・コーヒーを飲む・伸びをする',
      duration: '2-3s each',
      category_color: catColor,
      notes: '複数バリエーション撮影してストック化。どの記事でも冒頭・つなぎに使える',
      article_section: '共通'
    },
    {
      id: 'broll-desk-details',
      type: 'broll',
      priority: 'low',
      description: 'デスクディテール・小物（汎用ストック）',
      visual: '植物・時計・メモ帳・ペン・マグカップ・ケーブルトレー・照明スイッチ',
      duration: '2-3s each',
      category_color: catColor,
      notes: 'カテゴリカラーの小物（青いマグ・紫のペン等）を意識して配置',
      article_section: '共通'
    }
  );

  return shots;
}

function generateShotlistMarkdown(fm, shots) {
  const date = new Date().toISOString().split('T')[0];
  const lines = [
    `# Shot List: ${fm.title}`,
    '',
    `**Article**: ${fm.slug} | **Category**: ${fm.category} | **Date**: ${date}`,
    `**Target Platforms**: YouTube (Long) / TikTok・Reels・Shorts / Instagram Carousel`,
    `**Category Color**: ${shots[0]?.category_color || '#6b7280'}`,
    '',
    '---',
    '',
    '## Shooting Plan',
    ''
  ];

  const byType = shots.reduce((acc, s) => {
    if (!acc[s.type]) acc[s.type] = [];
    acc[s.type].push(s);
    return acc;
  }, {});

  const typeOrder = ['environment', 'hands_on', 'procedure', 'comparison', 'product_closeup', 'screen_recording', 'broll'];
  const typeLabels = {
    environment: '環境・全景ショット',
    hands_on: '手元・チェックリスト実演',
    procedure: '手順・ステップ実演',
    comparison: '比較・判断軸可視化',
    product_closeup: 'ギア・機器クローズアップ',
    screen_recording: '画面収録',
    broll: 'Bロール・汎用ストック'
  };

  for (const type of typeOrder) {
    if (!byType[type]) continue;
    lines.push(`### ${typeLabels[type]} (${byType[type].length} shots)`);
    lines.push('');
    for (const shot of byType[type]) {
      lines.push(`#### ${shot.id} — ${shot.description}`);
      lines.push(`- **Priority**: ${shot.priority}`);
      lines.push(`- **Visual**: ${shot.visual}`);
      lines.push(`- **Duration**: ${shot.duration}`);
      lines.push(`- **Section**: ${shot.article_section}`);
      lines.push(`- **Notes**: ${shot.notes}`);
      lines.push('');
    }
  }

  lines.push('---');
  lines.push('');
  lines.push('## Checklist (撮影当日)');
  lines.push('');
  lines.push('- [ ] カメラ・三脚・スライダー・照明（キー・フィル・バック）');
  lines.push('- [ ] マクロレンズ / 近接撮影可能なレンズ');
  lines.push('- [ ] 画面収録ソフト（OBS設定済み・マウス表示ON）');
  lines.push('- [ ] デスク整理・配線隠し・カテゴリカラー小物配置');
  lines.push('- [ ] 記事のチェックリスト印刷・手順書準備');
  lines.push('- [ ] アフィリエイト商品のロゴ・型番マスキングテープ等準備');
  lines.push('- [ ] 撮影後：ファイル命名規則 `shot-{{slug}}-{{id}}.mp4` で整理');
  lines.push('');

  return lines.join('\n');
}

// Main
const files = fs.readdirSync(postsDir).filter(f => f.endsWith('.md') && !f.includes('-zh.md') && !f.includes('-en.md') && !f.includes('-hi.md') && !f.includes('-es.md') && !f.includes('-fr.md') && !f.includes('-ar.md') && !f.includes('-ur.md') && !f.includes('-pt-br.md') && !f.includes('-bn.md') && !f.includes('-am.md') && !f.includes('-ru.md') && !f.includes('-id.md') && !f.includes('-de.md') && !f.includes('-it.md') && !f.includes('-tr.md') && !f.includes('-ko.md'));

let processed = 0;
for (const file of files) {
  const text = fs.readFileSync(path.join(postsDir, file), 'utf8');
  const fm = extractFrontMatter(text);
  if (!fm) continue;

  const slug = file.replace(/^\d{4}-\d{2}-\d{2}-/, '').replace(/\.md$/, '');
  if (targetSlug && slug !== targetSlug) continue;

  const sections = extractBodySections(text);
  const shots = analyzeForShots(fm, sections);
  const markdown = generateShotlistMarkdown(fm, shots);

  const outPath = path.join(outputDir, `shotlist-${slug}.md`);
  fs.writeFileSync(outPath, markdown);
  console.log(`Generated: ${outPath} (${shots.length} shots)`);
  processed++;
}

if (targetSlug && processed === 0) {
  console.error(`Article not found: ${targetSlug}`);
  process.exit(1);
}

console.log(`\nDone. ${processed} shotlist(s) generated in ${outputDir}`);
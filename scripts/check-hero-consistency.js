const fs = require('fs');
const path = require('path');

const root = path.join(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const imgDir = path.join(root, 'docs', 'assets', 'img');

// カテゴリごとの正配色（style.css の --cat-* を基準）
const EXPECT = {
  device:   { accent: '#7c3aed', label: 'PC &amp; DEVICES' },
  desk:     { accent: '#2563eb', label: 'DESK ENVIRONMENT' },
  network:  { accent: '#ea580c', label: 'NETWORK' },
  business: { accent: '#dc2626', label: 'BUSINESS' },
  learn:    { accent: '#059669', label: 'LEARNING' },
  ai:       { accent: '#0891b2', label: 'AI TOOLS' },
  apps:     { accent: '#d97706', label: 'USEFUL APPS' },
  market:   { accent: '#db2777', label: 'MARKET DATA' },
};

const errors = [];
const warnings = [];

// 記事ごとの image 参照を収集
const bySvg = new Map();
for (const f of fs.readdirSync(postsDir).filter(f => f.endsWith('.md'))) {
  const t = fs.readFileSync(path.join(postsDir, f), 'utf8');
  const cat = (t.match(/^category:\s*(\w+)/m) || [])[1];
  const img = (t.match(/^image:\s*\/assets\/img\/([^\s]+\.svg)/m) || [])[1];
  const key = (t.match(/^translation_key:\s*(\S+)/m) || [])[1] || f;
  if (!img) continue;
  if (!bySvg.has(img)) bySvg.set(img, { category: cat, keys: new Set() });
  bySvg.get(img).keys.add(key);
}

let checked = 0;
for (const [img, info] of bySvg) {
  const p = path.join(imgDir, img);

  // 1) 画像ファイルの存在
  if (!fs.existsSync(p)) { errors.push(`missing image file: ${img}`); continue; }

  // 2) 同一画像を別の記事が共有していないか
  if (info.keys.size > 1) errors.push(`image shared by ${info.keys.size} articles: ${img} (${[...info.keys].join(', ')})`);

  const t = fs.readFileSync(p, 'utf8');
  const isTemplate = /font-weight="900"/.test(t) && /<radialGradient/.test(t) && /id="(bg|gl)/.test(t);
  if (!isTemplate) continue; // カスタムイラストは対象外
  checked++;

  // 3) タイトル文字の有無
  if (!t.includes('font-size="60"')) errors.push(`template without title text: ${img}`);

  // 4) カテゴリ配色（警告のみ）
  const exp = EXPECT[info.category];
  if (exp && !t.toLowerCase().includes(exp.accent)) warnings.push(`color differs from category ${info.category}: ${img}`);
}

for (const w of warnings.slice(0, 20)) console.log(`warning: ${w}`);
if (warnings.length > 20) console.log(`warning: ... and ${warnings.length - 20} more`);
console.log(`hero check: ${bySvg.size} referenced SVGs (${checked} template), errors: ${errors.length}, warnings: ${warnings.length}`);

if (errors.length) {
  for (const e of errors.slice(0, 30)) console.log(`- ${e}`);
  process.exit(1);
}

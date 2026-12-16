const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const root = path.join(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const imgDir = path.join(root, 'docs', 'assets', 'img');

const STYLE = {
  device:   { bg: ['#0f0b1a', '#1a1038', '#080518'], glow: '#7c3aed', ac: ['#7c3aed', '#a855f7'], label: 'PC &amp; DEVICES', labelColor: '#a855f7', title: 'PC・機器', sub: '道具を選ぶ', chip: true },
  desk:     { bg: ['#0b1428', '#153058', '#0b1428'], glow: '#2563eb', ac: ['#2563eb', '#3b82f6'], label: 'DESK ENVIRONMENT', labelColor: '#3b82f6', title: 'デスク環境', sub: '作業場を整える', chip: false },
  network:  { bg: ['#1a1208', '#3d1f0a', '#1a1208'], glow: '#ea580c', ac: ['#ea580c', '#fb923c'], label: 'NETWORK', labelColor: '#fb923c', title: 'ネットワーク', sub: '接続を守る', chip: false },
  business: { bg: ['#1f0808', '#4a1212', '#1f0808'], glow: '#dc2626', ac: ['#dc2626', '#ef4444'], label: 'BUSINESS', labelColor: '#ef4444', title: 'ビジネス実務', sub: '手続きを確実に', chip: false },
  learn:    { bg: ['#08120b', '#0a2d1a', '#060c08'], glow: '#059669', ac: ['#059669', '#10b981'], label: 'LEARNING', labelColor: '#10b981', title: '学び・スキル', sub: '学びを続ける', chip: true },
  ai:       { bg: ['#051018', '#062028', '#08121a'], glow: '#0891b2', ac: ['#0891b2', '#06b6d4'], label: 'AI TOOLS', labelColor: '#06b6d4', title: 'AI活用', sub: '在宅ワークと学びに取り入れる', chip: true },
  market:   { bg: ['#1a0812', '#3d0f24', '#16060e'], glow: '#db2777', ac: ['#db2777', '#f472b6'], label: 'MARKET DATA', labelColor: '#f472b6', title: '市場・データ', sub: '統計から読み解く', chip: false },
};

function textBlock(n, s) {
  return `<g font-family="'Helvetica Neue',Helvetica,Arial,sans-serif"><text x="88" y="250" fill="${s.labelColor}" font-size="16" letter-spacing="5" opacity=".9">${s.label}</text><rect x="88" y="276" width="52" height="4" rx="2" fill="url(#ac${n})"/><text x="84" y="352" fill="#ffffff" font-size="60" font-weight="700" font-family="'Noto Sans JP','Hiragino Sans','Yu Gothic',sans-serif">${s.title}</text><text x="88" y="394" fill="#ffffff" font-size="19" opacity=".5" font-family="'Noto Sans JP','Hiragino Sans','Yu Gothic',sans-serif">${s.sub}</text></g>`;
}

function chip(n, s) {
  return `<g fill="none" stroke="url(#ac${n})" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="790" y="270" width="180" height="180" rx="18"/><rect x="830" y="310" width="100" height="100" rx="10" opacity=".6"/><path d="M820 270 V240 M850 270 V240 M880 270 V240 M910 270 V240 M940 270 V240"/><path d="M820 450 V480 M850 450 V480 M880 450 V480 M910 450 V480 M940 450 V480"/><path d="M790 300 H760 M790 330 H760 M790 360 H760 M790 390 H760 M790 420 H760"/><path d="M970 300 H1000 M970 330 H1000 M970 360 H1000 M970 390 H1000 M970 420 H1000"/><g opacity=".6" stroke-width="2"><path d="M760 330 H700 V250 H650"/><path d="M1000 390 H1060 V470 H1100"/><path d="M760 420 H690 V520 H640"/><path d="M1000 300 H1070 V220 H1110"/></g><g fill="url(#ac${n})" stroke="none"><circle cx="650" cy="250" r="6"/><circle cx="1100" cy="470" r="6"/><circle cx="640" cy="520" r="6"/><circle cx="1110" cy="220" r="6"/></g></g>`;
}

function rings(n, s) {
  return `<g fill="none" stroke="url(#ac${n})" stroke-linecap="round"><circle cx="820" cy="330" r="90" stroke-width="2" opacity="0.55"/><circle cx="820" cy="330" r="160" stroke-width="1.5" opacity="0.4" stroke-dasharray="10 8"/><circle cx="820" cy="330" r="230" stroke-width="1.5" opacity="0.3"/><circle cx="820" cy="330" r="300" stroke-width="1" opacity="0.18" stroke-dasharray="4 10"/></g><g fill="url(#ac${n})"><circle cx="820" cy="330" r="10"/><circle cx="910" cy="330" r="7" opacity="0.9"/><circle cx="707" cy="217" r="6" opacity="0.7"/><circle cx="961" cy="443" r="5" opacity="0.6"/><circle cx="607" cy="416" r="5" opacity="0.5"/><circle cx="988" cy="162" r="4" opacity="0.45"/></g><g stroke="#fff" stroke-width="1" opacity="0.18"><line x1="820" y1="330" x2="910" y2="330"/><line x1="820" y1="330" x2="707" y2="217"/></g>`;
}

function build(n, cat, s) {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-label="${s.title}のイメージ">
  <defs>
    <linearGradient id="bg${n}" x1="0" y1="0" x2="1200" y2="675"><stop stop-color="${s.bg[0]}"/><stop offset="0.5" stop-color="${s.bg[1]}"/><stop offset="1" stop-color="${s.bg[2]}"/></linearGradient>
    <linearGradient id="ac${n}" x1="0" y1="0" x2="1" y2="1"><stop stop-color="${s.ac[0]}"/><stop offset="1" stop-color="${s.ac[1]}"/></linearGradient>
    <radialGradient id="gl${n}" cx="50%" cy="50%" r="50%"><stop stop-color="${s.glow}" stop-opacity="0.25"/><stop offset="1" stop-color="${s.glow}" stop-opacity="0"/></radialGradient>
  </defs>
  <rect width="1200" height="675" fill="url(#bg${n})"/>
  <circle cx="820" cy="330" r="300" fill="url(#gl${n})"/>
  ${textBlock(n, s)}
  ${s.chip ? chip(n, s) : rings(n, s)}
  <text x="72" y="640" font-family="Helvetica,Arial,sans-serif" font-size="150" font-weight="900" fill="#fff" opacity="0.08">${n}</text>
</svg>
`;
}

// 追跡済み記事から svg -> category
const tracked = execSync('git ls-files docs/_posts', { cwd: root, encoding: 'utf8' }).split(/\r?\n/).filter(Boolean);
const svgCat = new Map();
for (const f of tracked) {
  const t = fs.readFileSync(path.join(root, f), 'utf8');
  const cat = (t.match(/^category:\s*(\w+)/m) || [])[1];
  const img = (t.match(/^image:\s*\/assets\/img\/post-(\d+)\.svg/m) || [])[1];
  if (cat && img && STYLE[cat] && !svgCat.has(img)) svgCat.set(img, cat);
}

let updated = 0, skipped = 0;
for (const [num, cat] of svgCat) {
  const p = path.join(imgDir, `post-${num}.svg`);
  if (!fs.existsSync(p)) { skipped++; continue; }
  const t = fs.readFileSync(p, 'utf8');
  const isTemplate = /font-weight="900"/.test(t) && /<radialGradient/.test(t) && /id="(bg|gl)/.test(t);
  if (!isTemplate) { skipped++; continue; }
  const next = build(num, cat, STYLE[cat]);
  if (next !== t) { fs.writeFileSync(p, next); updated++; }
}
console.log(`updated: ${updated}, skipped (custom/missing): ${skipped}`);

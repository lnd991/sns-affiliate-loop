const fs = require('fs');
const path = require('path');

const CATEGORY_STYLES = {
  device: { bg: ['#0f0b1a', '#1a1038', '#080518'], glowColor: '#7c3aed', glowOpacity: 0.30, ac: ['#7c3aed', '#a855f7'], label: 'PC &amp; DEVICES', labelColor: '#a855f7', titleJa: 'PC・機器', subtitleJa: '道具を選ぶ', pattern: true },
  desk: { bg: ['#0b1428', '#153058', '#0b1428'], glowColor: '#2563eb', glowOpacity: 0.22, ac: ['#2563eb', '#3b82f6'], label: 'DESK ENVIRONMENT', labelColor: '#3b82f6', titleJa: 'デスク環境', subtitleJa: '作業場を整える', pattern: false },
  network: { bg: ['#1a1208', '#3d1f0a', '#1a1208'], glowColor: '#ea580c', glowOpacity: 0.22, ac: ['#ea580c', '#fb923c'], label: 'NETWORK', labelColor: '#fb923c', titleJa: 'ネットワーク', subtitleJa: '接続を守る', pattern: false },
  business: { bg: ['#1f0808', '#4a1212', '#1f0808'], glowColor: '#dc2626', glowOpacity: 0.22, ac: ['#dc2626', '#ef4444'], label: 'BUSINESS', labelColor: '#ef4444', titleJa: 'ビジネス実務', subtitleJa: '手続きを確実に', pattern: false },
  learn: { bg: ['#08120b', '#0a2d1a', '#060c08'], glowColor: '#059669', glowOpacity: 0.30, ac: ['#059669', '#10b981'], label: 'LEARNING', labelColor: '#10b981', titleJa: '学び・スキル', subtitleJa: '学びを続ける', pattern: true },
  ai: { bg: ['#051018', '#062028', '#08121a'], glowColor: '#0891b2', glowOpacity: 0.25, ac: ['#0891b2', '#06b6d4'], label: 'AI TOOLS', labelColor: '#06b6d4', titleJa: 'AI活用', subtitleJa: '在宅ワークと学びに取り入れる', pattern: true },
};

function generateStyle1(category, number, style) {
  const { bg, glowColor, glowOpacity, ac, label, labelColor, titleJa, subtitleJa, pattern, patternColor='#ffffff', patternOpacity=0.05 } = style;
  const bgId = `bg${number}`, glowId = `glow${number}`, acId = `ac${number}`, dotsId = `dots${number}`;
  const gradientStops = ac.length === 2 ? `<stop stop-color="${ac[0]}"/><stop offset="1" stop-color="${ac[1]}"/>` : `<stop offset="0" stop-color="${ac[0]}"/><stop offset="0.55" stop-color="${ac[1]}"/><stop offset="1" stop-color="${ac[2]}"/>`;
  const patternDef = pattern ? `<pattern id="${dotsId}" width="30" height="30" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1.2" fill="${patternColor}" opacity="${patternOpacity}"/></pattern>` : '';
  const patternRect = pattern ? `<rect width="1200" height="675" fill="url(#${dotsId})"/>` : '';
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-label="${titleJa}のイメージ"><defs><linearGradient id="${bgId}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${bg[0]}"/><stop offset="0.5" stop-color="${bg[1]}"/><stop offset="1" stop-color="${bg[2]}"/></linearGradient><radialGradient id="${glowId}" cx="50%" cy="50%" r="50%"><stop stop-color="${glowColor}" stop-opacity="${glowOpacity}"/><stop offset="1" stop-color="${glowColor}" stop-opacity="0"/></radialGradient><linearGradient id="${acId}" x1="0" y1="0" x2="1" y2="1">${gradientStops}</linearGradient>${patternDef}</defs><rect width="1200" height="675" fill="url(#${bgId})"/>${patternRect}<circle cx="870" cy="330" r="380" fill="url(#${glowId})"/><g stroke="#ffffff" opacity=".10" fill="none"><path d="M56 96 V56 H96"/><path d="M1104 56 H1144 V96"/><path d="M56 579 V619 H96"/><path d="M1104 619 H1144 V579"/></g><g font-family="'Helvetica Neue',Helvetica,Arial,sans-serif"><text x="88" y="250" fill="${labelColor}" font-size="16" letter-spacing="5" opacity=".9">${label}</text><rect x="88" y="276" width="52" height="4" rx="2" fill="url(#${acId})"/><text x="84" y="352" fill="#ffffff" font-size="60" font-weight="700" font-family="'Noto Sans JP','Hiragino Sans','Yu Gothic',sans-serif">${titleJa}</text><text x="88" y="394" fill="#ffffff" font-size="19" opacity=".5" font-family="'Noto Sans JP','Hiragino Sans','Yu Gothic',sans-serif">${subtitleJa}</text></g><text x="76" y="628" font-family="Helvetica,Arial,sans-serif" font-size="140" font-weight="900" fill="#ffffff" opacity=".06">${number}</text><line x1="560" y1="150" x2="560" y2="525" stroke="#ffffff" opacity=".07"/><g fill="none" stroke="url(#${acId})" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="790" y="270" width="180" height="180" rx="18"/><rect x="830" y="310" width="100" height="100" rx="10" opacity=".6"/><path d="M820 270 V240 M850 270 V240 M880 270 V240 M910 270 V240 M940 270 V240"/><path d="M820 450 V480 M850 450 V480 M880 450 V480 M910 450 V480 M940 450 V480"/><path d="M790 300 H760 M790 330 H760 M790 360 H760 M790 390 H760 M790 420 H760"/><path d="M970 300 H1000 M970 330 H1000 M970 360 H1000 M970 390 H1000 M970 420 H1000"/><g opacity=".6" stroke-width="2"><path d="M760 330 H700 V250 H650"/><path d="M1000 390 H1060 V470 H1100"/><path d="M760 420 H690 V520 H640"/><path d="M1000 300 H1070 V220 H1110"/></g><g fill="url(#${acId})" stroke="none"><circle cx="650" cy="250" r="6"/><circle cx="1100" cy="470" r="6"/><circle cx="640" cy="520" r="6"/><circle cx="1110" cy="220" r="6"/></g></g></svg>`;
}
function generateStyle2(category, number, style) {
  const { bg, glowColor, glowOpacity, ac, label, labelColor, titleJa, subtitleJa } = style;
  const bgId = `bg${number}`, glowId = `glow${number}`, acId = `ac${number}`;
  const gradientStops = ac.length === 2 ? `<stop stop-color="${ac[0]}"/><stop offset="1" stop-color="${ac[1]}"/>` : `<stop offset="0" stop-color="${ac[0]}"/><stop offset="0.55" stop-color="${ac[1]}"/><stop offset="1" stop-color="${ac[2]}"/>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675"><defs><linearGradient id="${bgId}" x1="0" y1="0" x2="1200" y2="675"><stop stop-color="${bg[0]}"/><stop offset="0.5" stop-color="${bg[1]}"/><stop offset="1" stop-color="${bg[2]}"/></linearGradient><linearGradient id="${acId}" x1="0" y1="0" x2="1" y2="1">${gradientStops}</linearGradient><radialGradient id="${glowId}" cx="50%" cy="50%" r="50%"><stop stop-color="${glowColor}" stop-opacity="${glowOpacity}"/><stop offset="1" stop-color="${glowColor}" stop-opacity="0"/></radialGradient></defs><rect width="1200" height="675" fill="url(#${bgId})"/><circle cx="820" cy="330" r="300" fill="url(#${glowId})"/><g fill="none" stroke="url(#${acId})" stroke-linecap="round"><circle cx="820" cy="330" r="90" stroke-width="2" opacity="0.55"/><circle cx="820" cy="330" r="160" stroke-width="1.5" opacity="0.4" stroke-dasharray="10 8"/><circle cx="820" cy="330" r="230" stroke-width="1.5" opacity="0.3"/><circle cx="820" cy="330" r="300" stroke-width="1" opacity="0.18" stroke-dasharray="4 10"/></g><g fill="url(#${acId})"><circle cx="820" cy="330" r="10"/><circle cx="910" cy="330" r="7" opacity="0.9"/><circle cx="707" cy="217" r="6" opacity="0.7"/><circle cx="961" cy="443" r="5" opacity="0.6"/><circle cx="607" cy="416" r="5" opacity="0.5"/><circle cx="988" cy="162" r="4" opacity="0.45"/></g><g stroke="#fff" stroke-width="1" opacity="0.18"><line x1="820" y1="330" x2="910" y2="330"/><line x1="820" y1="330" x2="707" y2="217"/></g><text x="72" y="640" font-family="Helvetica,Arial,sans-serif" font-size="150" font-weight="900" fill="#fff" opacity="0.08">${number}</text><text x="72" y="80" font-family="Helvetica,Arial,sans-serif" font-size="15" fill="${labelColor}" opacity="0.8" letter-spacing="0.4em">${label}</text></svg>`;
}

const articles = [
  {file: '2026-12-15-display-resolution-changed.md', cat: 'device', num: 55001},
  {file: '2026-12-15-monitor-speaker-no-sound.md', cat: 'device', num: 55002},
  {file: '2026-12-15-webcam-image-freezes.md', cat: 'device', num: 55003},
  {file: '2026-12-15-smartphone-auto-brightness-trouble.md', cat: 'device', num: 55004},
  {file: '2026-12-15-printer-wifi-disconnect-check.md', cat: 'device', num: 55005},
  {file: '2026-12-15-plant-repotting-check.md', cat: 'desk', num: 55006},
  {file: '2026-12-15-desk-fan-dust-cleaning.md', cat: 'desk', num: 55007},
  {file: '2026-12-15-desk-drawer-labeling.md', cat: 'desk', num: 55008},
  {file: '2026-12-15-humidifier-tank-slime-check.md', cat: 'desk', num: 55009},
  {file: '2026-12-15-smartphone-wifi-auto-connect-off.md', cat: 'network', num: 55010},
  {file: '2026-12-15-mobile-data-usage-check.md', cat: 'network', num: 55011},
  {file: '2026-12-15-internet-contract-renewal-check.md', cat: 'network', num: 55012},
  {file: '2026-12-15-wifi-many-devices-check.md', cat: 'network', num: 55013},
  {file: '2026-12-15-email-cc-decision-check.md', cat: 'business', num: 55014},
  {file: '2026-12-15-meeting-cancellation-notice.md', cat: 'business', num: 55015},
  {file: '2026-12-15-year-end-greeting-send-check.md', cat: 'business', num: 55016},
  {file: '2026-12-15-learn-vocabulary-notebook-method.md', cat: 'learn', num: 55017},
  {file: '2026-12-15-learn-note-photo-organizing.md', cat: 'learn', num: 55018},
  {file: '2026-12-15-ai-email-tone-check.md', cat: 'ai', num: 55019},
  {file: '2026-12-15-ai-practice-question-check.md', cat: 'ai', num: 55020},
];

const imgDir = path.join(__dirname, '..', 'docs', 'assets', 'img');
for (const a of articles) {
  const style = CATEGORY_STYLES[a.cat];
  let svg;
  if (['device','learn','ai'].includes(a.cat)) svg = generateStyle1(a.cat, a.num, style);
  else svg = generateStyle2(a.cat, a.num, style);
  fs.writeFileSync(path.join(imgDir, `post-${a.num}.svg`), svg);
  console.log(`updated post-${a.num}.svg (${a.cat})`);
}
console.log('done');
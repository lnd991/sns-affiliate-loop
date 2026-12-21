#!/usr/bin/env node
// Generates category-based hero SVGs for posts.
//
// The art is category specific (desk / device / network / learn / business)
// on a shared editorial layout, so every post in a category reads as part of
// the same family while the post number keeps each image distinct.
//
// Existing image files are left untouched so the look of published posts does
// not change. Only missing images are created. Use --force to redraw all of
// them in the current style.
//
// Usage: node scripts/generate-post-svgs.js [--dry] [--force]

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const imgDir = path.join(root, 'docs', 'assets', 'img');
const dry = process.argv.includes('--dry');
const force = process.argv.includes('--force');

const categories = {
  desk: {
    en: 'DESK ENVIRONMENT', ja: 'デスク環境', tagline: '作業環境を整える',
    bgMid: '#0f2038', a1: '#3b82f6', a2: '#7dd3fc',
  },
  device: {
    en: 'PC & DEVICES', ja: 'PC・機器', tagline: '道具を選ぶ',
    bgMid: '#1c1638', a1: '#a855f7', a2: '#e879f9',
  },
  network: {
    en: 'NETWORK', ja: '回線・通信', tagline: 'つながりを保つ',
    bgMid: '#2a1a10', a1: '#fb923c', a2: '#fde68a',
  },
  learn: {
    en: 'LEARNING', ja: '学び・スキル', tagline: '学びを続ける',
    bgMid: '#0e2b20', a1: '#34d399', a2: '#a7f3d0',
  },
  business: {
    en: 'BUSINESS', ja: '実務・事業', tagline: '仕事を回す',
    bgMid: '#2b1014', a1: '#f87171', a2: '#fecaca',
  },
  ai: {
    en: 'AI TOOLS', ja: 'AI活用', tagline: 'AIを使いこなす',
    bgMid: '#02141e', a1: '#06b6d4', a2: '#67e8f9',
  },
  apps: {
    en: 'USEFUL APPS', ja: '便利アプリ', tagline: 'アプリで効率化',
    bgMid: '#2a1c08', a1: '#d97706', a2: '#fde68a',
  },
  market: {
    en: 'MARKET DATA', ja: '市場・データ', tagline: '数字を読む',
    bgMid: '#2a1020', a1: '#db2777', a2: '#f9a8d4',
  },
  default: {
    en: 'LOOP BLOG', ja: '在宅ワーク', tagline: '環境と学びのガイド',
    bgMid: '#0f2038', a1: '#3b82f6', a2: '#7dd3fc',
  },
};

const motifs = {
  desk: `
  <g fill="none" stroke="url(#ac)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
    <path d="M620 470 H1080"/>
    <path d="M662 470 V536 M1038 470 V536"/>
    <rect x="770" y="295" width="230" height="135" rx="12"/>
    <path d="M885 430 V470 M848 470 H922"/>
    <g stroke-width="2" opacity=".55">
      <path d="M802 327 H968"/>
      <path d="M802 355 H938"/>
      <path d="M802 383 H898"/>
    </g>
    <rect x="802" y="446" width="130" height="24" rx="6" opacity=".8"/>
    <path d="M1010 470 V440 H1044 V470 A12 12 0 0 1 1032 482 H1022 A12 12 0 0 1 1010 470 Z"/>
    <path d="M1044 448 A10 10 0 0 1 1044 466"/>
    <path d="M700 470 V438 M700 438 C682 430 674 410 686 400 C698 404 702 422 700 438 M700 438 C718 430 726 410 714 400 C702 404 698 422 700 438"/>
  </g>
  <path d="M968 470 L930 380 M1002 470 L1040 380" stroke="url(#ac)" opacity=".14" stroke-width="20" stroke-linecap="round"/>`,

  device: `
  <g fill="none" stroke="url(#ac)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
    <rect x="790" y="270" width="180" height="180" rx="18"/>
    <rect x="830" y="310" width="100" height="100" rx="10" opacity=".6"/>
    <path d="M820 270 V240 M850 270 V240 M880 270 V240 M910 270 V240 M940 270 V240"/>
    <path d="M820 450 V480 M850 450 V480 M880 450 V480 M910 450 V480 M940 450 V480"/>
    <path d="M790 300 H760 M790 330 H760 M790 360 H760 M790 390 H760 M790 420 H760"/>
    <path d="M970 300 H1000 M970 330 H1000 M970 360 H1000 M970 390 H1000 M970 420 H1000"/>
    <g opacity=".6" stroke-width="2">
      <path d="M760 330 H700 V250 H650"/>
      <path d="M1000 390 H1060 V470 H1100"/>
      <path d="M760 420 H690 V520 H640"/>
      <path d="M1000 300 H1070 V220 H1110"/>
    </g>
    <g fill="url(#ac)" stroke="none">
      <circle cx="650" cy="250" r="6"/>
      <circle cx="1100" cy="470" r="6"/>
      <circle cx="640" cy="520" r="6"/>
      <circle cx="1110" cy="220" r="6"/>
    </g>
  </g>`,

  network: `
  <g fill="none" stroke="url(#ac)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
    <rect x="760" y="400" width="220" height="90" rx="14"/>
    <circle cx="800" cy="445" r="5" fill="url(#ac)"/>
    <path d="M830 445 H900" opacity=".5"/>
    <path d="M800 400 V342 M940 400 V342"/>
    <g stroke-width="3">
      <path d="M810 342 A60 60 0 0 1 930 342" opacity=".95"/>
      <path d="M770 342 A100 100 0 0 1 970 342" opacity=".6"/>
      <path d="M730 342 A140 140 0 0 1 1010 342" opacity=".32"/>
    </g>
    <circle cx="870" cy="342" r="7" fill="url(#ac)" stroke="none"/>
    <g opacity=".55" stroke-width="2" stroke-dasharray="5 9">
      <path d="M980 470 C1050 470 1050 540 1110 540"/>
      <path d="M760 470 C690 470 690 540 640 540"/>
      <path d="M980 430 C1060 420 1080 300 1120 260"/>
    </g>
    <g fill="url(#ac)" stroke="none">
      <circle cx="1110" cy="540" r="5"/>
      <circle cx="640" cy="540" r="5"/>
      <circle cx="1120" cy="260" r="5"/>
    </g>
  </g>`,

  learn: `
  <g fill="none" stroke="url(#ac)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
    <path d="M700 480 C760 450 830 450 870 470 C910 450 980 450 1040 480"/>
    <path d="M700 480 V382 C760 352 830 352 870 372 C910 352 980 352 1040 382 V480"/>
    <path d="M870 372 V470" opacity=".6"/>
    <g opacity=".5" stroke-width="2">
      <path d="M730 402 C780 382 830 382 850 397"/>
      <path d="M730 432 C780 412 830 412 850 427"/>
      <path d="M890 397 C910 382 960 382 1010 402"/>
      <path d="M890 427 C910 412 960 412 1010 432"/>
    </g>
    <circle cx="870" cy="272" r="52"/>
    <path d="M855 247 L900 272 L855 297 Z" fill="url(#ac)" stroke="none"/>
    <g fill="url(#ac)" stroke="none" opacity=".7">
      <circle cx="700" cy="260" r="5"/>
      <circle cx="1040" cy="280" r="4"/>
      <circle cx="990" cy="220" r="3"/>
      <circle cx="745" cy="320" r="3"/>
    </g>
  </g>`,

  business: `
  <g fill="none" stroke="url(#ac)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
    <rect x="790" y="250" width="190" height="240" rx="12" opacity=".35" transform="rotate(-7 885 370)"/>
    <rect x="812" y="270" width="190" height="240" rx="12"/>
    <path d="M847 315 H967 M847 345 H947 M847 375 H907" opacity=".55" stroke-width="2"/>
    <path d="M850 470 V440 M890 470 V408 M930 470 V424 M970 470 V392" stroke-width="12" opacity=".85"/>
    <path d="M840 478 H985" opacity=".5"/>
    <circle cx="1040" cy="470" r="42"/>
    <path d="M1020 470 H1060 M1040 450 V490" opacity=".5"/>
    <path d="M1010 300 L1070 240 M1070 240 H1040 M1070 240 V270" opacity=".7"/>
  </g>`,

  ai: `
  <g fill="none" stroke="url(#ac)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
    <rect x="820" y="290" width="160" height="160" rx="22"/>
    <rect x="860" y="330" width="80" height="80" rx="12" opacity=".6"/>
    <path d="M850 290 V260 M890 290 V260 M930 290 V260 M850 450 V480 M890 450 V480 M930 450 V480"/>
    <path d="M820 320 H790 M820 360 H790 M820 400 H790 M980 320 H1010 M980 360 H1010 M980 400 H1010"/>
    <g opacity=".55" stroke-width="2" stroke-dasharray="5 9">
      <path d="M790 320 C730 320 730 240 670 240"/>
      <path d="M1010 400 C1070 400 1070 480 1130 480"/>
      <path d="M900 480 C900 540 820 540 820 580"/>
    </g>
    <g fill="url(#ac)" stroke="none">
      <circle cx="670" cy="240" r="5"/>
      <circle cx="1130" cy="480" r="5"/>
      <circle cx="820" cy="580" r="5"/>
    </g>
  </g>`,

  apps: `
  <g fill="none" stroke="url(#ac)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
    <rect x="760" y="250" width="120" height="120" rx="26"/>
    <rect x="920" y="250" width="120" height="120" rx="26" opacity=".8"/>
    <rect x="760" y="410" width="120" height="120" rx="26" opacity=".8"/>
    <rect x="920" y="410" width="120" height="120" rx="26" opacity=".6"/>
    <g stroke-width="2">
      <path d="M790 290 H850 M790 310 H832 M790 330 H812"/>
      <circle cx="980" cy="296" r="20"/>
      <path d="M980 284 V298 L990 304"/>
      <path d="M786 482 H854 M786 502 H838 M786 522 H816"/>
      <path d="M952 442 V498 M924 470 H980"/>
    </g>
    <g opacity=".55" stroke-width="2" stroke-dasharray="5 9">
      <path d="M1080 310 C1120 310 1120 250 1130 230"/>
      <path d="M1080 470 C1120 470 1120 530 1130 550"/>
      <path d="M700 310 C660 310 660 250 650 230"/>
    </g>
    <g fill="url(#ac)" stroke="none">
      <circle cx="1130" cy="230" r="5"/>
      <circle cx="1130" cy="550" r="5"/>
      <circle cx="650" cy="230" r="5"/>
    </g>
  </g>`,

  market: `
  <g fill="none" stroke="url(#ac)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
    <path d="M720 540 H1100" opacity=".7"/>
    <path d="M720 540 V250" opacity=".7"/>
    <rect x="760" y="420" width="46" height="120" rx="6"/>
    <rect x="826" y="380" width="46" height="160" rx="6" opacity=".85"/>
    <rect x="892" y="330" width="46" height="210" rx="6" opacity=".7"/>
    <rect x="958" y="360" width="46" height="180" rx="6" opacity=".55"/>
    <rect x="1024" y="290" width="46" height="250" rx="6" opacity=".4"/>
    <path d="M740 460 L830 400 L900 420 L980 330 L1060 280" stroke-width="3"/>
    <circle cx="1060" cy="280" r="8" fill="url(#ac)" stroke="none"/>
    <g opacity=".5" stroke-width="2" stroke-dasharray="5 9">
      <path d="M720 540 C660 540 660 560 630 560"/>
    </g>
    <g fill="url(#ac)" stroke="none" opacity=".75">
      <circle cx="630" cy="560" r="5"/>
    </g>
  </g>`,
};

function sparklePath(cx, cy, r) {
  const k = Math.round(r * 0.16);
  return `M${cx} ${cy - r} Q${cx + k} ${cy - k} ${cx + r} ${cy} Q${cx + k} ${cy + k} ${cx} ${cy + r} Q${cx - k} ${cy + k} ${cx - r} ${cy} Q${cx - k} ${cy - k} ${cx} ${cy - r} Z`;
}

// AI category hero: aurora glow + prompt card motif.
// The card layout (left text block, big number watermark) matches the other
// categories so the whole site reads as one family, while the aurora wash,
// glass prompt card and sparkle give AI articles their own identity.
// Small details (sparkle/dot positions, skeleton line lengths) are seeded by
// the post number so neighbouring cards do not look identical.
function aiHero(num) {
  let seed = (num * 7919 + 13) % 4294967296;
  const rand = () => {
    seed = (seed * 1664525 + 1013904223) % 4294967296;
    return seed / 4294967296;
  };
  const ri = (min, max) => Math.round(min + rand() * (max - min));
  const sparkMain = { cx: ri(1090, 1150), cy: ri(150, 205), r: ri(28, 42) };
  const sparkSmall = { cx: ri(665, 710), cy: ri(515, 555), r: ri(15, 23) };
  const aur1 = { cx: ri(950, 1020), cy: ri(150, 195), o: (0.13 + rand() * 0.06).toFixed(2) };
  const aur2 = { cx: ri(730, 800), cy: ri(500, 545), o: (0.11 + rand() * 0.06).toFixed(2) };
  const line1 = ri(285, 320);
  const line2 = ri(330, 365);
  const line3 = ri(195, 245);
  const dots = [
    { cx: ri(685, 705), cy: ri(240, 260), r: ri(3, 5) },
    { cx: ri(1135, 1155), cy: ri(445, 465), r: ri(4, 6) },
    { cx: ri(1050, 1075), cy: ri(550, 575), r: ri(3, 4) },
    { cx: ri(720, 745), cy: ri(150, 175), r: ri(2, 4) },
  ];
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-label="AI活用のイメージ">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#050914"/>
      <stop offset="0.5" stop-color="#062a33"/>
      <stop offset="1" stop-color="#0d1030"/>
    </linearGradient>
    <radialGradient id="glow" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="#22d3ee" stop-opacity="0.30"/>
      <stop offset="1" stop-color="#22d3ee" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ac" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#22d3ee"/>
      <stop offset="0.55" stop-color="#818cf8"/>
      <stop offset="1" stop-color="#a5f3fc"/>
    </linearGradient>
    <pattern id="dots" width="30" height="30" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1.2" fill="#ffffff" opacity="0.05"/>
    </pattern>
  </defs>
  <rect width="1200" height="675" fill="url(#bg)"/>
  <rect width="1200" height="675" fill="url(#dots)"/>
  <circle cx="870" cy="330" r="380" fill="url(#glow)"/>
  <ellipse cx="${aur1.cx}" cy="${aur1.cy}" rx="260" ry="120" fill="#22d3ee" opacity="${aur1.o}"/>
  <ellipse cx="${aur2.cx}" cy="${aur2.cy}" rx="300" ry="140" fill="#818cf8" opacity="${aur2.o}"/>
  <ellipse cx="1010" cy="500" rx="180" ry="100" fill="#34d399" opacity=".10"/>

  <g stroke="#ffffff" opacity=".10" fill="none">
    <path d="M56 96 V56 H96"/>
    <path d="M1104 56 H1144 V96"/>
    <path d="M56 579 V619 H96"/>
    <path d="M1104 619 H1144 V579"/>
  </g>

  <g font-family="'Helvetica Neue',Helvetica,Arial,sans-serif">
    <text x="88" y="250" fill="#67e8f9" font-size="16" letter-spacing="5" opacity=".9">AI TOOLS</text>
    <rect x="88" y="276" width="52" height="4" rx="2" fill="url(#ac)"/>
    <text x="84" y="352" fill="#ffffff" font-size="60" font-weight="700" font-family="'Noto Sans JP','Hiragino Sans','Yu Gothic',sans-serif">AI活用</text>
    <text x="88" y="394" fill="#ffffff" font-size="19" opacity=".55" font-family="'Noto Sans JP','Hiragino Sans','Yu Gothic',sans-serif">AIを使いこなす</text>
  </g>
  <text x="76" y="628" font-family="Helvetica,Arial,sans-serif" font-size="140" font-weight="900" fill="#ffffff" opacity=".06">${num}</text>

  <g>
    <rect x="725" y="205" width="430" height="285" rx="22" fill="#ffffff" opacity=".055"/>
    <rect x="725" y="205" width="430" height="285" rx="22" fill="none" stroke="url(#ac)" stroke-width="1.6" opacity=".75"/>
    <circle cx="765" cy="245" r="6" fill="#22d3ee" opacity=".9"/>
    <circle cx="792" cy="245" r="6" fill="#818cf8" opacity=".9"/>
    <circle cx="819" cy="245" r="6" fill="#a5f3fc" opacity=".9"/>
    <g fill="url(#ac)">
      <rect x="765" y="285" width="${line1}" height="17" rx="8.5" opacity=".85"/>
      <rect x="765" y="322" width="${line2}" height="17" rx="8.5" opacity=".5"/>
      <rect x="765" y="359" width="${line3}" height="17" rx="8.5" opacity=".3"/>
    </g>
    <rect x="765" y="415" width="3" height="26" rx="1.5" fill="#a5f3fc"/>
    <rect x="790" y="420" width="120" height="16" rx="8" fill="#ffffff" opacity=".22"/>
    <g fill="none" stroke="url(#ac)" stroke-width="2">
      <rect x="985" y="415" width="130" height="36" rx="18" opacity=".8"/>
    </g>
    <circle cx="1006" cy="433" r="5" fill="#22d3ee"/>
    <rect x="1020" y="428" width="72" height="10" rx="5" fill="#ffffff" opacity=".35"/>
  </g>
  <path d="${sparklePath(sparkMain.cx, sparkMain.cy, sparkMain.r)}" fill="url(#ac)"/>
  <path d="${sparklePath(sparkSmall.cx, sparkSmall.cy, sparkSmall.r)}" fill="#a5f3fc" opacity=".8"/>
  <g fill="#ffffff">
    ${dots.map((d) => `<circle cx="${d.cx}" cy="${d.cy}" r="${d.r}" opacity=".6"/>`).join('\n    ')}
  </g>
</svg>
`;
}

function hero(num, category) {
  const key = motifs[category] ? category : 'default';
  if (key === 'ai') return aiHero(num);
  const c = categories[key];
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-label="${c.ja}のイメージ">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#080c16"/>
      <stop offset="0.5" stop-color="${c.bgMid}"/>
      <stop offset="1" stop-color="#060810"/>
    </linearGradient>
    <radialGradient id="glow" cx="50%" cy="50%" r="50%">
      <stop stop-color="${c.a1}" stop-opacity="0.30"/>
      <stop offset="1" stop-color="${c.a1}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ac" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="${c.a1}"/>
      <stop offset="1" stop-color="${c.a2}"/>
    </linearGradient>
    <pattern id="dots" width="30" height="30" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1.2" fill="#ffffff" opacity="0.05"/>
    </pattern>
  </defs>
  <rect width="1200" height="675" fill="url(#bg)"/>
  <rect width="1200" height="675" fill="url(#dots)"/>
  <circle cx="870" cy="330" r="380" fill="url(#glow)"/>

  <g stroke="#ffffff" opacity=".10" fill="none">
    <path d="M56 96 V56 H96"/>
    <path d="M1104 56 H1144 V96"/>
    <path d="M56 579 V619 H96"/>
    <path d="M1104 619 H1144 V579"/>
  </g>

  <g font-family="'Helvetica Neue',Helvetica,Arial,sans-serif">
    <text x="88" y="250" fill="${c.a2}" font-size="16" letter-spacing="5" opacity=".9">${c.en.replace(/&/g, '&amp;')}</text>
    <rect x="88" y="276" width="52" height="4" rx="2" fill="url(#ac)"/>
    <text x="84" y="352" fill="#ffffff" font-size="60" font-weight="700" font-family="'Noto Sans JP','Hiragino Sans','Yu Gothic',sans-serif">${c.ja.replace(/&/g, '&amp;')}</text>
    <text x="88" y="394" fill="#ffffff" font-size="19" opacity=".5" font-family="'Noto Sans JP','Hiragino Sans','Yu Gothic',sans-serif">${c.tagline.replace(/&/g, '&amp;')}</text>
  </g>
  <text x="76" y="628" font-family="Helvetica,Arial,sans-serif" font-size="140" font-weight="900" fill="#ffffff" opacity=".06">${num}</text>

  <line x1="560" y1="150" x2="560" y2="525" stroke="#ffffff" opacity=".07"/>

  ${motifs[key]}
</svg>
`;
}

function frontMatter(text) {
  const end = text.indexOf('\n---', 4);
  return end === -1 ? '' : text.slice(0, end);
}

function field(front, key) {
  const m = front.match(new RegExp(`^${key}:\\s*(.*)$`, 'm'));
  return m ? m[1].trim().replace(/^"(.*)"$/, '$1') : '';
}

if (require.main === module) {
const usedNumbers = fs.readdirSync(imgDir)
  .map((n) => (n.match(/^post-(\d+)\.svg$/) || [])[1])
  .filter(Boolean)
  .map(Number);
let nextNumber = Math.max(0, ...usedNumbers) + 1;

const posts = fs.readdirSync(postsDir).filter((n) => n.endsWith('.md')).sort();
const seen = new Set();
let generated = 0;
let kept = 0;
let assigned = 0;

for (const name of posts) {
  const file = path.join(postsDir, name);
  const text = fs.readFileSync(file, 'utf8');
  const front = frontMatter(text);
  if (!front) continue;

  let image = field(front, 'image');
  if (!image) {
    const svgName = `post-${nextNumber++}.svg`;
    image = `/assets/img/${svgName}`;
    const line = `image: ${image}`;
    let updated;
    if (/^date:/m.test(front)) {
      updated = text.replace(/^(date:.*)$/m, `$1\n${line}`);
    } else if (/^category:/m.test(front)) {
      updated = text.replace(/^(category:.*)$/m, `$1\n${line}`);
    } else {
      updated = text.replace(/^---\r?\n/, (m) => `${m}${line}\n`);
    }
    if (dry) {
      console.log(`[dry] ${name}: add ${line}`);
    } else {
      fs.writeFileSync(file, updated);
      console.log(`${name}: add ${line}`);
    }
    assigned++;
  }

  const m = image.match(/^\/assets\/img\/(post-\d+\.svg)$/);
  if (!m) continue;
  const svgName = m[1];
  if (seen.has(svgName)) continue;
  seen.add(svgName);

  const target = path.join(imgDir, svgName);
  if (fs.existsSync(target) && !force) {
    kept++;
    continue;
  }
  const category = field(front, 'category') || 'default';
  const num = parseInt(svgName.match(/\d+/)[0], 10);
  if (dry) {
    console.log(`[dry] ${svgName} category=${category}`);
  } else {
    fs.writeFileSync(target, hero(num, category));
  }
  generated++;
}

const verb = dry ? 'Would generate' : 'Generated';
console.log(`${verb} ${generated} hero SVG(s), kept ${kept} existing${assigned ? `, assigned image to ${assigned} post(s)` : ''}.`);

const unreferenced = fs.readdirSync(imgDir)
  .filter((n) => /^post-\d+\.svg$/.test(n) && !seen.has(n));
if (unreferenced.length) console.log(`Not referenced by posts: ${unreferenced.sort().join(', ')}`);
}

module.exports = { hero, aiHero, sparklePath, categories, motifs };

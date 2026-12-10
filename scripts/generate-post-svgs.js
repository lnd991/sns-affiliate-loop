#!/usr/bin/env node
// Regenerates hero SVGs for all posts with a category-based palette
// and a pattern variant chosen by post number, so the art is varied
// instead of one repeated layout.
//
// Usage: node scripts/generate-post-svgs.js [--dry]

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const imgDir = path.join(root, 'docs', 'assets', 'img');
const dry = process.argv.includes('--dry');

const palettes = {
  desk:     { bg1: '#0f172a', bg2: '#1e3a5f', bg3: '#0f172a', a1: '#3b82f6', a2: '#60a5fa', label: 'DESK ENVIRONMENT' },
  device:   { bg1: '#1e1b4b', bg2: '#312e81', bg3: '#1e1b4b', a1: '#a855f7', a2: '#c084fc', label: 'PC &amp; DEVICES' },
  network:  { bg1: '#1c1917', bg2: '#432817', bg3: '#1c1917', a1: '#fb923c', a2: '#fdba74', label: 'NETWORK' },
  learn:    { bg1: '#0f2e22', bg2: '#14532d', bg3: '#0f2e22', a1: '#34d399', a2: '#6ee7b7', label: 'LEARNING' },
  business: { bg1: '#2d0a0a', bg2: '#7f1d1d', bg3: '#2d0a0a', a1: '#f87171', a2: '#fca5a5', label: 'BUSINESS' },
  default:  { bg1: '#0b0f19', bg2: '#1e3a5f', bg3: '#0b0f19', a1: '#3b82f6', a2: '#60a5fa', label: 'LOOP BLOG' }
};

function head(num, p) {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675">
  <defs>
    <linearGradient id="bg${num}" x1="0" y1="0" x2="1200" y2="675">
      <stop stop-color="${p.bg1}"/>
      <stop offset="0.5" stop-color="${p.bg2}"/>
      <stop offset="1" stop-color="${p.bg3}"/>
    </linearGradient>
    <linearGradient id="ac${num}" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="${p.a1}"/>
      <stop offset="1" stop-color="${p.a2}"/>
    </linearGradient>
    <radialGradient id="gl${num}" cx="50%" cy="50%" r="50%">
      <stop stop-color="${p.a1}" stop-opacity="0.22"/>
      <stop offset="1" stop-color="${p.a1}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="1200" height="675" fill="url(#bg${num})"/>`;
}

function foot(num, p) {
  return `  <text x="72" y="640" font-family="Helvetica,Arial,sans-serif" font-size="150" font-weight="900" fill="#fff" opacity="0.08">${num}</text>
  <text x="72" y="80" font-family="Helvetica,Arial,sans-serif" font-size="15" fill="${p.a2}" opacity="0.8" letter-spacing="0.4em">${p.label}</text>
</svg>
`;
}

// 0: concentric rings with nodes
function rings(num, p) {
  const cx = 820, cy = 330;
  let s = `  <circle cx="${cx}" cy="${cy}" r="300" fill="url(#gl${num})"/>
  <g fill="none" stroke="url(#ac${num})" stroke-linecap="round">
    <circle cx="${cx}" cy="${cy}" r="90" stroke-width="2" opacity="0.55"/>
    <circle cx="${cx}" cy="${cy}" r="160" stroke-width="1.5" opacity="0.4" stroke-dasharray="10 8"/>
    <circle cx="${cx}" cy="${cy}" r="230" stroke-width="1.5" opacity="0.3"/>
    <circle cx="${cx}" cy="${cy}" r="300" stroke-width="1" opacity="0.18" stroke-dasharray="4 10"/>
  </g>
  <g fill="url(#ac${num})">
    <circle cx="${cx}" cy="${cy}" r="10"/>
    <circle cx="${cx + 90}" cy="${cy}" r="7" opacity="0.9"/>
    <circle cx="${cx - 113}" cy="${cy - 113}" r="6" opacity="0.7"/>
    <circle cx="${cx + 141}" cy="${cy + 113}" r="5" opacity="0.6"/>
    <circle cx="${cx - 213}" cy="${cy + 86}" r="5" opacity="0.5"/>
    <circle cx="${cx + 168}" cy="${cy - 168}" r="4" opacity="0.45"/>
  </g>
  <g stroke="#fff" stroke-width="1" opacity="0.18">
    <line x1="${cx}" y1="${cy}" x2="${cx + 90}" y2="${cy}"/>
    <line x1="${cx}" y1="${cy}" x2="${cx - 113}" y2="${cy - 113}"/>
  </g>
`;
  return s;
}

// 1: flowing waves with dots
function waves(num, p) {
  let s = `  <circle cx="640" cy="330" r="300" fill="url(#gl${num})"/>
  <g fill="none" stroke="url(#ac${num})" stroke-linecap="round">
`;
  for (let i = 0; i < 5; i++) {
    const y = 230 + i * 50;
    const op = (0.5 - i * 0.07).toFixed(2);
    s += `    <path d="M120 ${y} Q320 ${y - 40} 520 ${y} T920 ${y} T1200 ${y - 20}" stroke-width="${2 - i * 0.2}" opacity="${op}"/>
`;
  }
  s += `  </g>
  <g fill="url(#ac${num})">
    <circle cx="320" cy="212" r="6" opacity="0.8"/>
    <circle cx="520" cy="256" r="5" opacity="0.7"/>
    <circle cx="720" cy="300" r="7" opacity="0.9"/>
    <circle cx="920" cy="344" r="5" opacity="0.6"/>
    <circle cx="420" cy="370" r="4" opacity="0.5"/>
    <circle cx="820" cy="420" r="4" opacity="0.45"/>
  </g>
`;
  return s;
}

// 2: modular grid with rounded rects
function grid(num, p) {
  const x0 = 360, y0 = 200, cell = 130, gap = 20;
  let s = `  <circle cx="700" cy="340" r="280" fill="url(#gl${num})"/>
  <g>
`;
  let k = 0;
  for (let r = 0; r < 3; r++) {
    for (let c = 0; c < 5; c++) {
      const x = x0 + c * (cell + gap);
      const y = y0 + r * (cell + gap);
      const filled = (k + num) % 3 === 0;
      const stroke = (k + num) % 4 === 1;
      if (filled) {
        s += `    <rect x="${x}" y="${y}" width="${cell}" height="${cell}" rx="16" fill="url(#ac${num})" opacity="0.85"/>
`;
      } else if (stroke) {
        s += `    <rect x="${x}" y="${y}" width="${cell}" height="${cell}" rx="16" fill="none" stroke="url(#ac${num})" stroke-width="2" opacity="0.6"/>
`;
      } else {
        s += `    <rect x="${x}" y="${y}" width="${cell}" height="${cell}" rx="16" fill="#fff" opacity="0.05"/>
`;
      }
      k++;
    }
  }
  s += `  </g>
`;
  return s;
}

// 3: diagonal ribbons
function ribbons(num, p) {
  let s = `  <circle cx="600" cy="330" r="320" fill="url(#gl${num})"/>
  <g stroke="url(#ac${num})" stroke-linecap="round" fill="none">
    <path d="M120 560 L520 160" stroke-width="3" opacity="0.55"/>
    <path d="M220 600 L620 200" stroke-width="2" opacity="0.4"/>
    <path d="M320 640 L720 240" stroke-width="1.5" opacity="0.3"/>
    <path d="M480 640 L880 240" stroke-width="1.5" opacity="0.25" stroke-dasharray="12 10"/>
    <path d="M620 640 L1020 240" stroke-width="1" opacity="0.18" stroke-dasharray="6 12"/>
  </g>
  <g fill="url(#ac${num})">
    <circle cx="520" cy="160" r="9"/>
    <circle cx="720" cy="240" r="6" opacity="0.8"/>
    <circle cx="320" cy="640" r="6" opacity="0.7"/>
    <circle cx="880" cy="240" r="5" opacity="0.6"/>
    <circle cx="120" cy="560" r="7" opacity="0.7"/>
    <circle cx="1020" cy="240" r="4" opacity="0.5"/>
  </g>
`;
  return s;
}

// 4: radial fan of arcs
function fan(num, p) {
  const cx = 780, cy = 420;
  let s = `  <circle cx="${cx}" cy="${cy}" r="300" fill="url(#gl${num})"/>
  <g fill="none" stroke="url(#ac${num})" stroke-linecap="round">
`;
  for (let i = 0; i < 9; i++) {
    const r = 70 + i * 32;
    const op = (0.55 - i * 0.045).toFixed(2);
    const sw = Math.max(1, 3 - i * 0.2).toFixed(1);
    s += `    <path d="M${cx - r} ${cy} A${r} ${r} 0 0 1 ${cx} ${cy - r}" stroke-width="${sw}" opacity="${op}"/>
`;
  }
  s += `  </g>
  <g fill="url(#ac${num})">
    <circle cx="${cx}" cy="${cy}" r="8"/>
    <circle cx="${cx - 70}" cy="${cy}" r="5" opacity="0.8"/>
    <circle cx="${cx}" cy="${cy - 198}" r="5" opacity="0.6"/>
    <circle cx="${cx - 134}" cy="${cy - 166}" r="4" opacity="0.5"/>
  </g>
  <g stroke="#fff" stroke-width="1" opacity="0.15">
    <line x1="${cx}" y1="${cy}" x2="${cx - 230}" y2="${cy}"/>
    <line x1="${cx}" y1="${cy}" x2="${cx}" y2="${cy - 230}"/>
  </g>
`;
  return s;
}

const patterns = [rings, waves, grid, ribbons, fan];

function numFromName(name) {
  const m = name.match(/post-(\d+)\.svg$/);
  return m ? parseInt(m[1], 10) : 0;
}

// collect posts and their image/category
const posts = fs.readdirSync(postsDir).filter((n) => n.endsWith('.md'));
let count = 0;
const seen = new Set();
for (const name of posts) {
  const text = fs.readFileSync(path.join(postsDir, name), 'utf8');
  const fm = (key) => {
    const m = text.match(new RegExp(`^${key}:\\s*(.*)$`, 'm'));
    return m ? m[1].trim().replace(/^"(.*)"$/, '$1') : '';
  };
  const image = fm('image');
  const category = fm('category') || 'default';
  const m = image.match(/^\/assets\/img\/(post-\d+\.svg)$/);
  if (!m) continue;
  const file = m[1];
  const num = numFromName(file);
  const p = palettes[category] || palettes.default;
  const pattern = patterns[num % patterns.length];
  const svg = head(num, p) + pattern(num, p) + foot(num, p);
  if (dry) {
    console.log(`[dry] ${file} category=${category} pattern=${num % patterns.length}`);
  } else {
    fs.writeFileSync(path.join(imgDir, file), svg);
  }
  seen.add(file);
  count++;
}

console.log(`${dry ? 'Would regenerate' : 'Regenerated'} ${count} post SVGs.`);
const skipped = fs.readdirSync(imgDir).filter((n) => /^post-\d+\.svg$/.test(n) && !seen.has(n));
if (skipped.length) console.log(`Not referenced by posts: ${skipped.sort().join(', ')}`);
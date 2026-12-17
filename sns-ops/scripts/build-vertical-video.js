#!/usr/bin/env node
'use strict';

// Self-contained 1080x1920 video builder for sns-ops.
// It uses Windows Japanese TTS (Haruka) + ffmpeg (gradients/ass/libx264).
// It writes only under sns-ops/assets/video/ and does not touch other sessions.

const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const snsRoot = path.resolve(__dirname, '..');
const args = process.argv.slice(2);
const arg = (name, fallback) => {
  const found = args.find((a) => a.startsWith(`--${name}=`));
  return found ? found.slice(name.length + 3) : fallback;
};

const specPath = path.resolve(arg('spec'));
if (!fs.existsSync(specPath)) {
  console.error(`spec not found: ${specPath}`);
  process.exit(1);
}
const spec = JSON.parse(fs.readFileSync(specPath, 'utf8'));
if (!spec.slug || !Array.isArray(spec.scenes) || spec.scenes.length === 0) {
  console.error('spec needs slug and scenes');
  process.exit(1);
}

const outPath = path.resolve(arg('out', path.join(snsRoot, 'assets', 'video', `${spec.slug}.mp4`)));
const workDir = path.join(snsRoot, 'assets', 'video', spec.slug);
fs.mkdirSync(workDir, { recursive: true });
fs.mkdirSync(path.dirname(outPath), { recursive: true });

const GAP = 0.35;
const TAIL = 1.2;
const FPS = 30;
const W = 1080;
const H = 1920;
const FONT = 'Yu Gothic';
const VOICE = spec.voice || 'Microsoft Haruka Desktop';

function probeDuration(file) {
  const out = execFileSync('ffprobe', [
    '-v', 'error', '-show_entries', 'format=duration', '-of', 'default=nk=1:nw=1', file
  ]);
  return Number.parseFloat(String(out).trim());
}

function synthesize(text, wavPath) {
  const txtPath = wavPath.replace(/\.wav$/i, '.txt');
  fs.writeFileSync(txtPath, text, 'utf8');
  execFileSync('powershell.exe', [
    '-NoProfile', '-ExecutionPolicy', 'Bypass',
    '-File', path.join(__dirname, 'tts-haruka.ps1'),
    '-TextFile', txtPath, '-OutFile', wavPath, '-Voice', VOICE
  ], { stdio: ['ignore', 'inherit', 'inherit'] });
}

function readWav(file) {
  const buf = fs.readFileSync(file);
  if (buf.toString('ascii', 0, 4) !== 'RIFF' || buf.toString('ascii', 8, 12) !== 'WAVE') {
    throw new Error(`not a RIFF/WAVE file: ${file}`);
  }
  let offset = 12;
  let fmt = null;
  let data = null;
  while (offset + 8 <= buf.length) {
    const id = buf.toString('ascii', offset, offset + 4);
    const size = buf.readUInt32LE(offset + 4);
    const body = offset + 8;
    if (id === 'fmt ') fmt = buf.subarray(body, body + size);
    if (id === 'data') data = buf.subarray(body, body + size);
    offset = body + size + (size % 2);
  }
  if (!fmt || !data) throw new Error(`missing fmt/data chunk: ${file}`);
  return { fmt, data };
}

function concatWavs(files, gapSeconds, outFile) {
  const parts = files.map(readWav);
  const fmt = parts[0].fmt.subarray(0, 16);
  if (parts[0].fmt.length < 16) throw new Error('expected a PCM fmt chunk');
  for (const part of parts) {
    if (part.fmt.length < 16 || !part.fmt.subarray(0, 16).equals(fmt)) {
      throw new Error('segment WAV formats differ');
    }
  }
  const channels = fmt.readUInt16LE(2);
  const sampleRate = fmt.readUInt32LE(4);
  const bits = fmt.readUInt16LE(14);
  const bytesPerFrame = channels * (bits / 8);
  const silence = Buffer.alloc(Math.round(sampleRate * gapSeconds) * bytesPerFrame);
  const chunks = [];
  parts.forEach((part, i) => {
    if (i > 0) chunks.push(silence);
    chunks.push(part.data);
  });
  const data = Buffer.concat(chunks);
  const header = Buffer.alloc(44);
  header.write('RIFF', 0);
  header.writeUInt32LE(36 + data.length, 4);
  header.write('WAVE', 8);
  header.write('fmt ', 12);
  header.writeUInt32LE(16, 16);
  fmt.copy(header, 20, 0, 16);
  header.write('data', 36);
  header.writeUInt32LE(data.length, 40);
  fs.writeFileSync(outFile, Buffer.concat([header, data]));
}

function assTime(seconds) {
  let cs = Math.round(seconds * 100);
  const h = Math.floor(cs / 360000);
  cs %= 360000;
  const m = Math.floor(cs / 6000);
  cs %= 6000;
  const s = Math.floor(cs / 100);
  const c = cs % 100;
  const p = (n) => String(n).padStart(2, '0');
  return `${h}:${p(m)}:${p(s)}.${p(c)}`;
}

function assColor(hex) {
  const h = String(hex || '#FFFFFF').replace('#', '').padEnd(6, 'F');
  return `&H00${h.slice(4, 6)}${h.slice(2, 4)}${h.slice(0, 2)}`.toUpperCase();
}

function escapeAss(text) {
  return String(text || '')
    .replace(/\\/g, '\\\\')
    .replace(/\{/g, '\\{')
    .replace(/\}/g, '\\}')
    .replace(/\r?\n/g, ' ');
}

function wrap(text, maxChars) {
  return String(text || '')
    .split(/\r?\n/)
    .map((part) => {
      const chars = [...escapeAss(part)];
      if (chars.length <= maxChars) return chars.join('');
      const lines = [];
      for (let i = 0; i < chars.length; i += maxChars) lines.push(chars.slice(i, i + maxChars).join(''));
      return lines.join('\\N');
    })
    .join('\\N');
}

function dialogue(style, start, end, text, x, y) {
  if (!text) return '';
  return `Dialogue: 0,${assTime(start)},${assTime(end)},${style},,0,0,0,,{\\an5\\pos(${x},${y})}${text}`;
}

function buildAss(spec, starts, durations, total) {
  const accent = assColor(spec.accent || '#38BDF8');
  const lines = [];
  lines.push('[Script Info]');
  lines.push('ScriptType: v4.00+');
  lines.push(`PlayResX: ${W}`);
  lines.push(`PlayResY: ${H}`);
  lines.push('WrapStyle: 2');
  lines.push('ScaledBorderAndShadow: yes');
  lines.push('');
  lines.push('[V4+ Styles]');
  lines.push('Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding');
  lines.push(`Style: Hook,${FONT},92,&H00FFFFFF,&H000000FF,&H00101828,&H80000000,-1,0,0,0,100,100,0,0,1,5,0,5,60,60,60,1`);
  lines.push(`Style: Headline,${FONT},76,&H00FFFFFF,&H000000FF,&H00101828,&H80000000,-1,0,0,0,100,100,0,0,1,4,0,5,60,60,60,1`);
  lines.push(`Style: Sub,${FONT},50,&H00CBD5E1,&H000000FF,&H00101828,&H80000000,0,0,0,0,100,100,0,0,1,3,0,5,60,60,60,1`);
  lines.push(`Style: Url,${FONT},34,${accent},&H000000FF,&H00101828,&H80000000,0,0,0,0,100,100,0,0,1,2,0,5,50,50,50,1`);
  lines.push(`Style: Small,${FONT},28,&H0094A3B8,&H000000FF,&H00101828,&H80000000,0,0,0,0,100,100,0,0,1,2,0,5,50,50,50,1`);
  lines.push('');
  lines.push('[Events]');
  lines.push('Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text');

  spec.scenes.forEach((scene, i) => {
    const start = starts[i];
    const end = i + 1 < starts.length ? starts[i + 1] : total;
    const isCta = scene.kind === 'cta';
    const isHook = scene.kind === 'hook';
    const headStyle = isHook ? 'Hook' : 'Headline';
    const headChars = isHook ? 10 : 13;
    const headY = isCta ? 690 : isHook ? 760 : 800;
    const subY = isCta ? 930 : isHook ? 1040 : 1070;
    lines.push(dialogue(headStyle, start + 0.05, end, wrap(scene.headline, headChars), W / 2, headY));
    if (scene.sub) lines.push(dialogue('Sub', start + 0.2, end, wrap(scene.sub, 18), W / 2, subY));
    if (isCta && spec.displayUrl) {
      lines.push(dialogue('Url', start + 0.35, end, wrap(spec.displayUrl, 40), W / 2, 1230));
    }
    if (isCta && spec.prDisclosure) {
      lines.push(dialogue('Small', start + 0.5, end, wrap(spec.prDisclosure, 34), W / 2, 1450));
    }
  });
  return lines.filter(Boolean).join('\n') + '\n';
}

const segFiles = [];
const starts = [];
const durations = [];
let cursor = 0;
spec.scenes.forEach((scene, i) => {
  const wav = path.join(workDir, `seg${i + 1}.wav`);
  console.log(`[${spec.slug}] TTS ${i + 1}/${spec.scenes.length}: ${scene.narration}`);
  synthesize(scene.narration, wav);
  segFiles.push(wav);
  const duration = probeDuration(wav);
  durations.push(duration);
  starts.push(cursor);
  cursor += duration + GAP;
});
const total = Math.max(1, cursor - GAP + TAIL);

const narrationPath = path.join(workDir, 'narration.wav');
concatWavs(segFiles, GAP, narrationPath);

const assPath = path.join(workDir, 'captions.ass');
fs.writeFileSync(assPath, buildAss(spec, starts, durations, total), 'utf8');

const accent = (spec.accent || '#38BDF8').replace('#', '0x');
const filter = [
  `drawbox=x=0:y=0:w=${W}:h=14:color=${accent}:t=fill`,
  `drawbox=x=80:y=1500:w=920:h=3:color=0x334155:t=fill`,
  'ass=captions.ass'
].join(',');

console.log(`[${spec.slug}] duration: ${durations.map((d) => d.toFixed(2)).join(' + ')} + gaps = ${total.toFixed(2)}s`);
console.log(`[${spec.slug}] render -> ${outPath}`);
execFileSync('ffmpeg', [
  '-y', '-loglevel', 'error',
  '-f', 'lavfi', '-i', `gradients=s=${W}x${H}:c0=0x0B1220:c1=0x1E293B:d=${total.toFixed(3)}:r=${FPS}`,
  '-i', narrationPath,
  '-vf', filter,
  '-af', 'apad=pad_dur=2',
  '-t', total.toFixed(3),
  '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
  '-c:a', 'aac', '-b:a', '160k',
  '-movflags', '+faststart',
  outPath
], { cwd: workDir, stdio: ['ignore', 'inherit', 'inherit'] });

const probe = execFileSync('ffprobe', [
  '-v', 'error', '-show_entries', 'stream=width,height,codec_type,duration', '-of', 'json', outPath
]);
console.log(probe.toString());
console.log(`[${spec.slug}] done`);

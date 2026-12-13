#!/usr/bin/env node
// Generate AI video/image prompts from shotlists for Runway Gen-3, Pika, Sora, Midjourney, FLUX, etc.
// Usage: node scripts/generate-ai-prompts.js --slug=iteration-066-used-pc-windows11 [--model=runway|pika|sora|midjourney|flux|all]

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const shotlistDir = path.join(root, 'drafts', 'sns', 'shotlists');
const outputDir = path.join(root, 'drafts', 'sns', 'ai-prompts');

if (!fs.existsSync(outputDir)) {
  fs.mkdirSync(outputDir, { recursive: true });
}

const args = process.argv.slice(2);
const targetSlug = args.find(a => a.startsWith('--slug='))?.split('=')[1];
const allFlag = args.includes('--all');
const modelFilter = args.find(a => a.startsWith('--model='))?.split('=')[1] || 'all';

const MODELS = ['runway', 'pika', 'sora', 'midjourney', 'flux', 'luma', 'kling'];
const SHOT_TYPES = {
  environment: { priority: 'high', category: 'establishing' },
  hands_on: { priority: 'high', category: 'closeup' },
  procedure: { priority: 'high', category: 'action' },
  comparison: { priority: 'medium', category: 'split_screen' },
  product_closeup: { priority: 'medium', category: 'macro' },
  screen_recording: { priority: 'medium', category: 'screen' },
  broll: { priority: 'low', category: 'atmosphere' }
};

const CATEGORY_STYLES = {
  desk: { color: '#3b82f6', mood: 'clean, minimal, ergonomic', lighting: 'soft natural light, warm accent' },
  device: { color: '#a855f7', mood: 'tech, precise, modern', lighting: 'cool LED, rim light' },
  network: { color: '#f97316', mood: 'connected, reliable, infrastructure', lighting: 'warm amber, cable glow' },
  learn: { color: '#22c55e', mood: 'growth, focused, inspiring', lighting: 'bright daylight, green plants' },
  business: { color: '#ef4444', mood: 'professional, organized, efficient', lighting: 'crisp white, document highlight' },
  ai: { color: '#06b6d4', mood: 'futuristic, intelligent, seamless', lighting: 'cyan glow, holographic' }
};

function parseShotlist(filepath) {
  const content = fs.readFileSync(filepath, 'utf8');
  const lines = content.split('\n');
  const shots = [];
  let currentShot = null;
  let inChecklist = false;

  for (const line of lines) {
    if (line.startsWith('#### ')) {
      if (currentShot) shots.push(currentShot);
      const match = line.match(/####\s+(\S+)\s+—\s+(.+)/);
      currentShot = {
        id: match ? match[1] : '',
        description: match ? match[2] : line.replace('#### ', ''),
        type: '',
        priority: '',
        visual: '',
        duration: '',
        section: '',
        notes: '',
        category: ''
      };
    } else if (line.startsWith('- **Priority**:')) {
      currentShot.priority = line.replace('- **Priority**:', '').trim();
    } else if (line.startsWith('- **Visual**:')) {
      currentShot.visual = line.replace('- **Visual**:', '').trim();
    } else if (line.startsWith('- **Duration**:')) {
      currentShot.duration = line.replace('- **Duration**:', '').trim();
    } else if (line.startsWith('- **Section**:')) {
      currentShot.section = line.replace('- **Section**:', '').trim();
    } else if (line.startsWith('- **Notes**:')) {
      currentShot.notes = line.replace('- **Notes**:', '').trim();
    } else if (line.startsWith('### ')) {
      const typeMatch = line.match(/###\s+(.+)\s+\((\d+)\s+shots?\)/);
      if (typeMatch) {
        const typeLabel = typeMatch[1];
        const typeKey = Object.keys(SHOT_TYPES).find(k => SHOT_TYPES[k].category === typeLabel.toLowerCase().replace(/[・\s]/g, '_')) || 'broll';
        inChecklist = true;
      }
    }
  }
  if (currentShot) shots.push(currentShot);

  // Determine category from filename or content
  const categoryMatch = filepath.match(/shotlist-iteration-\d+-(.+)\.md/);
  const slugCategory = categoryMatch ? categoryMatch[1].split('-')[0] : 'desk';
  const category = CATEGORY_STYLES[slugCategory] ? slugCategory : 'desk';

  shots.forEach(s => s.category = category);
  return shots;
}

function buildPrompt(shot, model, categoryStyle) {
  const baseVisual = shot.visual;
  const duration = shot.duration;
  const notes = shot.notes;
  const category = shot.category;
  const color = categoryStyle.color;
  const mood = categoryStyle.mood;
  const lighting = categoryStyle.lighting;

  const typeInfo = SHOT_TYPES[shot.id.split('-')[0]] || SHOT_TYPES.broll;
  const shotCategory = typeInfo.category;

  switch (model) {
    case 'runway':
      return buildRunwayPrompt(shot, baseVisual, duration, color, mood, lighting, shotCategory);
    case 'pika':
      return buildPikaPrompt(shot, baseVisual, duration, color, mood, lighting, shotCategory);
    case 'sora':
      return buildSoraPrompt(shot, baseVisual, duration, color, mood, lighting, shotCategory);
    case 'midjourney':
      return buildMidjourneyPrompt(shot, baseVisual, color, mood, lighting, shotCategory);
    case 'flux':
      return buildFluxPrompt(shot, baseVisual, color, mood, lighting, shotCategory);
    case 'luma':
      return buildLumaPrompt(shot, baseVisual, duration, color, mood, lighting, shotCategory);
    case 'kling':
      return buildKlingPrompt(shot, baseVisual, duration, color, mood, lighting, shotCategory);
    default:
      return buildRunwayPrompt(shot, baseVisual, duration, color, mood, lighting, shotCategory);
  }
}

function buildRunwayPrompt(shot, visual, duration, color, mood, lighting, shotCategory) {
  const sec = parseDuration(duration);
  const camera = getCameraMove(shotCategory);
  const style = `cinematic, ${mood}, ${lighting}, color palette: ${color}, 4k, high detail`;

  return {
    model: 'Runway Gen-3 Alpha',
    prompt: `${visual}. ${camera}. ${style}. Duration: ${sec}s.`,
    negative_prompt: 'blurry, low quality, distorted, watermark, text, logo, ugly, deformed, noise, grain, oversaturated, bad composition',
    settings: {
      duration: Math.min(sec, 10),
      motion_bucket_id: getMotionBucket(shotCategory),
      fps: 24,
      seed: -1
    },
    shot_id: shot.id,
    original_visual: visual
  };
}

function buildPikaPrompt(shot, visual, duration, color, mood, lighting, shotCategory) {
  const sec = parseDuration(duration);
  const style = `${mood}, ${lighting}, ${color} color grading, cinematic lighting, 8k, photorealistic`;

  return {
    model: 'Pika 1.5',
    prompt: `${visual}, ${style}, ${getPikaCamera(shotCategory)}`,
    negative_prompt: 'blurry, lowres, bad anatomy, text, watermark, signature, logo, ugly, duplicate, morbid, mutilated, extra fingers, mutated hands, poorly drawn hands, poorly drawn face, mutation, deformed, bad proportions',
    settings: {
      duration: Math.min(sec, 5),
      aspect_ratio: '9:16',
      motion: getPikaMotion(shotCategory),
      seed: -1
    },
    shot_id: shot.id,
    original_visual: visual
  };
}

function buildSoraPrompt(shot, visual, duration, color, mood, lighting, shotCategory) {
  const sec = parseDuration(duration);
  const camera = getSoraCamera(shotCategory);

  return {
    model: 'Sora',
    prompt: `A ${shotCategory} shot: ${visual}. ${camera}. Cinematic style, ${mood}, ${lighting}. Dominant color: ${color}. High fidelity, 4k resolution, ${sec} seconds.`,
    settings: {
      duration: Math.min(sec, 20),
      resolution: '1080p',
      aspect_ratio: '9:16',
      style: 'cinematic'
    },
    shot_id: shot.id,
    original_visual: visual
  };
}

function buildMidjourneyPrompt(shot, visual, color, mood, lighting, shotCategory) {
  const camera = getMidjourneyCamera(shotCategory);
  const lens = getLens(shotCategory);

  return {
    model: 'Midjourney v6.1',
    prompt: `${visual}, ${camera}, ${lens}, ${mood}, ${lighting}, color palette ${color} --ar 9:16 --v 6.1 --stylize 750 --quality 2`,
    negative_prompt: '--no blurry, low quality, text, watermark, logo, signature, ugly, deformed, noise, grain, bad composition, oversaturated',
    settings: {
      aspect_ratio: '9:16',
      version: '6.1',
      stylize: 750,
      quality: 2
    },
    shot_id: shot.id,
    original_visual: visual
  };
}

function buildFluxPrompt(shot, visual, color, mood, lighting, shotCategory) {
  const camera = getFluxCamera(shotCategory);

  return {
    model: 'FLUX.1 [dev/schnell]',
    prompt: `${visual}. ${camera}. ${mood}. ${lighting}. Color grading: ${color}. Photorealistic, 8k, highly detailed, cinematic composition.`,
    negative_prompt: 'blurry, low quality, distorted, watermark, text, logo, ugly, deformed, noise, grain, oversaturated, bad anatomy',
    settings: {
      width: 576,
      height: 1024,
      steps: 28,
      guidance_scale: 3.5,
      seed: -1
    },
    shot_id: shot.id,
    original_visual: visual
  };
}

function buildLumaPrompt(shot, visual, duration, color, mood, lighting, shotCategory) {
  const sec = parseDuration(duration);

  return {
    model: 'Luma Dream Machine',
    prompt: `${visual}. ${mood}, ${lighting}, ${color} accents. Cinematic, ${sec}s, smooth camera movement.`,
    settings: {
      duration: Math.min(sec, 5),
      aspect_ratio: '9:16',
      loop: false
    },
    shot_id: shot.id,
    original_visual: visual
  };
}

function buildKlingPrompt(shot, visual, duration, color, mood, lighting, shotCategory) {
  const sec = parseDuration(duration);

  return {
    model: 'Kling AI',
    prompt: `${visual}. ${mood}, ${lighting}, ${color} color theme. Professional cinematography, ${sec}s.`,
    negative_prompt: 'blurry, low quality, watermark, text, logo, distortion, bad composition',
    settings: {
      duration: Math.min(sec, 10),
      aspect_ratio: '9:16',
      cfg_scale: 0.5
    },
    shot_id: shot.id,
    original_visual: visual
  };
}

// Helper functions
function parseDuration(str) {
  const match = str.match(/(\d+)-?(\d*)/);
  if (match) {
    const min = parseInt(match[1]);
    const max = match[2] ? parseInt(match[2]) : min;
    return Math.round((min + max) / 2);
  }
  return 5;
}

function getCameraMove(category) {
  const moves = {
    establishing: 'slow dolly in, smooth pan right',
    closeup: 'macro push in, steady handheld',
    action: 'tracking shot, follow focus',
    split_screen: 'static split, subtle zoom',
    macro: 'extreme closeup, focus pull',
    screen: 'static, screen replacement ready',
    atmosphere: 'slow drift, gentle parallax'
  };
  return moves[category] || 'smooth cinematic movement';
}

function getMotionBucket(category) {
  const buckets = {
    establishing: 40,
    closeup: 20,
    action: 60,
    split_screen: 10,
    macro: 15,
    screen: 5,
    atmosphere: 30
  };
  return buckets[category] || 25;
}

function getPikaCamera(category) {
  const cameras = {
    establishing: 'wide angle, drone shot',
    closeup: 'macro lens, 100mm',
    action: 'gimbal, tracking',
    split_screen: 'split diopter',
    macro: 'micro lens, 5x',
    screen: 'fixed, 16:9 crop',
    atmosphere: 'steadycam, slow'
  };
  return cameras[category] || 'cinematic camera';
}

function getPikaMotion(category) {
  const motions = {
    establishing: 3,
    closeup: 2,
    action: 5,
    split_screen: 1,
    macro: 2,
    screen: 1,
    atmosphere: 3
  };
  return motions[category] || 2;
}

function getSoraCamera(category) {
  const cameras = {
    establishing: 'slow aerial dolly, golden hour',
    closeup: 'macro push-in, shallow depth of field',
    action: 'fluid tracking, dynamic angle',
    split_screen: 'precise split composition',
    macro: 'extreme macro, focus transition',
    screen: 'static screen capture simulation',
    atmosphere: 'gentle floating, atmospheric perspective'
  };
  return cameras[category] || 'cinematic camera movement';
}

function getMidjourneyCamera(category) {
  const cameras = {
    establishing: 'wide establishing shot, 24mm',
    closeup: 'extreme close-up, macro photography',
    action: 'action tracking shot, 35mm',
    split_screen: 'split screen composition, diopter',
    macro: 'super macro, 100mm macro lens',
    screen: 'UI screen capture, straight on',
    atmosphere: 'atmospheric shot, 50mm'
  };
  return cameras[category] || 'cinematic shot';
}

function getLens(category) {
  const lenses = {
    establishing: '24mm f/1.8',
    closeup: '100mm f/2.8 macro',
    action: '35mm f/1.4',
    split_screen: '50mm f/2.0',
    macro: '100mm f/2.8 macro',
    screen: '50mm f/2.8',
    atmosphere: '50mm f/1.8'
  };
  return lenses[category] || '50mm f/1.8';
}

function getFluxCamera(category) {
  const cameras = {
    establishing: 'wide angle establishing shot, 24mm equivalent',
    closeup: 'macro close-up, 100mm macro lens',
    action: 'tracking shot, 35mm equivalent',
    split_screen: 'split screen composition',
    macro: 'extreme macro, 5x magnification',
    screen: 'straight-on screen capture',
    atmosphere: 'atmospheric perspective, 50mm equivalent'
  };
  return cameras[category] || 'cinematic camera angle';
}

function generateMarkdown(shot, prompts) {
  const lines = [
    `# AI Generation Prompts: ${shot.id}`,
    '',
    `**Original Visual**: ${shot.visual}`,
    `**Duration**: ${shot.duration}`,
    `**Priority**: ${shot.priority}`,
    `**Section**: ${shot.section}`,
    `**Notes**: ${shot.notes}`,
    '',
    '---',
    ''
  ];

  for (const [model, prompt] of Object.entries(prompts)) {
    lines.push(`## ${model}`);
    lines.push('');
    lines.push('**Prompt**:');
    lines.push('```');
    lines.push(prompt.prompt);
    lines.push('```');
    lines.push('');

    if (prompt.negative_prompt) {
      lines.push('**Negative Prompt**:');
      lines.push('```');
      lines.push(prompt.negative_prompt);
      lines.push('```');
      lines.push('');
    }

    lines.push('**Settings**:');
    lines.push('```json');
    lines.push(JSON.stringify(prompt.settings, null, 2));
    lines.push('```');
    lines.push('');
    lines.push('---');
    lines.push('');
  }

  return lines.join('\n');
}

// Main
const files = targetSlug
  ? [`shotlist-${targetSlug}.md`]
  : fs.readdirSync(shotlistDir).filter(f => f.endsWith('.md') && (allFlag || f.match(/shotlist-iteration-06[6-9]/)));

const models = modelFilter === 'all' ? MODELS : [modelFilter];

console.log(`Processing ${files.length} shotlist(s) for models: ${models.join(', ')}`);

for (const file of files) {
  const filepath = path.join(shotlistDir, file);
  if (!fs.existsSync(filepath)) continue;

  const slug = file.replace('shotlist-', '').replace('.md', '');
  const shots = parseShotlist(filepath);
  const categoryStyle = CATEGORY_STYLES[shots[0]?.category || 'desk'];

  for (const shot of shots) {
    if (!shot.id) continue;

    const prompts = {};
    for (const model of models) {
      prompts[model] = buildPrompt(shot, model, categoryStyle);
    }

    const markdown = generateMarkdown(shot, prompts);
    const outDir = path.join(outputDir, slug);
    if (!fs.existsSync(outDir)) fs.mkdirSync(outDir, { recursive: true });

    const outFile = path.join(outDir, `${shot.id}-prompts.md`);
    fs.writeFileSync(outFile, markdown);
  }

  console.log(`Generated prompts for ${slug} (${shots.length} shots × ${models.length} models)`);
}

console.log(`\nDone. Output: ${outputDir}`);
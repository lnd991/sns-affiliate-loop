#!/usr/bin/env node
// AI Generation Orchestrator - Master queue for all SNS assets
// Usage: node scripts/ai-generation-orchestrator.js --mode=queue|local|status [--slug=...]

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const root = path.resolve(__dirname, '..');
const promptsDir = path.join(root, 'drafts', 'sns', 'ai-prompts');
const outputDir = path.join(root, 'drafts', 'sns', 'generated');
const queueDir = path.join(root, 'drafts', 'sns', 'generation-queues');
const logsDir = path.join(root, 'logs', 'ai-generation');

[outputDir, queueDir, logsDir].forEach(d => {
  if (!fs.existsSync(d)) fs.mkdirSync(d, { recursive: true });
});

const args = process.argv.slice(2);
const mode = args.find(a => a.startsWith('--mode='))?.split('=')[1] || 'queue';
const targetSlug = args.find(a => a.startsWith('--slug='))?.split('=')[1];
const force = args.includes('--force');

// ============================================================
// MODEL ENDPOINT CONFIGURATION
// ============================================================
const MODEL_CONFIG = {
  // Video Generation
  runway: {
    type: 'video',
    api: 'https://api.runwayml.com/v1',
    envKey: 'RUNWAY_API_KEY',
    model: 'gen3a_turbo',
    maxDuration: 10,
    aspectRatio: '9:16',
    costPerSecond: 0.05,
    local: false
  },
  pika: {
    type: 'video',
    api: 'https://api.pika.art/v1',
    envKey: 'PIKA_API_KEY',
    model: 'pika-1.5',
    maxDuration: 5,
    aspectRatio: '9:16',
    costPerSecond: 0.04,
    local: false
  },
  kling: {
    type: 'video',
    api: 'https://api.klingai.com/v1',
    envKey: 'KLING_API_KEY',
    model: 'kling-v1.5',
    maxDuration: 10,
    aspectRatio: '9:16',
    costPerSecond: 0.03,
    local: false
  },
  luma: {
    type: 'video',
    api: 'https://api.lumalabs.ai/dream-machine/v1',
    envKey: 'LUMA_API_KEY',
    model: 'ray-2',
    maxDuration: 5,
    aspectRatio: '9:16',
    costPerSecond: 0.035,
    local: false
  },
  sora: {
    type: 'video',
    api: 'https://api.openai.com/v1',
    envKey: 'OPENAI_API_KEY',
    model: 'sora',
    maxDuration: 20,
    aspectRatio: '9:16',
    costPerSecond: 0.10,
    local: false,
    available: false // Not yet public
  },

  // Image Generation
  midjourney: {
    type: 'image',
    api: 'discord', // Via Discord bot or unofficial API
    envKey: 'MIDJOURNEY_API_KEY',
    model: 'v6.1',
    aspectRatio: '16:9',
    costPerImage: 0.04,
    local: false
  },
  flux: {
    type: 'image',
    api: 'https://api.bfl.ml/v1', // Black Forest Labs
    envKey: 'FLUX_API_KEY',
    model: 'flux-1.1-pro',
    aspectRatio: '16:9',
    costPerImage: 0.035,
    local: true, // Can run locally with GPU
    localCmd: 'python -m flux --prompt "{prompt}" --output "{output}" --width 1920 --height 1080'
  },
  flux_schnell: {
    type: 'image',
    api: 'local',
    envKey: null,
    model: 'flux-schnell',
    aspectRatio: '16:9',
    costPerImage: 0,
    local: true,
    localCmd: 'python -m flux_schnell --prompt "{prompt}" --output "{output}" --width 1920 --height 1080 --steps 4'
  },
  dall_e_3: {
    type: 'image',
    api: 'https://api.openai.com/v1/images/generations',
    envKey: 'OPENAI_API_KEY',
    model: 'dall-e-3',
    aspectRatio: '16:9',
    costPerImage: 0.08,
    local: false
  },

  // Audio Generation
  elevenlabs: {
    type: 'audio',
    api: 'https://api.elevenlabs.io/v1',
    envKey: 'ELEVENLABS_API_KEY',
    model: 'eleven_multilingual_v2',
    voice: 'pNInz6obpgDQGcFmaJgB', // Adam (Japanese capable)
    costPerChar: 0.00003,
    local: false
  },
  openai_tts: {
    type: 'audio',
    api: 'https://api.openai.com/v1/audio/speech',
    envKey: 'OPENAI_API_KEY',
    model: 'tts-1-hd',
    voice: 'onyx',
    costPerChar: 0.000015,
    local: false
  },
  coqui_tts: {
    type: 'audio',
    api: 'local',
    envKey: null,
    model: 'xtts_v2',
    costPerChar: 0,
    local: true,
    localCmd: 'tts --text "{text}" --model_name tts_models/multilingual/multi-dataset/xtts_v2 --speaker_wav "voices/ja_reference.wav" --out_path "{output}"'
  },

  // Music/SFX
  suno: {
    type: 'music',
    api: 'https://api.suno.ai/v1',
    envKey: 'SUNO_API_KEY',
    model: 'chirp-v3.5',
    costPerTrack: 0.05,
    local: false
  },
  udio: {
    type: 'music',
    api: 'https://api.udio.com/v1',
    envKey: 'UDIO_API_KEY',
    model: 'udio-1.5',
    costPerTrack: 0.05,
    local: false
  },
  stable_audio: {
    type: 'music',
    api: 'https://api.stability.ai/v2',
    envKey: 'STABILITY_API_KEY',
    model: 'stable-audio-2',
    costPerTrack: 0.04,
    local: false
  }
};

// ============================================================
// SHOT TYPE TO MODEL MAPPING
// ============================================================
const SHOT_MODEL_MAP = {
  hero: { video: ['runway', 'kling', 'luma'], image: ['midjourney', 'flux', 'dall_e_3'] },
  checklist: { video: ['runway', 'pika', 'kling'], image: ['midjourney', 'flux'] },
  compare: { video: ['runway', 'sora', 'kling'], image: ['midjourney', 'flux'] },
  gear: { video: ['runway', 'luma', 'pika'], image: ['midjourney', 'flux', 'dall_e_3'] },
  screen: { video: ['sora', 'runway', 'pika'], image: ['midjourney', 'flux'] },
  steps: { video: ['runway', 'kling', 'luma'], image: ['midjourney', 'flux'] },
  broll: { video: ['runway', 'kling', 'luma', 'pika'], image: ['midjourney', 'flux'] },
  thumbnail: { image: ['midjourney', 'flux', 'dall_e_3'] },
  narration: { audio: ['elevenlabs', 'openai_tts', 'coqui_tts'] },
  bgm: { music: ['suno', 'udio', 'stable_audio'] },
  sfx: { music: ['stable_audio', 'suno'] }
};

// ============================================================
// HELPER FUNCTIONS
// ============================================================
function getPromptFiles(slug) {
  const slugDir = path.join(promptsDir, slug);
  if (!fs.existsSync(slugDir)) return [];
  return fs.readdirSync(slugDir).filter(f => f.endsWith('-prompts.md'));
}

function parsePromptFile(filepath) {
  const content = fs.readFileSync(filepath, 'utf8');
  const prompts = {};

  // Parse each model section
  const modelSections = content.split(/^##\s+(.+)$/m);
  for (let i = 1; i < modelSections.length; i += 2) {
    const modelName = modelSections[i].trim().toLowerCase().replace(/\s+/g, '_');
    const modelContent = modelSections[i + 1] || '';

    // Extract prompt (first code block or paragraph)
    const codeMatch = modelContent.match(/```[\w-]*\n([\s\S]*?)```/);
    const textMatch = modelContent.match(/^(.+?)(?:\n\n|$)/);
    const prompt = codeMatch ? codeMatch[1].trim() : (textMatch ? textMatch[1].trim() : '');

    if (prompt) prompts[modelName] = prompt;
  }
  return prompts;
}

function getShotTypeFromFilename(filename) {
  if (filename.includes('hero')) return 'hero';
  if (filename.includes('checklist')) return 'checklist';
  if (filename.includes('compare')) return 'compare';
  if (filename.includes('gear')) return 'gear';
  if (filename.includes('screen')) return 'screen';
  if (filename.includes('steps')) return 'steps';
  if (filename.includes('broll')) return 'broll';
  if (filename.includes('thumbnail')) return 'thumbnail';
  return 'broll';
}

function checkApiKeys() {
  const available = {};
  for (const [key, config] of Object.entries(MODEL_CONFIG)) {
    if (config.local) {
      available[key] = { available: true, type: 'local', reason: 'Local execution' };
    } else if (config.envKey && process.env[config.envKey]) {
      available[key] = { available: true, type: 'api', reason: `API key found (${config.envKey})` };
    } else {
      available[key] = { available: false, type: config.local ? 'local' : 'api', reason: config.local ? 'Local tool not installed' : `Missing ${config.envKey}` };
    }
  }
  return available;
}

// ============================================================
// MODE: QUEUE - Generate generation queues
// ============================================================
async function generateQueues() {
  console.log('🔄 Generating AI generation queues...\n');

  const apiKeys = checkApiKeys();
  const slugs = targetSlug ? [targetSlug] : fs.readdirSync(promptsDir).filter(f => fs.statSync(path.join(promptsDir, f)).isDirectory());

  let totalTasks = 0;
  const queues = {
    video: [],
    image: [],
    audio: [],
    music: [],
    thumbnail: [],
    metadata: {
      generated: new Date().toISOString(),
      totalSlugs: slugs.length,
      apiKeysStatus: apiKeys
    }
  };

  for (const slug of slugs) {
    const promptFiles = getPromptFiles(slug);
    if (promptFiles.length === 0) continue;

    for (const pf of promptFiles) {
      const shotType = getShotTypeFromFilename(pf);
      const prompts = parsePromptFile(path.join(promptsDir, slug, pf));
      const modelMap = SHOT_MODEL_MAP[shotType] || SHOT_MODEL_MAP.broll;

      // Video tasks
      if (modelMap.video) {
        for (const model of modelMap.video) {
          if (prompts[model]) {
            queues.video.push({
              id: `${slug}_${shotType}_${model}`,
              slug, shotType, model,
              prompt: prompts[model],
              config: MODEL_CONFIG[model],
              priority: shotType === 'hero' ? 1 : 2,
              outputPath: path.join(outputDir, 'video', slug, `${shotType}_${model}.mp4`),
              status: 'pending'
            });
            totalTasks++;
          }
        }
      }

      // Image tasks
      if (modelMap.image) {
        for (const model of modelMap.image) {
          if (prompts[model]) {
            queues.image.push({
              id: `${slug}_${shotType}_${model}`,
              slug, shotType, model,
              prompt: prompts[model],
              config: MODEL_CONFIG[model],
              priority: shotType === 'thumbnail' ? 1 : 2,
              outputPath: path.join(outputDir, 'image', slug, `${shotType}_${model}.png`),
              status: 'pending'
            });
            totalTasks++;
          }
        }
      }

      // Audio tasks (narration from script)
      if (shotType === 'hero' || shotType === 'checklist') {
        // Generate narration from script text
        const scriptFile = path.join(root, 'drafts', 'sns', 'scripts', `short-${slug}.md`);
        if (fs.existsSync(scriptFile)) {
          const script = fs.readFileSync(scriptFile, 'utf8');
          const dialogueMatch = script.match(/\*\*台詞\/テキスト\*\*:\s*(.+?)(?:\n|$)/g);
          if (dialogueMatch) {
            const narrationText = dialogueMatch.map(m => m.replace('**台詞/テキスト**:', '').trim()).join(' ').slice(0, 500);
            for (const model of (modelMap.audio || ['elevenlabs', 'openai_tts'])) {
              if (MODEL_CONFIG[model]) {
                queues.audio.push({
                  id: `${slug}_narration_${model}`,
                  slug, shotType: 'narration', model,
                  text: narrationText,
                  config: MODEL_CONFIG[model],
                  priority: 2,
                  outputPath: path.join(outputDir, 'audio', slug, `narration_${model}.mp3`),
                  status: 'pending'
                });
                totalTasks++;
              }
            }
          }
        }
      }
    }

    // BGM per article (once)
    queues.music.push({
      id: `${slug}_bgm_suno`,
      slug, shotType: 'bgm', model: 'suno',
      prompt: `Lo-fi background music for ${slug}, calm, focus, work atmosphere, instrumental, 60 seconds, loopable`,
      config: MODEL_CONFIG.suno,
      priority: 3,
      outputPath: path.join(outputDir, 'music', slug, 'bgm.mp3'),
      status: 'pending'
    });
    totalTasks++;
  }

  // Save queues
  fs.writeFileSync(path.join(queueDir, 'video-queue.json'), JSON.stringify(queues.video, null, 2));
  fs.writeFileSync(path.join(queueDir, 'image-queue.json'), JSON.stringify(queues.image, null, 2));
  fs.writeFileSync(path.join(queueDir, 'audio-queue.json'), JSON.stringify(queues.audio, null, 2));
  fs.writeFileSync(path.join(queueDir, 'music-queue.json'), JSON.stringify(queues.music, null, 2));
  fs.writeFileSync(path.join(queueDir, 'master-queue.json'), JSON.stringify(queues, null, 2));

  // Generate summary
  const summary = `
# AI Generation Queue Summary
**Generated**: ${new Date().toISOString()}
**Target**: ${targetSlug || 'All 42 articles'}
**Total Tasks**: ${totalTasks}

## By Type
- Video: ${queues.video.length} tasks
- Image: ${queues.image.length} tasks
- Audio (TTS): ${queues.audio.length} tasks
- Music/BGM: ${queues.music.length} tasks

## API Key Status
${Object.entries(apiKeys).map(([k, v]) => `- ${k}: ${v.available ? '✅ READY' : '❌ ' + v.reason}`).join('\n')}

## Next Steps
1. Set missing API keys as environment variables
2. Run: \`node scripts/ai-generation-orchestrator.js --mode=local\` (for local models)
3. Run: \`node scripts/ai-generation-orchestrator.js --mode=api\` (for API models)
4. Or process queues manually from \`drafts/sns/generation-queues/\`
`;

  fs.writeFileSync(path.join(queueDir, 'QUEUE_SUMMARY.md'), summary);
  console.log(summary);
  console.log(`\n✅ Queues saved to: ${queueDir}`);
  console.log(`📋 Master queue: ${queueDir}/master-queue.json`);
}

// ============================================================
// MODE: LOCAL - Execute local models
// ============================================================
async function executeLocal() {
  console.log('🔄 Executing local models...\n');

  const apiKeys = checkApiKeys();
  const localModels = Object.entries(MODEL_CONFIG).filter(([k, v]) => v.local && apiKeys[k].available);

  if (localModels.length === 0) {
    console.log('❌ No local models available. Install FLUX, Coqui TTS, etc.');
    return;
  }

  const masterQueue = JSON.parse(fs.readFileSync(path.join(queueDir, 'master-queue.json'), 'utf8'));
  const allTasks = [...masterQueue.video, ...masterQueue.image, ...masterQueue.audio, ...masterQueue.music]
    .filter(t => localModels.some(([m]) => m === t.model) && t.status === 'pending');

  console.log(`Found ${allTasks.length} tasks for local models: ${localModels.map(([m]) => m).join(', ')}`);

  for (const task of allTasks) {
    const modelConfig = MODEL_CONFIG[task.model];
    if (!modelConfig.localCmd) {
      console.log(`⚠️  No local command for ${task.model}, skipping`);
      continue;
    }

    const outputDir = path.dirname(task.outputPath);
    if (!fs.existsSync(outputDir)) fs.mkdirSync(outputDir, { recursive: true });

    console.log(`\n🎨 Generating: ${task.id}`);
    console.log(`   Model: ${task.model} (local)`);
    console.log(`   Output: ${task.outputPath}`);

    try {
      let cmd = modelConfig.localCmd
        .replace('{prompt}', task.prompt?.replace(/"/g, '\\"') || '')
        .replace('{text}', task.text?.replace(/"/g, '\\"') || '')
        .replace('{output}', task.outputPath);

      // For flux local, need to handle differently
      if (task.model.startsWith('flux')) {
        // Write prompt to temp file
        const promptFile = path.join(outputDir, 'prompt.txt');
        fs.writeFileSync(promptFile, task.prompt);
        cmd = `python -m flux --prompt_file "${promptFile}" --output "${task.outputPath}" --width 1920 --height 1080`;
      }

      execSync(cmd, { stdio: 'inherit', timeout: 300000 });
      task.status = 'completed';
      console.log(`✅ Completed: ${task.id}`);
    } catch (err) {
      task.status = 'failed';
      task.error = err.message;
      console.log(`❌ Failed: ${task.id} - ${err.message}`);
    }

    // Update master queue
    fs.writeFileSync(path.join(queueDir, 'master-queue.json'), JSON.stringify(masterQueue, null, 2));
  }

  console.log('\n✅ Local generation complete');
}

// ============================================================
// MODE: API - Execute API models (requires keys)
// ============================================================
async function executeApi() {
  console.log('🔄 Executing API models...\n');

  const apiKeys = checkApiKeys();
  const apiModels = Object.entries(MODEL_CONFIG).filter(([k, v]) => !v.local && apiKeys[k].available);

  if (apiModels.length === 0) {
    console.log('❌ No API models ready. Set environment variables:');
    Object.entries(apiKeys).filter(([k, v]) => !v.available && !MODEL_CONFIG[k].local)
      .forEach(([k, v]) => console.log(`   export ${MODEL_CONFIG[k].envKey}="your_key_here"`));
    return;
  }

  console.log(`Ready API models: ${apiModels.map(([m]) => m).join(', ')}`);
  console.log('\n⚠️  API execution requires implementing each provider\'s specific API.');
  console.log('   See scripts/ai-api-clients/ for client implementations.');
  console.log('   Run: node scripts/ai-api-clients/run-all.js');
}

// ============================================================
// MODE: STATUS - Show status
// ============================================================
function showStatus() {
  console.log('📊 AI Generation Status\n');

  const apiKeys = checkApiKeys();
  console.log('=== Model Availability ===');
  for (const [key, config] of Object.entries(MODEL_CONFIG)) {
    const status = apiKeys[key];
    const icon = status.available ? '✅' : '❌';
    const type = status.type === 'local' ? '🏠 Local' : '☁️ API';
    console.log(`${icon} ${key.padEnd(15)} [${type}] ${status.reason}`);
  }

  if (fs.existsSync(path.join(queueDir, 'master-queue.json'))) {
    const master = JSON.parse(fs.readFileSync(path.join(queueDir, 'master-queue.json'), 'utf8'));
    const all = [...master.video, ...master.image, ...master.audio, ...master.music];
    const byStatus = all.reduce((acc, t) => { acc[t.status] = (acc[t.status] || 0) + 1; return acc; }, {});
    console.log('\n=== Queue Status ===');
    console.log(`Total: ${all.length}`);
    Object.entries(byStatus).forEach(([s, c]) => console.log(`  ${s}: ${c}`));
  } else {
    console.log('\n=== Queue Status ===');
    console.log('  No queues generated yet. Run --mode=queue first.');
  }
}

// ============================================================
// MAIN
// ============================================================
async function main() {
  switch (mode) {
    case 'queue':
      await generateQueues();
      break;
    case 'local':
      await executeLocal();
      break;
    case 'api':
      await executeApi();
      break;
    case 'status':
      showStatus();
      break;
    default:
      console.log('Usage: node scripts/ai-generation-orchestrator.js --mode=queue|local|api|status [--slug=...]');
  }
}

main().catch(console.error);
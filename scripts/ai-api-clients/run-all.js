// Master Runner - Processes all generation queues using API clients
// Usage: node scripts/ai-api-clients/run-all.js [--type=video|image|audio|music] [--slug=...]

const fs = require('fs');
const path = require('path');
const { promisify } = require('util');
const exec = promisify(require('child_process').exec);

const root = path.resolve(__dirname, '..', '..');
const queueDir = path.join(root, 'drafts', 'sns', 'generation-queues');
const outputDir = path.join(root, 'drafts', 'sns', 'generated');
const logsDir = path.join(root, 'logs', 'ai-generation');

[outputDir, logsDir].forEach(d => {
  if (!fs.existsSync(d)) fs.mkdirSync(d, { recursive: true });
});

// Lazy load clients only when API keys present
function loadClient(name) {
  try {
    return require(`./${name}-client`);
  } catch (e) {
    return null;
  }
}

const args = process.argv.slice(2);
const typeFilter = args.find(a => a.startsWith('--type='))?.split('=')[1];
const slugFilter = args.find(a => a.startsWith('--slug='))?.split('=')[1];
const dryRun = args.includes('--dry-run');
const maxConcurrent = parseInt(args.find(a => a.startsWith('--concurrent='))?.split('=')[1] || '2');

async function sleep(ms) {
  return new Promise(r => setTimeout(r, ms));
}

async function processQueue(queueFile, processor, type) {
  if (!fs.existsSync(queueFile)) {
    console.log(`⚠️  Queue not found: ${queueFile}`);
    return;
  }

  const queue = JSON.parse(fs.readFileSync(queueFile, 'utf8'));
  const tasks = queue.filter(t => {
    if (slugFilter && !t.id.includes(slugFilter)) return false;
    if (typeFilter && typeFilter !== type) return false;
    return t.status === 'pending';
  });

  console.log(`\n📋 Processing ${type} queue: ${tasks.length} tasks`);

  for (let i = 0; i < tasks.length; i += maxConcurrent) {
    const batch = tasks.slice(i, i + maxConcurrent);
    await Promise.all(batch.map(async (task) => {
      const taskOutputDir = path.dirname(task.outputPath);
      if (!fs.existsSync(taskOutputDir)) fs.mkdirSync(taskOutputDir, { recursive: true });

      const logFile = path.join(logsDir, `${task.id}.log`);
      const log = (msg) => {
        const line = `[${new Date().toISOString()}] ${msg}`;
        fs.appendFileSync(logFile, line + '\n');
        console.log(`  ${task.id}: ${msg}`);
      };

      try {
        log('START');
        if (dryRun) {
          log('DRY RUN - would process');
          task.status = 'completed';
          return;
        }

        await processor(task, log);
        task.status = 'completed';
        log('COMPLETED');
      } catch (err) {
        task.status = 'failed';
        task.error = err.message;
        log(`FAILED: ${err.message}`);
      }

      // Update master queue
      const masterFile = path.join(queueDir, 'master-queue.json');
      if (fs.existsSync(masterFile)) {
        const master = JSON.parse(fs.readFileSync(masterFile, 'utf8'));
        const allTasks = [...master.video, ...master.image, ...master.audio, ...master.music];
        const idx = allTasks.findIndex(t => t.id === task.id);
        if (idx >= 0) allTasks[idx] = task;
        // Rebuild master
        const updated = {
          ...master,
          video: allTasks.filter(t => master.video.some(v => v.id === t.id)),
          image: allTasks.filter(t => master.image.some(v => v.id === t.id)),
          audio: allTasks.filter(t => master.audio.some(v => v.id === t.id)),
          music: allTasks.filter(t => master.music.some(v => v.id === t.id))
        };
        fs.writeFileSync(masterFile, JSON.stringify(updated, null, 2));
      }
    }));

    // Rate limiting between batches
    if (i + maxConcurrent < tasks.length) {
      await sleep(2000);
    }
  }

  // Save updated queue
  fs.writeFileSync(queueFile, JSON.stringify(queue, null, 2));
  console.log(`✅ ${type} queue processed`);
}

// ============================================================
// PROCESSORS
// ============================================================

// Video Processors
async function processRunway(task, log) {
  const RunwayClient = loadClient('runway');
  if (!RunwayClient) throw new Error('Runway client not available');
  const client = new RunwayClient();
  const url = await client.generateVideo(task.prompt, {
    duration: task.config.maxDuration,
    aspectRatio: task.config.aspectRatio
  });
  // Download video
  await downloadFile(url, task.outputPath);
  log(`Downloaded from ${url}`);
}

async function processKling(task, log) {
  const KlingClient = loadClient('kling');
  if (!KlingClient) throw new Error('Kling client not available');
  const client = new KlingClient();
  const url = await client.generateVideo(task.prompt, {
    duration: task.config.maxDuration,
    aspectRatio: task.config.aspectRatio
  });
  await downloadFile(url, task.outputPath);
  log(`Downloaded from ${url}`);
}

async function processLuma(task, log) {
  const LumaClient = loadClient('luma');
  if (!LumaClient) throw new Error('Luma client not available');
  const client = new LumaClient();
  const url = await client.generateVideo(task.prompt, {
    aspectRatio: task.config.aspectRatio
  });
  await downloadFile(url, task.outputPath);
  log(`Downloaded from ${url}`);
}

// Image Processors
async function processFlux(task, log) {
  const FluxClient = loadClient('flux');
  if (!FluxClient) throw new Error('Flux client not available');
  const client = new FluxClient();
  const result = await client.generateImage(task.prompt, {
    width: 1920,
    height: 1080,
    outputPath: task.outputPath
  });
  if (result.manual) {
    log(`MANUAL: Prompt saved to ${result.file}`);
  } else {
    log(`Generated: ${result}`);
  }
}

async function processMidjourney(task, log) {
  const MidjourneyClient = loadClient('midjourney');
  if (!MidjourneyClient) throw new Error('Midjourney client not available');
  const client = new MidjourneyClient();
  const result = await client.generateImage(task.prompt, {
    aspectRatio: '16:9',
    stylize: 750
  });
  if (result.manual) {
    log(`MANUAL: Prompt saved to ${result.file}`);
  } else {
    await downloadFile(result, task.outputPath);
    log(`Downloaded from ${result}`);
  }
}

async function processDallE(task, log) {
  // OpenAI DALL-E 3
  const apiKey = process.env.OPENAI_API_KEY;
  if (!apiKey) throw new Error('OPENAI_API_KEY not set');

  const response = await fetch('https://api.openai.com/v1/images/generations', {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${apiKey}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      model: 'dall-e-3',
      prompt: task.prompt,
      size: '1792x1024', // Closest to 16:9
      quality: 'hd',
      n: 1
    })
  });

  if (!response.ok) throw new Error(`DALL-E error: ${response.status}`);
  const data = await response.json();
  await downloadFile(data.data[0].url, task.outputPath);
  log(`Downloaded from ${data.data[0].url}`);
}

// Audio Processors
async function processElevenLabs(task, log) {
  const ElevenLabsClient = loadClient('elevenlabs');
  if (!ElevenLabsClient) throw new Error('ElevenLabs client not available');
  const client = new ElevenLabsClient();
  await client.saveSpeech(task.text, task.outputPath, {
    voiceId: 'pNInz6obpgDQGcFmaJgB',
    stability: 0.5,
    similarityBoost: 0.75
  });
  log(`Saved to ${task.outputPath}`);
}

async function processOpenAITTS(task, log) {
  const OpenAITTSClient = loadClient('openai-tts');
  if (!OpenAITTSClient) throw new Error('OpenAI TTS client not available');
  const client = new OpenAITTSClient();
  await client.saveSpeech(task.text, task.outputPath, {
    voice: 'onyx',
    model: 'tts-1-hd'
  });
  log(`Saved to ${task.outputPath}`);
}

// Music Processors
async function processSuno(task, log) {
  const SunoClient = loadClient('suno');
  if (!SunoClient) throw new Error('Suno client not available');
  const client = new SunoClient();
  const url = await client.generateMusic(task.prompt, { instrumental: true });
  await downloadFile(url, task.outputPath);
  log(`Downloaded from ${url}`);
}

// ============================================================
// UTILITY
// ============================================================
async function downloadFile(url, outputPath) {
  const response = await fetch(url);
  if (!response.ok) throw new Error(`Download failed: ${response.status}`);
  const buffer = await response.arrayBuffer();
  fs.writeFileSync(outputPath, Buffer.from(buffer));
}

// ============================================================
// MAIN
// ============================================================
async function main() {
  console.log('🚀 AI Generation Master Runner');
  console.log(`Type filter: ${typeFilter || 'all'}`);
  console.log(`Slug filter: ${slugFilter || 'all'}`);
  console.log(`Dry run: ${dryRun}`);
  console.log(`Concurrent: ${maxConcurrent}\n`);

  // Check API keys
  const apiKeys = {
    RUNWAY_API_KEY: !!process.env.RUNWAY_API_KEY,
    KLING_API_KEY: !!process.env.KLING_API_KEY,
    LUMA_API_KEY: !!process.env.LUMA_API_KEY,
    FLUX_API_KEY: !!process.env.FLUX_API_KEY,
    MIDJOURNEY_API_KEY: !!process.env.MIDJOURNEY_API_KEY,
    OPENAI_API_KEY: !!process.env.OPENAI_API_KEY,
    ELEVENLABS_API_KEY: !!process.env.ELEVENLABS_API_KEY,
    SUNO_API_KEY: !!process.env.SUNO_API_KEY
  };

  console.log('API Keys:');
  Object.entries(apiKeys).forEach(([k, v]) => console.log(`  ${k}: ${v ? '✅' : '❌'}`));

  if (!Object.values(apiKeys).some(v => v)) {
    console.log('\n❌ No API keys set. Set environment variables first.');
    console.log('Example: export RUNWAY_API_KEY="your_key"');
    process.exit(1);
  }

  // Process queues based on available keys
  const queues = [
    { file: 'video-queue.json', type: 'video', processors: {
      runway: processRunway,
      kling: processKling,
      luma: processLuma,
      pika: null, // Not implemented yet
      sora: null  // Not available yet
    }},
    { file: 'image-queue.json', type: 'image', processors: {
      flux: processFlux,
      flux_schnell: processFlux,
      midjourney: processMidjourney,
      dall_e_3: processDallE
    }},
    { file: 'audio-queue.json', type: 'audio', processors: {
      elevenlabs: processElevenLabs,
      openai_tts: processOpenAITTS,
      coqui_tts: null // Local only
    }},
    { file: 'music-queue.json', type: 'music', processors: {
      suno: processSuno,
      udio: null,
      stable_audio: null
    }}
  ];

  for (const q of queues) {
    const hasProcessor = Object.values(q.processors).some(p => p);
    if (!hasProcessor) continue;

    // Filter tasks to only those with available processors
    const queueData = JSON.parse(fs.readFileSync(path.join(queueDir, q.file), 'utf8'));
    const hasRunnable = queueData.some(t => q.processors[t.model]);
    if (!hasRunnable) {
      console.log(`\n⏭️  Skipping ${q.type}: no runnable tasks for available keys`);
      continue;
    }

    // Custom processor that routes to model-specific processor
    const processor = async (task, log) => {
      const fn = q.processors[task.model];
      if (!fn) throw new Error(`No processor for model: ${task.model}`);
      await fn(task, log);
    };

    await processQueue(path.join(queueDir, q.file), processor, q.type);
  }

  console.log('\n🎉 All queues processed!');
  console.log(`📁 Output: ${outputDir}`);
  console.log(`📋 Logs: ${logsDir}`);
}

main().catch(err => {
  console.error('❌ Fatal error:', err);
  process.exit(1);
});
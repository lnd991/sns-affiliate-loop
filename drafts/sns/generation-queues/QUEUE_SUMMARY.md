
# AI Generation Queue Summary
**Generated**: 2026-12-13T21:04:04.773Z
**Target**: All 42 articles
**Total Tasks**: 3892

## By Type
- Video: 1950 tasks
- Image: 1244 tasks
- Audio (TTS): 656 tasks
- Music/BGM: 42 tasks

## API Key Status
- runway: ❌ Missing RUNWAY_API_KEY
- pika: ❌ Missing PIKA_API_KEY
- kling: ❌ Missing KLING_API_KEY
- luma: ❌ Missing LUMA_API_KEY
- sora: ❌ Missing OPENAI_API_KEY
- midjourney: ❌ Missing MIDJOURNEY_API_KEY
- flux: ✅ READY
- flux_schnell: ✅ READY
- dall_e_3: ❌ Missing OPENAI_API_KEY
- elevenlabs: ❌ Missing ELEVENLABS_API_KEY
- openai_tts: ❌ Missing OPENAI_API_KEY
- coqui_tts: ✅ READY
- suno: ❌ Missing SUNO_API_KEY
- udio: ❌ Missing UDIO_API_KEY
- stable_audio: ❌ Missing STABILITY_API_KEY

## Next Steps
1. Set missing API keys as environment variables
2. Run: `node scripts/ai-generation-orchestrator.js --mode=local` (for local models)
3. Run: `node scripts/ai-generation-orchestrator.js --mode=api` (for API models)
4. Or process queues manually from `drafts/sns/generation-queues/`

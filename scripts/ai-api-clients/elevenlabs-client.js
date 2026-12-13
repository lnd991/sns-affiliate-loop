// ElevenLabs TTS API Client
// Requires: ELEVENLABS_API_KEY environment variable
// Docs: https://elevenlabs.io/docs/api-reference

class ElevenLabsClient {
  constructor(apiKey = process.env.ELEVENLABS_API_KEY) {
    this.apiKey = apiKey;
    this.baseUrl = 'https://api.elevenlabs.io/v1';
  }

  async generateSpeech(text, options = {}) {
    if (!this.apiKey) throw new Error('ELEVENLABS_API_KEY not set');

    const voiceId = options.voiceId || 'pNInz6obpgDQGcFmaJgB'; // Adam (multilingual)
    const modelId = options.modelId || 'eleven_multilingual_v2';

    const response = await fetch(`${this.baseUrl}/text-to-speech/${voiceId}`, {
      method: 'POST',
      headers: {
        'xi-api-key': this.apiKey,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        text: text,
        model_id: modelId,
        voice_settings: {
          stability: options.stability ?? 0.5,
          similarity_boost: options.similarityBoost ?? 0.75,
          style: options.style ?? 0.0,
          use_speaker_boost: options.useSpeakerBoost ?? true
        }
      })
    });

    if (!response.ok) {
      const err = await response.text();
      throw new Error(`ElevenLabs API error: ${response.status} ${err}`);
    }

    const audioBuffer = await response.arrayBuffer();
    return Buffer.from(audioBuffer);
  }

  async saveSpeech(text, outputPath, options = {}) {
    const fs = require('fs');
    const audioBuffer = await this.generateSpeech(text, options);
    fs.writeFileSync(outputPath, audioBuffer);
    return outputPath;
  }

  async listVoices() {
    if (!this.apiKey) throw new Error('ELEVENLABS_API_KEY not set');

    const response = await fetch(`${this.baseUrl}/voices`, {
      headers: { 'xi-api-key': this.apiKey }
    });
    return response.json();
  }
}

module.exports = ElevenLabsClient;
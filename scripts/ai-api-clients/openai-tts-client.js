// OpenAI TTS API Client
// Requires: OPENAI_API_KEY environment variable
// Docs: https://platform.openai.com/docs/api-reference/audio/createSpeech

class OpenAITTSClient {
  constructor(apiKey = process.env.OPENAI_API_KEY) {
    this.apiKey = apiKey;
    this.baseUrl = 'https://api.openai.com/v1';
  }

  async generateSpeech(text, options = {}) {
    if (!this.apiKey) throw new Error('OPENAI_API_KEY not set');

    const response = await fetch(`${this.baseUrl}/audio/speech`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${this.apiKey}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        model: options.model || 'tts-1-hd',
        input: text,
        voice: options.voice || 'onyx', // alloy, echo, fable, onyx, nova, shimmer
        speed: options.speed || 1.0,
        response_format: 'mp3'
      })
    });

    if (!response.ok) {
      const err = await response.text();
      throw new Error(`OpenAI TTS error: ${response.status} ${err}`);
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
}

module.exports = OpenAITTSClient;
// Luma Dream Machine API Client
// Requires: LUMA_API_KEY environment variable
// Docs: https://lumalabs.ai/docs

class LumaClient {
  constructor(apiKey = process.env.LUMA_API_KEY) {
    this.apiKey = apiKey;
    this.baseUrl = 'https://api.lumalabs.ai/dream-machine/v1';
  }

  async generateVideo(prompt, options = {}) {
    if (!this.apiKey) throw new Error('LUMA_API_KEY not set');

    const response = await fetch(`${this.baseUrl}/generations`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${this.apiKey}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        prompt: prompt,
        aspect_ratio: options.aspectRatio || '9:16',
        loop: false
      })
    });

    if (!response.ok) throw new Error(`Luma API error: ${response.status}`);
    const task = await response.json();
    return this.pollGeneration(task.id);
  }

  async pollGeneration(generationId, maxWait = 300000) {
    const start = Date.now();
    while (Date.now() - start < maxWait) {
      const response = await fetch(`${this.baseUrl}/generations/${generationId}`, {
        headers: { 'Authorization': `Bearer ${this.apiKey}` }
      });
      const gen = await response.json();

      if (gen.state === 'completed') {
        return gen.assets.video;
      } else if (gen.state === 'failed') {
        throw new Error(`Luma generation failed: ${gen.failure_reason}`);
      }
      await new Promise(r => setTimeout(r, 10000));
    }
    throw new Error('Luma generation timeout');
  }
}

module.exports = LumaClient;
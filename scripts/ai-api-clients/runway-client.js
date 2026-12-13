// Runway Gen-3 API Client
// Requires: RUNWAY_API_KEY environment variable
// Docs: https://docs.runwayml.com/

class RunwayClient {
  constructor(apiKey = process.env.RUNWAY_API_KEY) {
    this.apiKey = apiKey;
    this.baseUrl = 'https://api.runwayml.com/v1';
  }

  async generateVideo(prompt, options = {}) {
    if (!this.apiKey) throw new Error('RUNWAY_API_KEY not set');

    const response = await fetch(`${this.baseUrl}/generations`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${this.apiKey}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        model: 'gen3a_turbo',
        prompt: prompt,
        duration: options.duration || 5,
        aspect_ratio: options.aspectRatio || '9:16',
        seed: options.seed
      })
    });

    if (!response.ok) {
      const err = await response.text();
      throw new Error(`Runway API error: ${response.status} ${err}`);
    }

    const task = await response.json();
    return this.waitForCompletion(task.id);
  }

  async waitForCompletion(taskId, maxWait = 300000) {
    const start = Date.now();
    while (Date.now() - start < maxWait) {
      const response = await fetch(`${this.baseUrl}/generations/${taskId}`, {
        headers: { 'Authorization': `Bearer ${this.apiKey}` }
      });
      const task = await response.json();

      if (task.status === 'SUCCEEDED') {
        return task.output_url;
      } else if (task.status === 'FAILED') {
        throw new Error(`Generation failed: ${task.error}`);
      }

      await new Promise(r => setTimeout(r, 5000));
    }
    throw new Error('Generation timeout');
  }
}

module.exports = RunwayClient;
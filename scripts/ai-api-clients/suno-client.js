// Suno AI Music API Client
// Requires: SUNO_API_KEY environment variable
// Unofficial API wrapper - use with caution

class SunoClient {
  constructor(apiKey = process.env.SUNO_API_KEY) {
    this.apiKey = apiKey;
    this.baseUrl = 'https://api.suno.ai/v1';
  }

  async generateMusic(prompt, options = {}) {
    if (!this.apiKey) throw new Error('SUNO_API_KEY not set');

    const response = await fetch(`${this.baseUrl}/generate`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${this.apiKey}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        prompt: prompt,
        style: options.style || 'lo-fi instrumental, calm, focus music',
        title: options.title || 'SNS BGM',
        custom_mode: false,
        instrumental: options.instrumental !== false,
        model: 'chirp-v3.5'
      })
    });

    if (!response.ok) throw new Error(`Suno API error: ${response.status}`);
    const task = await response.json();
    return this.pollTask(task.id);
  }

  async pollTask(taskId, maxWait = 300000) {
    const start = Date.now();
    while (Date.now() - start < maxWait) {
      const response = await fetch(`${this.baseUrl}/status/${taskId}`, {
        headers: { 'Authorization': `Bearer ${this.apiKey}` }
      });
      const task = await response.json();

      if (task.status === 'completed') {
        return task.audio_url;
      } else if (task.status === 'failed') {
        throw new Error(`Suno generation failed: ${task.error}`);
      }
      await new Promise(r => setTimeout(r, 10000));
    }
    throw new Error('Suno generation timeout');
  }
}

module.exports = SunoClient;
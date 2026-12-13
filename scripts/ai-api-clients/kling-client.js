// Kling AI API Client
// Requires: KLING_API_KEY environment variable
// Docs: https://www.klingai.com/docs

class KlingClient {
  constructor(apiKey = process.env.KLING_API_KEY) {
    this.apiKey = apiKey;
    this.baseUrl = 'https://api.klingai.com/v1';
  }

  async generateVideo(prompt, options = {}) {
    if (!this.apiKey) throw new Error('KLING_API_KEY not set');

    const response = await fetch(`${this.baseUrl}/videos/text2video`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${this.apiKey}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        model_name: 'kling-v1.5',
        prompt: prompt,
        duration: options.duration || 5,
        aspect_ratio: options.aspectRatio || '9:16',
        cfg_scale: 0.5
      })
    });

    if (!response.ok) throw new Error(`Kling API error: ${response.status}`);
    const task = await response.json();
    return this.pollTask(task.task_id);
  }

  async pollTask(taskId, maxWait = 300000) {
    const start = Date.now();
    while (Date.now() - start < maxWait) {
      const response = await fetch(`${this.baseUrl}/videos/${taskId}`, {
        headers: { 'Authorization': `Bearer ${this.apiKey}` }
      });
      const task = await response.json();

      if (task.task_status === 'succeed') {
        return task.task_result.videos[0].url;
      } else if (task.task_status === 'failed') {
        throw new Error(`Kling generation failed: ${task.task_status_msg}`);
      }
      await new Promise(r => setTimeout(r, 10000));
    }
    throw new Error('Kling generation timeout');
  }
}

module.exports = KlingClient;
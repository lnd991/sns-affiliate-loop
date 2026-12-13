// Midjourney API Client (via unofficial API or Discord)
// Requires: MIDJOURNEY_API_KEY (for third-party API) or Discord bot setup

class MidjourneyClient {
  constructor(apiKey = process.env.MIDJOURNEY_API_KEY) {
    this.apiKey = apiKey;
    // Use third-party API like goapi.io, imagineapi.dev, or similar
    this.baseUrl = process.env.MIDJOURNEY_API_URL || 'https://api.midjourney.com/v1';
  }

  async generateImage(prompt, options = {}) {
    if (!this.apiKey) {
      // Fallback: Generate prompt file for manual Discord entry
      return this.generatePromptFile(prompt, options);
    }

    const response = await fetch(`${this.baseUrl}/imagine`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${this.apiKey}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        prompt: this.formatPrompt(prompt, options),
        aspect_ratio: options.aspectRatio || '16:9',
        version: '6.1',
        stylize: options.stylize || 750
      })
    });

    if (!response.ok) throw new Error(`Midjourney API error: ${response.status}`);
    const task = await response.json();
    return this.pollTask(task.message_id || task.id);
  }

  formatPrompt(prompt, options) {
    // Add Midjourney-specific parameters
    const params = [];
    if (options.aspectRatio) params.push(`--ar ${options.aspectRatio}`);
    if (options.stylize) params.push(`--stylize ${options.stylize}`);
    if (options.quality) params.push(`--q ${options.quality}`);
    return `${prompt} ${params.join(' ')}`;
  }

  async pollTask(taskId, maxWait = 300000) {
    const start = Date.now();
    while (Date.now() - start < maxWait) {
      const response = await fetch(`${this.baseUrl}/status/${taskId}`, {
        headers: { 'Authorization': `Bearer ${this.apiKey}` }
      });
      const task = await response.json();

      if (task.status === 'completed') {
        return task.image_url || task.images[0];
      } else if (task.status === 'failed') {
        throw new Error(`Midjourney failed: ${task.error}`);
      }
      await new Promise(r => setTimeout(r, 10000));
    }
    throw new Error('Midjourney timeout');
  }

  generatePromptFile(prompt, options) {
    const fs = require('fs');
    const path = require('path');
    const outputDir = path.join(__dirname, '..', '..', 'drafts', 'sns', 'generated', 'image', 'midjourney-prompts');
    if (!fs.existsSync(outputDir)) fs.mkdirSync(outputDir, { recursive: true });

    const formatted = this.formatPrompt(prompt, options);
    const filename = `mj_${Date.now()}_${Math.random().toString(36).slice(2)}.txt`;
    const filepath = path.join(outputDir, filename);
    fs.writeFileSync(filepath, formatted);

    console.log(`📝 Midjourney prompt saved: ${filepath}`);
    console.log(`   Copy this to Discord: /imagine prompt: ${formatted}`);
    return { manual: true, prompt: formatted, file: filepath };
  }
}

module.exports = MidjourneyClient;
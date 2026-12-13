// FLUX.1 API Client (Black Forest Labs)
// Requires: FLUX_API_KEY environment variable
// Can also run locally with GPU

class FluxClient {
  constructor(apiKey = process.env.FLUX_API_KEY) {
    this.apiKey = apiKey;
    this.baseUrl = 'https://api.bfl.ml/v1';
  }

  async generateImage(prompt, options = {}) {
    // Try API first, fallback to local
    if (this.apiKey) {
      return this.generateViaApi(prompt, options);
    } else {
      return this.generateLocal(prompt, options);
    }
  }

  async generateViaApi(prompt, options = {}) {
    const response = await fetch(`${this.baseUrl}/flux-pro-1.1`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${this.apiKey}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        prompt: prompt,
        width: options.width || 1920,
        height: options.height || 1080,
        steps: options.steps || 28,
        guidance: options.guidance || 3.5,
        seed: options.seed
      })
    });

    if (!response.ok) throw new Error(`FLUX API error: ${response.status}`);
    const task = await response.json();
    return this.pollResult(task.id);
  }

  async pollResult(requestId, maxWait = 120000) {
    const start = Date.now();
    while (Date.now() - start < maxWait) {
      const response = await fetch(`${this.baseUrl}/get_result?id=${requestId}`, {
        headers: { 'Authorization': `Bearer ${this.apiKey}` }
      });
      const result = await response.json();

      if (result.status === 'Ready') {
        return result.result.sample;
      } else if (result.status === 'Error') {
        throw new Error(`FLUX generation failed: ${result.error}`);
      }
      await new Promise(r => setTimeout(r, 3000));
    }
    throw new Error('FLUX generation timeout');
  }

  async generateLocal(prompt, options = {}) {
    // Requires local FLUX installation
    const { execSync } = require('child_process');
    const outputPath = options.outputPath || `flux_${Date.now()}.png`;

    try {
      execSync(
        `python -m flux --prompt "${prompt.replace(/"/g, '\\"')}" --output "${outputPath}" --width ${options.width || 1920} --height ${options.height || 1080}`,
        { stdio: 'inherit', timeout: 120000 }
      );
      return outputPath;
    } catch (err) {
      throw new Error(`Local FLUX failed: ${err.message}. Install with: pip install flux`);
    }
  }
}

module.exports = FluxClient;
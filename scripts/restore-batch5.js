const fs = require('fs');
const { execSync } = require('child_process');

const articles = [
  '2026-12-15-display-resolution-changed.md',
  '2026-12-15-monitor-speaker-no-sound.md',
  '2026-12-15-webcam-image-freezes.md',
  '2026-12-15-smartphone-auto-brightness-trouble.md',
  '2026-12-15-printer-wifi-disconnect-check.md',
  '2026-12-15-plant-repotting-check.md',
  '2026-12-15-desk-fan-dust-cleaning.md',
  '2026-12-15-desk-drawer-labeling.md',
  '2026-12-15-humidifier-tank-slime-check.md',
  '2026-12-15-smartphone-wifi-auto-connect-off.md',
  '2026-12-15-mobile-data-usage-check.md',
  '2026-12-15-internet-contract-renewal-check.md',
  '2026-12-15-wifi-many-devices-check.md',
  '2026-12-15-email-cc-decision-check.md',
  '2026-12-15-meeting-cancellation-notice.md',
  '2026-12-15-year-end-greeting-send-check.md',
  '2026-12-15-learn-vocabulary-notebook-method.md',
  '2026-12-15-learn-note-photo-organizing.md',
  '2026-12-15-ai-email-tone-check.md',
  '2026-12-15-ai-practice-question-check.md',
];

const postsDir = 'docs/_posts';

for (const file of articles) {
  try {
    // Use git show with proper encoding
    const content = execSync(`git show HEAD~2:${postsDir}/${file}`, { encoding: 'utf8' });
    fs.writeFileSync(`${postsDir}/${file}`, content, 'utf8');
    console.log(`Restored: ${file}`);
  } catch (e) {
    console.error(`Failed to restore: ${file}`, e.message);
  }
}

console.log('done');
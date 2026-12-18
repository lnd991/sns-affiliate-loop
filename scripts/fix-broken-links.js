const fs = require('fs');
const path = require('path');

const postsDir = path.join(__dirname, '..', 'docs', '_posts');

// Map of broken links to their target files (based on check-posts.js output)
const brokenLinks = {
  '2026-12-11-air-duster-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/keyboard-cover-checklist/',
    '/sns-affiliate-loop/ha/2026/12/11/monitor-cleaner-checklist/',
    '/sns-affiliate-loop/ha/2026/12/11/awl-checklist/'
  ],
  '2026-12-11-audio-interface-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/earphone-checklist/'
  ],
  '2026-12-11-ballpoint-pen-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/pen-case-checklist/'
  ],
  '2026-12-11-binder-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/document-case-checklist/'
  ],
  '2026-12-11-binder-clip-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/paper-clip-checklist/',
    '/sns-affiliate-loop/ha/2026/12/11/paperweight-checklist/'
  ],
  '2026-12-11-bookend-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/bookshelf-checklist/',
    '/sns-affiliate-loop/ha/2026/12/11/desk-trash-bin-checklist/'
  ],
  '2026-12-11-business-card-folder-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/business-card-case-checklist/'
  ],
  '2026-12-11-cable-holder-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/outlet-cover-checklist/'
  ],
  '2026-12-11-card-ring-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/clip-case-checklist/'
  ],
  '2026-12-11-foot-warmer-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/cup-warmer-checklist/'
  ],
  '2026-12-11-headphone-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/pc-speaker-checklist/',
    '/sns-affiliate-loop/ha/2026/12/11/adapter-checklist/',
    '/sns-affiliate-loop/ha/2026/12/11/graphics-tablet-checklist/'
  ],
  '2026-12-11-headphone-stand-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/pc-speaker-checklist/'
  ],
  '2026-12-11-mouse-bungee-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/mouse-pad-checklist/'
  ],
  '2026-12-11-page-marker-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/bookmark-checklist/'
  ],
  '2026-12-11-tablet-case-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/tablet-checklist/'
  ],
  '2026-12-11-thank-you-letter-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/cover-letter-checklist/'
  ],
  '2026-12-11-under-monitor-storage-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/monitor-riser-checklist/',
    '/sns-affiliate-loop/ha/2026/12/11/desk-tray-checklist/'
  ],
  '2026-12-11-utility-knife-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/cutting-mat-checklist/'
  ],
  '2026-12-11-webcam-light-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/monitor-light-bar-checklist/'
  ],
  '2026-12-11-wifi-repeater-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/mobile-wifi-router-checklist/'
  ],
  '2026-12-11-wireless-lan-adapter-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/mobile-wifi-router-checklist/',
    '/sns-affiliate-loop/ha/2026/12/11/lan-cable-checklist/'
  ],
  '2026-12-11-wood-glue-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/shredder-checklist/'
  ],
  '2026-12-12-kitchen-timer-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/desk-clock-checklist/'
  ],
  '2026-12-12-wall-clock-checklist-ha.md': [
    '/sns-affiliate-loop/ha/2026/12/11/desk-clock-checklist/'
  ]
};

// Check which target files actually exist
function targetFileExists(targetUrl) {
  // Extract slug from URL
  const match = targetUrl.match(/\/ha\/(\d{4})\/(\d{2})\/(\d{2})\/([^\/]+)\/?$/);
  if (!match) return false;
  const [, year, month, day, slug] = match;
  const filename = `${year}-${month}-${day}-${slug}-ha.md`;
  const filepath = path.join(postsDir, filename);
  return fs.existsSync(filepath) && fs.readFileSync(filepath, 'utf8').trim().length > 0;
}

// Replace broken links with plain text
function fixBrokenLinks(filePath, brokenLinksForFile) {
  const content = fs.readFileSync(filePath, 'utf8');
  let newContent = content;
  let changed = false;
  
  for (const link of brokenLinksForFile) {
    const linkPattern = new RegExp(`\\[([^\\]]+)\\]\\(${link.replace(/[-\/\\^$*+?.()|[\]{}]/g, '\\$&')}\\)`, 'g');
    const matches = newContent.match(linkPattern);
    if (matches) {
      // Check if target file exists
      if (targetFileExists(link)) {
        console.log(`  Target exists: ${link} -> keep as link`);
        continue;
      } else {
        // Replace with plain text (just the link text)
        for (const match of matches) {
          const textMatch = match.match(/\[([^\]]+)\]/);
          if (textMatch) {
            newContent = newContent.replace(match, textMatch[1]);
            changed = true;
            console.log(`  Fixed: ${link} -> ${textMatch[1]}`);
          }
        }
      }
    }
  }
  
  if (changed) {
    fs.writeFileSync(filePath, newContent, 'utf8');
    console.log(`✓ Fixed ${path.basename(filePath)}`);
  } else {
    console.log(`✓ No changes needed for ${path.basename(filePath)}`);
  }
}

console.log('Fixing broken internal links...\n');

for (const [file, links] of Object.entries(brokenLinks)) {
  const filePath = path.join(postsDir, file);
  if (fs.existsSync(filePath)) {
    fixBrokenLinks(filePath, links);
  } else {
    console.log(`⚠ File not found: ${file}`);
  }
}

console.log('\nDone.');
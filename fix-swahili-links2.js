const fs = require('fs');
const path = require('path');

const postsDir = 'C:/Users/chi/Downloads/loop/docs/_posts';
const files = fs.readdirSync(postsDir).filter(f => f.endsWith('-sw.md'));

// Slugs that don't have Swahili versions yet (newly discovered)
const nonExistentSlugs = [
    'focus-notifications',
    'usb-c-hub-checklist',
    'hdmi-cable-checklist',
    'keyboard-cover-checklist',
    'monitor-cleaner-checklist',
    'awl-checklist',
    'focus-apps-checklist',
    'focus-bgm-white-noise',
    'hole-punch-checklist',
    'utility-knife-checklist',
    'desk-humidifier-checklist',
    'freelance-work-ordering-checklist',
    'rental-server-contract-checklist',
    'pc-microphone-checklist',
    'earphone-checklist',
    'ebook-learning-habit',
    'clip-case-checklist',
    'stapler-checklist',
    'paper-clip-checklist',
    'paperweight-checklist',
    'page-marker-checklist',
    'clip-light-checklist',
    'smartphone-stand-checklist',
    'file-stand-checklist',
    'shared-calendar-checklist',
    'desk-bookend-checklist',
    'notebook-checklist',
    'pen-case-checklist',
    'drafting-pen-checklist',
    'fountain-pen-ink-checklist',
    'document-case-checklist',
    'file-box-checklist',
    'work-file-naming',
    'clear-file-checklist',
    'online-printing-checklist',
    'data-entry-outsourcing-checklist',
    'expense-sheet-checklist',
    'receipt-file-checklist',
    'power-tap-checklist',
    'cable-tie-checklist',
    'cable-tray-checklist',
    'charging-station-checklist',
    'usb-c-cable-checklist',
    'mouse-bungee-checklist',
    'outlet-cover-checklist',
    'desk-trash-bin-checklist',
];

for (const file of files) {
    const filepath = path.join(postsDir, file);
    let content = fs.readFileSync(filepath, 'utf8');
    
    // Fix double /sns-affiliate-loop/ prefix in internal links
    content = content.replace(/\/sns-affiliate-loop\/sns-affiliate-loop\//g, '/sns-affiliate-loop/');
    
    // Convert links to non-existent articles to plain text
    for (const slug of nonExistentSlugs) {
        const linkPattern = new RegExp(`\\[([^\\]]+)\\]\\(/sns-affiliate-loop/sw/\\d{4}/\\d{2}/\\d{2}/${slug}/\\)`, 'g');
        content = content.replace(linkPattern, '$1');
    }
    
    // Write with UTF-8 (no BOM) and LF endings
    fs.writeFileSync(filepath, content, { encoding: 'utf8' });
    console.log(`Fixed: ${file}`);
}

console.log('Done!');
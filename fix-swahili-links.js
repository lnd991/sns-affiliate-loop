const fs = require('fs');
const path = require('path');

const postsDir = 'C:/Users/chi/Downloads/loop/docs/_posts';
const files = fs.readdirSync(postsDir).filter(f => f.endsWith('-sw.md'));

// Slugs that don't have Swahili versions yet (in the first 56 articles)
const nonExistentSlugs = [
    'iteration-126-home-office-data',
    'iteration-129-home-office-tool',
    'focus-bgm-white-noise',
    'focus-apps-checklist',
    'iteration-136-home-office-motivation',
    'iteration-138-home-office-device-maintenance',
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
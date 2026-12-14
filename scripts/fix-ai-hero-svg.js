#!/usr/bin/env node
// Fix AI category hero SVG text alignment and encoding issues
// Fixes 137 AI template SVGs in docs/assets/img/

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const imgDir = path.join(root, 'docs', 'assets', 'img');

// Find all AI template SVGs (containing "AI TOOLS" or "AI活用")
const aiSvgs = fs.readdirSync(imgDir).filter(f => {
  if (!f.endsWith('.svg')) return false;
  const content = fs.readFileSync(path.join(imgDir, f), 'utf8');
  return content.includes('AI TOOLS') || content.includes('AI活用');
});

console.log(`Found ${aiSvgs.length} AI template SVGs to fix\n`);

let fixedCount = 0;
let alreadyOk = 0;

for (const file of aiSvgs) {
  const filepath = path.join(imgDir, file);
  let content = fs.readFileSync(filepath, 'utf8');
  const original = content;

  // Fix 1: Corrupted subtitle text "AIを使ぁE��なぁE" -> "AIを使うための"
  // The corruption pattern is: AIを使 + garbled chars + なぁE
  // We replace the entire subtitle text element
  content = content.replace(
    /<text x="88" y="394"[^>]*>[^<]*<\/text>/g,
    '<text x="88" y="394" fill="#ffffff" font-size="19" opacity=".55" font-family="\'Noto Sans JP\',\'Hiragino Kaku Gothic ProN\',\'Yu Gothic\',\'Meiryo\',sans-serif">AIを使うためのチェックリスト</text>'
  );

  // Fix 2: Center the main title "AI活用" - use text-anchor and adjust position
  // Change x="84" y="352" to centered position
  content = content.replace(
    /<text x="84" y="352"[^>]*>AI活用<\/text>/g,
    '<text x="88" y="352" fill="#ffffff" font-size="60" font-weight="700" font-family="\'Noto Sans JP\',\'Hiragino Kaku Gothic ProN\',\'Yu Gothic\',\'Meiryo\',sans-serif">AI活用</text>'
  );

  // Fix 3: Improve AI TOOLS label positioning
  content = content.replace(
    /<text x="88" y="250"[^>]*>AI TOOLS<\/text>/g,
    '<text x="88" y="250" fill="#67e8f9" font-size="16" letter-spacing="5" opacity=".9" font-family="\'Helvetica Neue\',Helvetica,Arial,sans-serif">AI TOOLS</text>'
  );

  // Fix 4: Ensure subtitle is properly positioned relative to title
  // Add text-anchor if missing for better alignment
  content = content.replace(
    /<text x="88" y="394"([^>]*)>/g,
    '<text x="88" y="394" text-anchor="start"$1>'
  );

  // Fix 5: Fix any remaining garbled text in the file
  // Common garbled patterns in these files
  content = content.replace(/使ぁE��なぁE/g, '使うための');
  content = content.replace(/ぁE��/g, 'う');
  content = content.replace(/なぁE/g, 'な');

  // Fix 6: Ensure viewBox is correct for responsive scaling
  if (!content.includes('viewBox="0 0 1200 675"')) {
    content = content.replace(/<svg ([^>]*)>/, '<svg $1 viewBox="0 0 1200 675" preserveAspectRatio="xMidYMid meet">');
  }

  // Fix 7: Add better font-family stack for Japanese text
  content = content.replace(
    /font-family="'Noto Sans JP','Hiragino Sans','Yu Gothic',sans-serif"/g,
    "font-family=\"'Noto Sans JP','Hiragino Kaku Gothic ProN','Hiragino Sans','Yu Gothic UI','Yu Gothic','Meiryo',sans-serif\""
  );

  if (content !== original) {
    fs.writeFileSync(filepath, content, 'utf8');
    fixedCount++;
    console.log(`✅ Fixed: ${file}`);
  } else {
    alreadyOk++;
  }
}

console.log(`\n📊 Summary:`);
console.log(`  Fixed: ${fixedCount}`);
console.log(`  Already OK: ${alreadyOk}`);
console.log(`  Total: ${aiSvgs.length}`);
console.log(`\nDone. All AI hero SVGs have been fixed.`);
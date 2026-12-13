#!/usr/bin/env node
// Organize and rename shot files from shooting session
// Usage: node scripts/organize-shot-files.js --slug=iteration-066-used-pc-windows11 --source=/path/to/raw/footage

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const shotlistDir = path.join(root, 'drafts', 'sns', 'shotlists');
const assetsDir = path.join(root, 'drafts', 'sns', 'assets');

const args = process.argv.slice(2);
const targetSlug = args.find(a => a.startsWith('--slug='))?.split('=')[1];
const sourceDir = args.find(a => a.startsWith('--source='))?.split('=')[1];
const dryRun = args.includes('--dry-run');

if (!targetSlug) {
  console.error('Usage: node scripts/organize-shot-files.js --slug=<slug> --source=<source_dir> [--dry-run]');
  process.exit(1);
}

if (!sourceDir || !fs.existsSync(sourceDir)) {
  console.error(`Source directory not found: ${sourceDir}`);
  process.exit(1);
}

const shotlistFile = path.join(shotlistDir, `shotlist-${targetSlug}.md`);
if (!fs.existsSync(shotlistFile)) {
  console.error(`Shotlist not found: ${shotlistFile}`);
  process.exit(1);
}

// Parse shotlist to get expected shots
function parseShotlist(filepath) {
  const content = fs.readFileSync(filepath, 'utf8');
  const shots = [];
  const lines = content.split('\n');
  
  let currentShot = null;
  for (const line of lines) {
    if (line.startsWith('#### ')) {
      if (currentShot) shots.push(currentShot);
      const match = line.match(/####\s+(\S+)\s+—\s+(.+)/);
      currentShot = {
        id: match ? match[1] : '',
        description: match ? match[2] : line.replace('#### ', ''),
        type: '',
        priority: '',
        visual: '',
        duration: '',
        section: '',
        notes: ''
      };
    } else if (line.startsWith('### ')) {
      const typeMatch = line.match(/###\s+(.+)\s+\((\d+)\s+shots?\)/);
      if (typeMatch) {
        const typeLabel = typeMatch[1];
        // Map to type key
        const typeMap = {
          '環境・全景ショット': 'environment',
          '手元・チェックリスト実演': 'hands_on',
          '手順・ステップ実演': 'procedure',
          '比較・判断軸可視化': 'comparison',
          'ギア・機器クローズアップ': 'product_closeup',
          '画面収録': 'screen_recording',
          'Bロール・汎用ストック': 'broll'
        };
        currentShot = currentShot || {};
        currentShot.type = typeMap[typeLabel] || 'unknown';
      }
    } else if (currentShot && line.startsWith('- **Priority**:')) {
      currentShot.priority = line.replace('- **Priority**:', '').trim();
    }
  }
  if (currentShot) shots.push(currentShot);
  
  return shots.filter(s => s.id);
}

const shots = parseShotlist(shotlistFile);
console.log(`Found ${shots.length} expected shots for ${targetSlug}`);

// Create target directory structure
const slugAssetsDir = path.join(assetsDir, targetSlug);
const subdirs = ['raw', 'selected', 'edited', 'exports', 'thumbnails'];
if (!dryRun) {
  subdirs.forEach(d => {
    const dir = path.join(slugAssetsDir, d);
    if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true });
  });
}

// Generate rename mapping
const mapping = [];
const sourceFiles = fs.readdirSync(sourceDir).filter(f => /\.(mp4|mov|mkv|avi|mp3|wav|m4a)$/i.test(f));
console.log(`Found ${sourceFiles.length} source files in ${sourceDir}`);

// Simple matching by order or name similarity
sourceFiles.forEach((file, index) => {
  const shot = shots[index % shots.length];
  const ext = path.extname(file);
  const newName = `shot-${targetSlug}-${shot.id}${ext}`;
  mapping.push({
    original: file,
    newName: newName,
    shotId: shot.id,
    shotType: shot.type,
    priority: shot.priority,
    targetDir: path.join(slugAssetsDir, 'raw')
  });
});

// Print mapping table
console.log('\n=== Rename Mapping ===');
console.log('Original Name                    | New Name                          | Shot ID          | Type');
console.log('--------------------------------|-----------------------------------|------------------|------------');
mapping.forEach(m => {
  const orig = m.original.padEnd(32);
  const newN = m.newName.padEnd(35);
  const sid = m.shotId.padEnd(16);
  console.log(`${orig} | ${newN} | ${sid} | ${m.shotType}`);
});

// Execute or show dry run
if (dryRun) {
  console.log('\n[DRY RUN] No files moved. Run without --dry-run to execute.');
} else {
  console.log('\n=== Executing ===');
  mapping.forEach(m => {
    const src = path.join(sourceDir, m.original);
    const dst = path.join(m.targetDir, m.newName);
    try {
      fs.copyFileSync(src, dst);
      console.log(`✓ ${m.original} -> ${m.newName}`);
    } catch (e) {
      console.error(`✗ ${m.original}: ${e.message}`);
    }
  });
  
  // Write mapping CSV
  const csvPath = path.join(slugAssetsDir, 'file_mapping.csv');
  const csvLines = ['Original File,New Name,Shot ID,Shot Type,Priority,Target Dir'];
  mapping.forEach(m => {
    csvLines.push(`${m.original},${m.newName},${m.shotId},${m.shotType},${m.priority},${m.targetDir}`);
  });
  fs.writeFileSync(csvPath, csvLines.join('\n'));
  console.log(`\nMapping saved to: ${csvPath}`);
  
  // Generate import list for CapCut/Premiere
  const importList = path.join(slugAssetsDir, 'import_list.txt');
  const importLines = mapping.map(m => path.join('raw', m.newName));
  fs.writeFileSync(importList, importLines.join('\n'));
  console.log(`Import list saved to: ${importList}`);
}

console.log('\nDone.');
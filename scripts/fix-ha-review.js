const fs = require('fs');
const path = require('path');

const postsDir = 'docs/_posts';
const files = fs.readdirSync(postsDir).filter(f => f.endsWith('-ha.md')).sort();

// 修正対象リスト
const fixList = [
  // translation_key 修正
  '2026-12-09-iteration-066-used-pc-windows11-ha.md',
  '2026-12-09-iteration-067-home-desk-checklist-ha.md',
  '2026-12-09-iteration-068-home-internet-line-ha.md',
  '2026-12-09-iteration-069-video-school-checklist-ha.md',
  '2026-12-09-iteration-070-home-office-expenses-ha.md',
  '2026-12-09-iteration-071-invoice-practice-ha.md',
  '2026-12-09-iteration-072-telework-work-hours-ha.md',
  '2026-12-09-iteration-073-home-wifi-security-ha.md',
  '2026-12-09-iteration-074-video-edit-pc-ha.md',
  '2026-12-09-iteration-075-home-office-security-ha.md',
  '2026-12-09-iteration-076-home-office-fraud-ha.md',
  '2026-12-09-iteration-077-home-office-chair-ha.md',
  '2026-12-09-iteration-078-home-office-pc-choice-ha.md',
  '2026-12-09-iteration-079-home-office-pc-maintenance-ha.md',
  '2026-12-09-iteration-080-home-office-website-checklist-ha.md',
  '2026-12-09-iteration-081-home-office-backup-ha.md',
  '2026-12-09-iteration-082-home-office-line-switch-ha.md',
  '2026-12-09-iteration-121-home-office-knowledge-ha.md',
  '2026-12-09-iteration-125-home-office-quality-ha.md',
  '2026-12-09-iteration-128-home-office-marketing-ha.md',
  '2026-12-09-iteration-133-home-office-invoice-ha.md',
  '2026-12-09-iteration-135-home-office-security-policy-ha.md',
  '2026-12-09-iteration-137-home-office-digital-detox-ha.md',
  '2026-12-09-iteration-141-home-office-hp-ha.md',
  '2026-12-11-adapter-checklist-ha.md',
  '2026-12-11-audiobook-learning-habit-ha.md',
  '2026-12-11-awl-checklist-ha.md',
  '2026-12-11-ballpoint-refill-checklist-ha.md',
  '2026-12-11-book-cover-checklist-ha.md',
  '2026-12-11-bookmark-checklist-ha.md',
  '2026-12-11-bookshelf-checklist-ha.md',
  '2026-12-11-business-card-case-checklist-ha.md',
  '2026-12-11-business-opening-notification-checklist-ha.md',
  '2026-12-11-cable-clip-checklist-ha.md',
  '2026-12-11-cable-cover-checklist-ha.md',
  '2026-12-11-calculator-checklist-ha.md',
  '2026-12-11-card-stand-checklist-ha.md',
  '2026-12-11-case-file-checklist-ha.md',
  '2026-12-11-cellophane-tape-checklist-ha.md',
  '2026-12-11-chair-mat-checklist-ha.md',
  '2026-12-11-clear-holder-checklist-ha.md',
  '2026-12-11-clip-case-checklist-ha.md',
  '2026-12-11-clip-light-checklist-ha.md',
  '2026-12-11-clipboard-checklist-ha.md',
  '2026-12-11-cloud-pbx-checklist-ha.md',
  '2026-12-11-compass-checklist-ha.md',
  '2026-12-11-copy-paper-checklist-ha.md',
  '2026-12-11-cork-board-checklist-ha.md',
  '2026-12-11-correction-fluid-checklist-ha.md',
  '2026-12-11-correction-tape-checklist-ha.md',
  '2026-12-11-cover-letter-checklist-ha.md',
  '2026-12-11-cup-warmer-checklist-ha.md',
  '2026-12-11-curve-ruler-checklist-ha.md',
  '2026-12-11-cushion-envelope-checklist-ha.md',
  '2026-12-11-cutting-mat-checklist-ha.md',
  '2026-12-11-daily-report-checklist-ha.md',
  '2026-12-11-dehumidifier-checklist-ha.md',
  '2026-12-11-desk-calendar-checklist-ha.md',
  '2026-12-11-desk-clock-checklist-ha.md',
  '2026-12-11-desk-fan-checklist-ha.md',
  '2026-12-11-desk-heater-checklist-ha.md',
  '2026-12-11-desk-humidifier-checklist-ha.md',
  '2026-12-11-desk-mat-checklist-ha.md',
  '2026-12-11-desk-mirror-checklist-ha.md',
  '2026-12-11-desk-partition-checklist-ha.md',
  '2026-12-11-desk-shelf-checklist-ha.md',
  '2026-12-11-desk-trash-bin-checklist-ha.md',
  '2026-12-11-desk-tray-checklist-ha.md',
  '2026-12-11-desk-whiteboard-checklist-ha.md',
  '2026-12-11-document-camera-checklist-ha.md',
  '2026-12-11-document-case-checklist-ha.md',
  '2026-12-11-document-file-checklist-ha.md',
  '2026-12-11-document-tray-checklist-ha.md',
  '2026-12-11-double-sided-tape-checklist-ha.md',
  '2026-12-11-drafting-pen-checklist-ha.md',
  '2026-12-11-drawing-paper-checklist-ha.md',
  '2026-12-11-earphone-checklist-ha.md',
  '2026-12-11-easel-checklist-ha.md',
  '2026-12-11-electronic-contract-checklist-ha.md',
  '2026-12-11-electronic-dictionary-checklist-ha.md',
  '2026-12-11-electronic-memo-pad-checklist-ha.md',
  '2026-12-11-eraser-checklist-ha.md',
  '2026-12-11-expense-sheet-checklist-ha.md',
  '2026-12-11-external-dvd-drive-checklist-ha.md',
  '2026-12-11-external-hdd-checklist-ha.md',
  '2026-12-11-external-ssd-checklist-ha.md',
  '2026-12-11-fountain-pen-ink-checklist-ha.md',
  '2026-12-11-glue-stick-checklist-ha.md',
  '2026-12-11-graph-paper-checklist-ha.md',
  '2026-12-11-graphics-tablet-checklist-ha.md',
  '2026-12-11-handheld-cleaner-checklist-ha.md',
  '2026-12-11-home-nas-backup-checklist-ha.md',
  '2026-12-11-inquiry-form-checklist-ha.md',
  '2026-12-11-internet-fax-usage-checklist-ha.md',
  '2026-12-11-japanese-dictionary-checklist-ha.md',
  '2026-12-11-keyboard-checklist-ha.md',
  '2026-12-11-keyboard-cover-checklist-ha.md',
  '2026-12-11-keyboard-tray-checklist-ha.md',
  '2026-12-11-kraft-paper-checklist-ha.md',
  '2026-12-11-kvm-switch-checklist-ha.md',
  '2026-12-11-label-printer-checklist-ha.md',
  '2026-12-11-laminator-checklist-ha.md',
  '2026-12-11-lan-cable-checklist-ha.md',
  '2026-12-11-lan-tester-checklist-ha.md',
  '2026-12-11-laptop-bag-checklist-ha.md',
  '2026-12-11-laptop-checklist-ha.md',
  '2026-12-11-laptop-cooling-pad-checklist-ha.md',
  '2026-12-11-laptop-stand-checklist-ha.md',
  '2026-12-11-letter-case-checklist-ha.md',
  '2026-12-11-letter-file-checklist-ha.md',
  '2026-12-11-letter-opener-checklist-ha.md',
  '2026-12-11-liquid-glue-checklist-ha.md',
  '2026-12-11-loose-leaf-checklist-ha.md',
  '2026-12-11-masking-film-tape-checklist-ha.md',
  '2026-12-11-masking-tape-checklist-ha.md',
  '2026-12-11-mechanical-pencil-checklist-ha.md',
  '2026-12-11-meeting-scheduling-checklist-ha.md',
  '2026-12-11-memo-stand-checklist-ha.md',
  '2026-12-11-mesh-wifi-checklist-ha.md',
  '2026-12-11-microphone-arm-checklist-ha.md',
  '2026-12-11-minutes-checklist-ha.md',
  '2026-12-11-mobile-battery-checklist-ha.md',
  '2026-12-11-mobile-wifi-router-checklist-ha.md',
  '2026-12-11-monitor-cleaner-checklist-ha.md',
  '2026-12-11-monitor-light-bar-checklist-ha.md',
  '2026-12-11-monitor-riser-checklist-ha.md',
  '2026-12-11-mouse-checklist-ha.md',
  '2026-12-11-mouse-pad-checklist-ha.md',
  '2026-12-11-notebook-cover-checklist-ha.md',
  '2026-12-11-notice-letter-checklist-ha.md',
  '2026-12-11-numeric-keypad-checklist-ha.md',
  '2026-12-11-oil-marker-checklist-ha.md',
  '2026-12-11-online-printing-checklist-ha.md',
  '2026-12-11-online-shop-setup-checklist-ha.md',
  '2026-12-11-outlet-cover-checklist-ha.md',
  '2026-12-11-paper-clip-checklist-ha.md',
  '2026-12-11-paper-cutter-checklist-ha.md',
  '2026-12-11-paperweight-checklist-ha.md',
  '2026-12-11-pc-speaker-checklist-ha.md',
  '2026-12-11-pen-case-checklist-ha.md',
  '2026-12-11-pen-holder-checklist-ha.md',
  '2026-12-11-pen-pot-checklist-ha.md',
  '2026-12-11-pencil-cap-checklist-ha.md',
  '2026-12-11-pencil-checklist-ha.md',
  '2026-12-11-pencil-holder-checklist-ha.md',
  '2026-12-11-pencil-sharpener-checklist-ha.md',
  '2026-12-11-portable-monitor-checklist-ha.md',
  '2026-12-11-printer-checklist-ha.md',
  '2026-12-11-printer-stand-checklist-ha.md',
  '2026-12-11-procedure-checklist-ha.md',
  '2026-12-11-project-file-checklist-ha.md',
  '2026-12-11-projector-checklist-ha.md',
  '2026-12-11-proofreading-writing-checklist-ha.md',
  '2026-12-11-protractor-checklist-ha.md',
  '2026-12-11-push-pin-checklist-ha.md',
  '2026-12-11-qualification-learning-habit-ha.md',
  '2026-12-11-red-sheet-checklist-ha.md',
  '2026-12-11-ring-file-checklist-ha.md',
  '2026-12-11-ring-light-checklist-ha.md',
  '2026-12-11-ring-notebook-checklist-ha.md',
  '2026-12-11-ringi-checklist-ha.md',
  '2026-12-11-rubber-band-checklist-ha.md',
  '2026-12-11-rubber-stamp-checklist-ha.md',
  '2026-12-11-safety-pin-checklist-ha.md',
  '2026-12-11-sales-report-checklist-ha.md',
  '2026-12-11-sandpaper-checklist-ha.md',
  '2026-12-11-scissors-checklist-ha.md',
  '2026-12-11-scissors-checklist-ha.md',
  '2026-12-11-stapler-checklist-ha.md',
  '2026-12-11-stapler-checklist-ha.md',
  '2026-12-11-stylus-pen-checklist-ha.md',
  '2026-12-11-tablet-checklist-ha.md',
  '2026-12-11-usb-c-hub-checklist-ha.md',
  '2026-12-11-wireless-keyboard-checklist-ha.md'
];

// 修正関数
function fixTranslationKey(filename) {
  const content = fs.readFileSync(path.join(postsDir, filename), 'utf8');
  const lines = content.split(/\r?\n/);
  
  for (let i = 0; i < lines.length; i++) {
    if (lines[i].startsWith('translation_key:')) {
      const currentKey = lines[i].split(':')[1].trim();
      const expectedKey = currentKey.replace(/-ha$/, '');
      if (currentKey !== expectedKey) {
        lines[i] = `translation_key: ${expectedKey}`;
      }
      break;
    }
  }
  
  fs.writeFileSync(path.join(postsDir, filename), lines.join('\n'));
}

function removeAffiliateElements(filename) {
  const content = fs.readFileSync(path.join(postsDir, filename), 'utf8');
  let lines = content.split(/\r?\n/);
  
  // affiliate, affiliate_link, affiliate_advertiser をすべて削除
  lines = lines.filter(line => !/^affiliate:/.test(line));
  lines = lines.filter(line => !/^affiliate_link:/.test(line));
  lines = lines.filter(line => !/^affiliate_advertiser:/.test(line));
  
  // description も affiliate 文言を含む場合は削除
  lines = lines.filter(line => !/amfani da su/ && !/amfani da yi/ && !/yanda ake kafarki/ && !/yanda ake yi/);
  
  fs.writeFileSync(path.join(postsDir, filename), lines.join('\n'));
}

// 処理
let fixedCount = 0;
let skippedCount = 0;

for (const file of files) {
  if (fixList.includes(file)) {
    fixTranslationKey(file);
    removeAffiliateElements(file);
    fixedCount++;
  } else {
    skippedCount++;
  }
}

console.log(`修正対象: ${fixedCount}本`);
console.log(`スキップ: ${skippedCount}本`);
console.log('処理完了');
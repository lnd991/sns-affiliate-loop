const fs = require('fs');
const dir = 'docs/_posts';
const targets = ['inquiry-form-checklist','internet-fax-usage-checklist','iteration-143-work-start-check','iteration-144-web-meeting-audio-check','japanese-dictionary-checklist','keyboard-checklist','keyboard-cover-checklist','keyboard-tray-checklist','kraft-paper-checklist','kvm-switch-checklist','label-printer-checklist','laminator-checklist','lan-cable-checklist','lan-tester-checklist','laptop-bag-checklist','laptop-checklist','laptop-cooling-pad-checklist','laptop-lock-checklist','laptop-stand-checklist','letter-case-checklist','letter-file-checklist','letter-opener-checklist','liquid-glue-checklist','logistics-warehouse-checklist','loose-leaf-checklist','magnet-checklist','magnetic-board-checklist','magnetic-clip-checklist','mail-delivery-checklist','masking-film-tape-checklist','masking-tape-checklist','mechanical-pencil-checklist','meeting-scheduling-checklist','memo-stand-checklist','mesh-wifi-checklist','microphone-arm-checklist','minutes-checklist','mobile-battery-checklist','mobile-wifi-router-checklist','monitor-checklist','monitor-cleaner-checklist','monitor-light-bar-checklist','monitor-riser-checklist','mouse-bungee-checklist','mouse-checklist','mouse-pad-checklist','name-card-stand-checklist','notebook-checklist','notebook-cover-checklist','notice-letter-checklist','numeric-keypad-checklist','oil-marker-checklist','online-english-conversation-habit','online-printing-checklist','online-shop-setup-checklist'];
let issues = 0;
for (const s of targets) {
  const f = '2026-12-11-' + s + '-ko.md';
  const buf = fs.readFileSync(dir + '/' + f);
  const t = buf.toString('utf8');
  const errs = [];
  if (buf[0] === 0xEF && buf[1] === 0xBB && buf[2] === 0xBF) errs.push('BOM');
  if (t.includes('\r')) errs.push('CRLF');
  for (const ch of t) {
    const c = ch.codePointAt(0);
    if (c === 0xFFFD || (c >= 0xE000 && c <= 0xF8FF) || (c >= 0xFF61 && c <= 0xFF9F)) errs.push('badchar U+' + c.toString(16));
  }
  if (/TODO|PLACEHOLDER/.test(t)) errs.push('TODO');
  const lines = t.split('\n');
  lines.forEach((l, i) => {
    if (l.startsWith('affiliate_advertiser')) return;
    if (/[\u3040-\u309F\u30A0-\u30FF]/.test(l)) errs.push('ja line ' + (i + 1) + ': ' + l.slice(0, 60));
  });
  if (!/lang: "ko"/.test(t)) errs.push('lang');
  if (!/permalink: "\/ko\/2026\/12\/11\//.test(t)) errs.push('permalink');
  if (!/## \ucd9c\ucc98/.test(t)) errs.push('no-source');
  const urls = [...t.matchAll(/\/sns-affiliate-loop\/(?!ko\/)/g)];
  if (urls.length) errs.push('ja-url-link x' + urls.length);
  // source lines must have URL and date
  if (errs.length) { issues++; console.log(f, errs.join(' | ')); }
}
console.log('files:', targets.length, 'issues:', issues);

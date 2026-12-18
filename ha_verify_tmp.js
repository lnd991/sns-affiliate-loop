const fs = require('fs');
const path = require('path');
const postsDir = 'docs/_posts';
const remaining = JSON.parse(fs.readFileSync('ha_remaining.json', 'utf8'));
function parseFm(text) {
  const m = text.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!m) return null;
  const fm = {};
  for (const line of m[1].split(/\r?\n/)) {
    const mm = line.match(/^([A-Za-z_]+):\s*(.*)$/);
    if (mm) fm[mm[1]] = mm[2].trim().replace(/^"(.*)"$/, '$1');
  }
  return { fm, body: text.slice(m[0].length) };
}
let problems = [];
let ok = 0;
for (const t of remaining) {
  const dateDash = t.date.replace(/\//g, '-');
  const jpName = dateDash + '-' + t.slug + '.md';
  const haName = dateDash + '-' + t.slug + '-ha.md';
  const jpPath = path.join(postsDir, jpName);
  const haPath = path.join(postsDir, haName);
  if (!fs.existsSync(haPath)) { problems.push(haName + ': MISSING'); continue; }
  const haBuf = fs.readFileSync(haPath);
  if (haBuf.length >= 3 && haBuf[0] === 0xEF && haBuf[1] === 0xBB && haBuf[2] === 0xBF) problems.push(haName + ': BOM present');
  const haText = haBuf.toString('utf8');
  if (haText.includes('\r\n')) problems.push(haName + ': CRLF present');
  if (/[\uFFFD\uE000-\uF8FF\u2001\u2181\uFF61-\uFF9F]|ÁE/.test(haText)) problems.push(haName + ': mojibake signature');
  if (/\b(TODO|TBD)\b|placeholder/i.test(haText)) problems.push(haName + ': placeholder/TODO');
  const parsed = parseFm(haText);
  if (!parsed) { problems.push(haName + ': no front matter'); continue; }
  const { fm, body } = parsed;
  const jpText = fs.readFileSync(jpPath, 'utf8');
  const jpParsed = parseFm(jpText);
  const jfm = jpParsed ? jpParsed.fm : {};
  const expectedPermalink = '/ha/' + t.date + '/' + t.slug + '/';
  if (fm.layout !== 'post') problems.push(haName + ': layout=' + fm.layout);
  if (!fm.title) problems.push(haName + ': missing title');
  if (!fm.description) problems.push(haName + ': missing description');
  if (fm.category !== jfm.category) problems.push(haName + ': category mismatch ha=' + fm.category + ' jp=' + jfm.category);
  if (fm.translation_key !== t.slug) problems.push(haName + ': translation_key=' + fm.translation_key);
  if (fm.lang !== 'ha') problems.push(haName + ': lang=' + fm.lang);
  if (fm.permalink !== expectedPermalink) problems.push(haName + ': permalink=' + fm.permalink + ' expected ' + expectedPermalink);
  if (fm.date !== jfm.date) problems.push(haName + ': date mismatch ha=' + fm.date + ' jp=' + jfm.date);
  if ((fm.image || '') !== (jfm.image || '')) problems.push(haName + ': image mismatch ha=' + fm.image + ' jp=' + jfm.image);
  if ('affiliate' in fm || 'affiliate_link' in fm || 'affiliate_advertiser' in fm) problems.push(haName + ': affiliate field present');
  if (!body.includes('## Manazarta')) problems.push(haName + ': missing ## Manazarta');
  // disclosure: if JP has affiliate_link, body must contain tallace or haɗin gwiwa
  if (jfm.affiliate_link && !/tallace|haɗin gwiwa/i.test(body)) problems.push(haName + ': missing disclosure (JP has affiliate_link)');
  // JP internal URLs must not remain
  if (/\]\(\/2026\//.test(body) || /\]\(\/sns-affiliate-loop\/2026\//.test(body)) problems.push(haName + ': JP internal URL remains');
  if (/\]\(\/ha\//.test(body)) problems.push(haName + ': internal link without baseurl');
  // ref lines checked date
  const refIdx = body.indexOf('## Manazarta');
  if (refIdx >= 0) {
    const refSec = body.slice(refIdx);
    const refLines = refSec.split(/\r?\n/).filter(l => /^\s*-\s+/.test(l) && /https?:\/\//.test(l));
    if (refLines.length === 0) problems.push(haName + ': Manazarta has no source lines');
    for (const l of refLines) {
      if (!/ranar tabbatarwa:\s*\d{4}-\d{2}-\d{2}/i.test(l)) problems.push(haName + ': ref line lacks ranar tabbatarwa: ' + l.slice(0, 80));
      if (!/\]\(https?:\/\/[^)]+\)/.test(l)) problems.push(haName + ': ref URL not markdown link: ' + l.slice(0, 80));
    }
  }
  ok++;
}
const totalHa = fs.readdirSync(postsDir).filter(f => f.endsWith('-ha.md')).length;
console.log('checked remaining:', remaining.length, 'ok-files:', ok, 'problems:', problems.length, 'total ha files now:', totalHa);
for (const p of problems.slice(0, 200)) console.log('- ' + p);
if (problems.length > 200) console.log('... and ' + (problems.length - 200) + ' more');

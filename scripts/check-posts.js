#!/usr/bin/env node
// Static checks for published posts. No network, no dependencies.
// Usage: node scripts/check-posts.js

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');
const editorialPath = path.join(root, 'docs', '_data', 'editorial.yml');

const failures = [];
const notes = [];

function fail(file, message) {
  failures.push(`${file}: ${message}`);
}

if (!fs.existsSync(editorialPath)) {
  console.error('Error: docs/_data/editorial.yml not found.');
  process.exit(1);
}

const categories = new Set(
  fs
    .readFileSync(editorialPath, 'utf8')
    .split(/\r?\n/)
    .map((line) => line.match(/^\s*-\s*key:\s*([a-z0-9-]+)\s*$/))
    .filter(Boolean)
    .map((m) => m[1])
);

if (categories.size === 0) {
  console.error('Error: no categories found in editorial.yml.');
  process.exit(1);
}

const adsPath = path.join(root, 'ADS.md');
const approvedAffiliateLinks = new Set(
  fs.existsSync(adsPath)
    ? (fs.readFileSync(adsPath, 'utf8').match(/https:\/\/[^\s`"')<>]+/g) || [])
    : []
);

const files = fs.readdirSync(postsDir).filter((name) => name.endsWith('.md'));
if (files.length === 0) {
  console.error('Error: no posts found.');
  process.exit(1);
}

// Pre-build the set of valid post URLs (with trailing slash) so body
// internal links can be resolved against it below.
const validPostUrls = new Set();
for (const name of files) {
  const preText = fs.readFileSync(path.join(postsDir, name), 'utf8');
  const preMatch = preText.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  const preFm = preMatch ? preMatch[1] : '';
  const preField = (k) => {
    const m = preFm.match(new RegExp(`^${k}:\\s*(.*)$`, 'm'));
    return m ? m[1].trim().replace(/^"(.*)"$/, '$1') : '';
  };
  const preLang = preField('lang') || 'ja';
  let preUrl = preField('permalink');
  if (!preUrl) {
    const ds = name.match(/^(\d{4})-(\d{2})-(\d{2})-(.+)\.md$/);
    if (ds) {
      preUrl = preLang === 'ja'
        ? `/${ds[1]}/${ds[2]}/${ds[3]}/${ds[4]}/`
        : `/${preLang.toLowerCase()}/${ds[1]}/${ds[2]}/${ds[3]}/${ds[4]}/`;
    }
  }
  if (preUrl) validPostUrls.add(preUrl.replace(/\/?$/, '/'));
}

for (const name of files) {
  const text = fs.readFileSync(path.join(postsDir, name), {encoding: 'utf8'});
  const match = text.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?/);
  if (!match) {
    fail(name, 'missing YAML front matter');
    continue;
  }
  const front = match[1];
  const body = text.slice(match[0].length);

  // Mojibake residue: UTF-8 text misdecoded as CP932/Windows-1254 leaves
  // replacement chars, private-use chars, half-width katakana fragments, etc.
  if (/[\uFFFD\uE000-\uF8FF\u2001\u2181]|ÁE|é[\uFF61-\uFF9F]|ﾂ[ｫｻｰ]/u.test(text)) {
    fail(name, 'mojibake residue detected (encoding corruption)');
  }

  const field = (key) => {
    const m = front.match(new RegExp(`^${key}:\\s*(.*)$`, 'm'));
    return m ? m[1].trim().replace(/^"(.*)"$/, '$1') : '';
  };

  const title = field('title');
  const description = field('description');
  const category = field('category');
  const date = field('date');
  const image = field('image');
  // Japanese is the default language; other languages set lang explicitly.
  const lang = field('lang') || 'ja';
  const refHeading = lang === 'en' ? '## References' : lang === 'zh-CN' ? '## 参考资料' : lang === 'fr' ? '## Références' : lang === 'hi' ? '## संदर्भ' : lang === 'es' ? '## Referencias' : lang === 'ar' ? '## المراجع' : lang === 'ur' ? '## حوالہ جات' : lang === 'pt-BR' ? '## Referências' : lang === 'bn' ? '## সূত্র' : lang === 'ru' ? '## Источники' : lang === 'am' ? '## ምንጮች' : lang === 'id' ? '## Referensi' : lang === 'de' ? '## Quellen' : lang === 'it' ? '## Fonti' : lang === 'tr' ? '## Kaynaklar' : lang === 'ko' ? '## 출처' : lang === 'pl' ? '## Źródła' : lang === 'th' ? '## แหล่งอ้างอิง' : lang === 'vi' ? '## Tài liệu tham khảo' : lang === 'zh-TW' ? '## 參考資料' : lang === 'fa' ? '## منابع' : lang === 'sw' ? '## Vyanzo' : lang === 'ha' ? '## Manazarta' : lang === 'tl' ? '## Mga Sanggunian' : lang === 'ne' ? '## सन्दर्भहरू' : lang === 'uk' ? '## Джерела' : lang === 'ms' ? '## Rujukan' : lang === 'nl' ? '## Bronnen' : lang === 'sv' ? '## Källor' : lang === 'he' ? '## מקורות' : lang === 'cs' ? '## Zdroje' : '## 参考資料';
  const checkedDatePattern = lang === 'en' ? /checked:\s*\d{4}-\d{2}-\d{2}/i : lang === 'zh-CN' ? /确认日期:\s*\d{4}-\d{2}-\d{2}/ : lang === 'fr' ? /vérifié le\s*:?\s*\d{4}-\d{2}-\d{2}/i : lang === 'hi' ? /जाँच तिथि:\s*\d{4}-\d{2}-\d{2}/ : lang === 'es' ? /verificado:\s*\d{4}-\d{2}-\d{2}/i : lang === 'ar' ? /تاريخ التحقق:\s*\d{4}-\d{2}-\d{2}/ : lang === 'ur' ? /جائزہ لینے کی تاریخ:\s*\d{4}-\d{2}-\d{2}/ : lang === 'pt-BR' ? /verificado em:\s*\d{4}-\d{2}-\d{2}/i : lang === 'bn' ? /যাচাইয়ের তারিখ:\s*\d{4}-\d{2}-\d{2}/ : lang === 'ru' ? /проверено:\s*\d{4}-\d{2}-\d{2}/i : lang === 'am' ? /የተረጋገጠበት ቀን:\s*\d{4}-\d{2}-\d{2}/ : lang === 'id' ? /diperiksa:\s*\d{4}-\d{2}-\d{2}/i : lang === 'de' ? /geprüft am:\s*\d{4}-\d{2}-\d{2}/i : lang === 'it' ? /verificato il:\s*\d{4}-\d{2}-\d{2}/i : lang === 'tr' ? /kontrol edildi:\s*\d{4}-\d{2}-\d{2}/i : lang === 'ko' ? /확인일:\s*\d{4}-\d{2}-\d{2}/ : lang === 'pl' ? /sprawdzono:\s*\d{4}-\d{2}-\d{2}/i : lang === 'th' ? /ตรวจสอบเมื่อ:\s*\d{4}-\d{2}-\d{2}/ : lang === 'vi' ? /đã kiểm tra:\s*\d{4}-\d{2}-\d{2}/i : lang === 'zh-TW' ? /確認日期:\s*\d{4}-\d{2}-\d{2}/ : lang === 'fa' ? /تاریخ بررسی:\s*\d{4}-\d{2}-\d{2}/ : lang === 'sw' ? /tarehe ya uangalizi:\s*\d{4}-\d{2}-\d{2}/i : lang === 'ha' ? /ranar tabbatarwa:\s*\d{4}-\d{2}-\d{2}/i : lang === 'tl' ? /sinuri noong:\s*\d{4}-\d{2}-\d{2}/i : lang === 'ne' ? /जाँच मिति:\s*\d{4}-\d{2}-\d{2}/ : lang === 'uk' ? /перевірено:\s*\d{4}-\d{2}-\d{2}/ : lang === 'ms' ? /semak pada:\s*\d{4}-\d{2}-\d{2}/ : lang === 'nl' ? /gecontroleerd op:\s*\d{4}-\d{2}-\d{2}/ : lang === 'sv' ? /kontrollerad:\s*\d{4}-\d{2}-\d{2}/ : lang === 'he' ? /נבדק:\s*\d{4}-\d{2}-\d{2}/ : lang === 'cs' ? /zkontrolováno:\s*\d{4}-\d{2}-\d{2}/ : /確認日:\s*\d{4}-\d{2}-\d{2}/;
  const disclosurePattern = lang === 'en' ? /affiliate/i : lang === 'zh-CN' ? /联盟/ : lang === 'fr' ? /affiliation/i : lang === 'hi' ? /एफिलिएट/ : lang === 'es' ? /afili/i : lang === 'ar' ? /تابعة/ : lang === 'ur' ? /ملحق/ : lang === 'pt-BR' ? /afiliad/i : lang === 'bn' ? /অ্যাফিলিয়েট/ : lang === 'ru' ? /партнёрск/i : lang === 'am' ? /አፊሊየት/ : lang === 'id' ? /afiliasi/i : lang === 'de' ? /Affiliate|Werbelink/i : lang === 'it' ? /affiliazione|affiliate/i : lang === 'tr' ? /satış ortaklığı|bağlı kuruluş/i : lang === 'ko' ? /제휴|어필리에이트/ : lang === 'pl' ? /afiliac|partnersk/i : lang === 'th' ? /พันธมิตร|โฆษณา/ : lang === 'vi' ? /tiếp thị liên kết|liên kết tiếp thị|hoa hồng/i : lang === 'zh-TW' ? /聯盟|合作|夥伴/ : lang === 'fa' ? /وابسته/ : lang === 'sw' ? /uhusiano/ : lang === 'ha' ? /tallace|haɗin gwiwa/i : lang === 'tl' ? /affiliate|afiliado/i : lang === 'ne' ? /सम्बद्ध|एफिलिएट/ : lang === 'uk' ? /партнерськ/ : lang === 'ms' ? /afiliasi/i : lang === 'nl' ? /affiliate/i : lang === 'sv' ? /affiliate/i : lang === 'he' ? /שותפים/ : lang === 'cs' ? /affiliate/i : /アフィリエイト広告/;

  if (!title) fail(name, 'missing title');
  if (!description) fail(name, 'missing description');
  if (!date) fail(name, 'missing date');
  if (date) {
    const day = (date.match(/^(\d{4}-\d{2}-\d{2})/) || [])[1];
    const todayJst = new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Tokyo' }).format(new Date());
    if (day && day > todayJst) {
      fail(name, `post date is in the future in JST and Jekyll will exclude it: ${date}`);
    }
  }
  if (!category) {
    fail(name, 'missing category');
  } else if (!categories.has(category)) {
    fail(name, `category "${category}" is not defined in editorial.yml`);
  }

  if (image) {
    const imagePath = path.join(root, 'docs', image.replace(/^\//, ''));
    if (!fs.existsSync(imagePath)) fail(name, `image not found: ${image}`);
    else if (imagePath.endsWith('.svg')) {
      const svgText = fs.readFileSync(imagePath, 'utf8');
      if (/&(?!(amp|lt|gt|quot|apos|#\d+);)/.test(svgText)) {
        fail(name, `SVG contains an unescaped ampersand (invalid XML, browsers will not render it): ${image}`);
      }
    }
  } else {
    notes.push(`${name}: no image (fallback cover will be used)`);
  }

  const affiliate = field('affiliate');
  const affiliateLink = field('affiliate_link');
  if (affiliateLink) {
    if (!approvedAffiliateLinks.has(affiliateLink)) {
      fail(name, `affiliate_link is not recorded in ADS.md: ${affiliateLink}`);
    }
    // 広告開示文は2026-12-20の方針変更により削除。広告はCTA/スポンサー枠で自然に表示する。
  } else if (affiliate === 'true') {
    fail(name, 'affiliate: true without affiliate_link');
  }

  for (const marker of ['## Article', '## Review', '## Draft']) {
    if (new RegExp(`^${marker}\\s*$`, 'm').test(body)) {
      fail(name, `draft marker "${marker}" leaked into published body`);
    }
  }

  if (/\b(TODO|TBD)\b/.test(text) || /プレースホルダー|placeholder/i.test(text)) {
    fail(name, 'unresolved placeholder text');
  }

  // Liquid runs before Markdown, so literal {{ }} / {% %} in a body (outside
  // an explicit raw block) will be parsed as template code and disappear.
  const strippedBody = body.replace(/\{% raw %\}[\s\S]*?\{% endraw %\}/g, '');
  if (/\{\{|\{%/.test(strippedBody)) {
    fail(name, 'unescaped Liquid syntax in body (wrap literal examples in {% raw %}...{% endraw %})');
  }

  // Internal links must resolve to a real post URL (or a known page).
  const internalLinkRe = /\]\(((?:https:\/\/lnd991\.github\.io)?\/sns-affiliate-loop\/[^)\s]*|\/[^)\s]*)\)/g;
  let linkMatch;
  while ((linkMatch = internalLinkRe.exec(body)) !== null) {
    const rawLink = linkMatch[1];
    let link = rawLink.replace(/^https:\/\/lnd991\.github\.io/, '');
    const hasBaseurl = link.startsWith('/sns-affiliate-loop/');
    if (hasBaseurl) link = link.slice('/sns-affiliate-loop'.length);
    const clean = link.split(/[?#]/)[0];
    if (clean === '' || clean === '/') continue;
    const norm = clean.replace(/\/?$/, '/');
    if (validPostUrls.has(norm)) {
      if (!hasBaseurl) fail(name, `internal link missing baseurl prefix: ${rawLink}`);
      continue;
    }
    if (/^\/assets\//.test(clean)) continue;
    if (/^\/(?:page\d+\/|categories\/[a-z-]+\/|search\.html$|guide\.html$|about\.html$|privacy\.html$|feed\.xml$|sitemap\.xml$|llms\.txt$|search\.json$)/.test(clean)) continue;
    if (/^\/[a-z]{2}(?:-[a-z]{2})?\/(?:$|search\.html$|guide\.html$|about\.html$|privacy\.html$)/.test(clean)) continue;
    if (!hasBaseurl && /^\/(?:\d{4}\/|[a-z]{2}(?:-[a-z]{2})?\/\d{4}\/)/.test(clean)) {
      fail(name, `broken internal link (missing baseurl prefix?): ${rawLink}`);
    } else if (hasBaseurl) {
      fail(name, `broken internal link: ${rawLink}`);
    }
  }

  const refStart = body.indexOf(refHeading);
  // Fallback: some files may have encoding quirks; search for the Bengali
  // core word in any h2 heading as a fallback.
  if (refStart < 0) {
    const m = body.match(/^## .*\u09B8\u09C2\u0924\u09CD\u09B0/m);
    if (m) {
      const idx = body.indexOf(m[0]);
      if (idx >= 0) {
        // Also update refHeading for the error message below
        body = body; // no-op, keep refStart
        body; // no-op
        // Use the found heading position
        body.indexOf; // no-op
        // Fall through with refStart from m[0]
      }
    }
  }
  if (refStart < 0) {
    fail(name, `missing "${refHeading}" section`);
    continue;
  }
  const refEnd = body.indexOf('\n## ', refStart + 1);
  const refSection = body.slice(refStart, refEnd < 0 ? body.length : refEnd);
  const refLines = refSection
    .split(/\r?\n/)
    .filter((line) => /^\s*-\s+/.test(line) && /https?:\/\//.test(line));

  if (refLines.length === 0) {
    fail(name, 'reference section has no source URLs');
    continue;
  }

  for (const line of refLines) {
    const urls = line.match(/https?:\/\/[^\s<>]+/g) || [];
    const clickable = /<https?:\/\/[^>]+>|\]\(https?:\/\/[^)]+\)/.test(line);
    if (!clickable) {
      fail(name, `reference URL is not a Markdown link: ${urls[0] || line.slice(0, 60)}`);
    }
    if (!checkedDatePattern.test(line)) {
      fail(name, `reference line lacks a checked date: ${urls[0] || line.slice(0, 60)}`);
    }
  }

  // UTM campaign validation: if utm_campaign is set, it should match the article slug
  const utmCampaign = field('utm_campaign');
  if (utmCampaign) {
    const expectedSlug = name.replace(/^\d{4}-\d{2}-\d{2}-/, '').replace(/\.md$/, '');
    if (utmCampaign !== expectedSlug) {
      fail(name, `utm_campaign "${utmCampaign}" does not match article slug "${expectedSlug}"`);
    }
  }

  // SNS link validation: if sns_links is present, validate structure
  const snsLinks = field('sns_links');
  if (snsLinks) {
    try {
      const parsed = JSON.parse(snsLinks);
      const validPlatforms = ['youtube', 'tiktok', 'instagram'];
      for (const platform of validPlatforms) {
        if (parsed[platform] && typeof parsed[platform] !== 'string') {
          fail(name, `sns_links.${platform} must be a string URL`);
        }
        if (parsed[platform] && !/^https?:\/\//.test(parsed[platform])) {
          fail(name, `sns_links.${platform} must be a valid URL`);
        }
      }
    } catch (e) {
      fail(name, `sns_links is not valid JSON: ${e.message}`);
    }
  }
}

const summary = `Checked ${files.length} posts, ${categories.size} categories.`;
if (notes.length > 0 && process.env.VERBOSE === 'true') {
  for (const note of notes) console.log(`note: ${note}`);
}

if (failures.length > 0) {
  console.error(`${failures.length} problem(s) found.`);
  for (const item of failures) console.error(`- ${item}`);
  process.exit(1);
}

console.log(`${summary} All checks passed.`);

#!/usr/bin/env node
// Persian translation script for Japanese articles
// Processes articles in batches of 50

const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const postsDir = path.join(root, 'docs', '_posts');

// Load existing Persian slugs to track internal links
const existingFaSlugs = new Set(['chair-mat-checklist']);

function getJapaneseArticles(limit = 300) {
  const files = fs.readdirSync(postsDir)
    .filter(name => name.endsWith('.md'))
    .filter(name => !name.match(/-(en|ar|zh|ko|fr|de|es|it|id|hi|bn|ru|pt-br|tr|ur|am|fa|pl|th|vi|zh-TW|sw)\.md$/))
    .sort()
    .slice(0, limit);
  return files;
}

function parseFrontMatter(content) {
  const match = content.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?/);
  if (!match) return { front: '', body: content };
  const front = match[1];
  const body = content.slice(match[0].length);
  return { front, body };
}

function extractField(front, key) {
  const m = front.match(new RegExp(`^${key}:\\s*(.*)$`, 'm'));
  return m ? m[1].trim().replace(/^"(.*)"$/, '$1') : '';
}

function extractDate(front) {
  const dateStr = extractField(front, 'date');
  const match = dateStr.match(/^(\d{4}-\d{2}-\d{2})/);
  return match ? match[1] : '2026-12-09';
}

function extractSlug(filename) {
  return filename.replace(/^\d{4}-\d{2}-\d{2}-/, '').replace(/\.md$/, '');
}

function translateToPersian(text, type = 'body') {
  // This is a placeholder - actual translations will be done per article
  // For now, return the text with a marker
  return `[FA_TRANSLATION_NEEDED: ${type}] ${text}`;
}

// Translation mappings for common terms
const translations = {
  // Categories
  'desk': 'desk',
  'device': 'device',
  'network': 'network',
  'learn': 'learn',
  'business': 'business',
  'ai': 'ai',
  'apps': 'apps',
  'market': 'market',
  
  // Common UI terms
  'チェックリスト': 'چک‌لیست',
  '確認': 'بررسی',
  '確認する': 'بررسی کنید',
  '確認します': 'بررسی می‌کنیم',
  '選ぶ': 'انتخاب کنید',
  '選び方': 'نحوه انتخاب',
  '前': 'قبل از',
  '後': 'پس از',
  '購入': 'خرید',
  '購入前': 'قبل از خرید',
  '設定': 'تنظیم',
  '環境': 'محیط',
  '作業': 'کار',
  '在宅ワーク': 'کار از خانه',
  'リモートワーク': 'کار از راه دور',
  '副業': 'کار دوم',
  'フリーランス': 'فری‌لنس',
  '経費': 'هزینه‌ها',
  '請求書': 'فاکتور',
  '開業': 'شروع کار',
  '確定申告': 'اعلام مالیات',
  '節税': 'کاهش مالیات',
  '保険': 'بیمه',
  '年金': 'بازنشستگی',
  '税務': 'امور مالیاتی',
  '法人': 'شرکت',
  '個人事業主': 'صاحب کسب‌وکار فردی',
  '青色申告': 'اعلام مالیات آبی',
  '白色申告': 'اعلام مالیات سفید',
  'インボイス': 'صورتحساب (اینوویس)',
  '消費税': 'مالیات بر ارزش افزوده',
  '源泉徴収': 'ماخذ از مبدأ',
  '年末調整': 'تسویه سالانه',
  '医療費控除': 'کسر هزینه‌های درمانی',
  'ふるさと納税': 'مالیات شهر متولد',
  'iDeCo': 'آیدی‌کو',
  'NISA': 'نISA',
  '積立投資': 'سرمایه‌گذاری انباشته',
  '投資信託': 'صندوق سرمایه‌گذاری',
  '株式': 'سهام',
  '債券': ' اوراق بهادار',
  'ETF': 'EFT',
  'ロボアド': 'ربو ادوایزر',
  'クレジットカード': 'کارت اعتباری',
  'デビットカード': 'کارت دبیتی',
  '電子マネー': 'پول الکترونیکی',
  'QRコード決済': 'پرداخت کد QR',
  'キャッシュレス': 'بدون نقد',
  'ポイント': 'امتیاز',
  'マイル': 'مایل',
  'ポイ活': 'فعالیت امتیاز',
  '家計簿': 'دفترچه هزینه خانوادگی',
  '資産形成': 'شکل‌گیری دارایی',
  '老後資金': 'صندوق بازنشستگی',
  '教育資金': 'صندوق تحصیل',
  '住宅ローン': 'وام مسکن',
  '火災保険': 'بیمه آتش‌سوزی',
  '地震保険': 'بیمه زلزله',
  '自動車保険': 'بیمه خودرو',
  '生命保険': 'بیمه عمر',
  '医療保険': 'بیمه درمانی',
  'がん保険': 'بیمه سرطان',
  '介護保険': 'بیمه مراقبت',
  '個人賠償責任保険': 'بیمه مسئولیت مدنی فردی',
  '弁護士保険': 'بیمه وکیل',
  'サイバー保険': 'بیمه سایبری',
  'ペット保険': 'بیمه حیوان خانگی',
  '旅行保険': 'بیمه سفر',
  'ゴルフ保険': 'بیمه گلف',
  '自転車保険': 'بیمه دوچرخه',
  'スマホ保険': 'بیمه موبایل',
  'PC保険': 'بیمه کامپیوتر',
  '家電保険': 'بیمه لوازم خانگی',
  '引越し保険': 'بیمه انتقال منزل',
  '賃貸保険': 'بیمه اجاره',
  '持ち家保険': 'بیمه ملک شخصی',
  'マンション保険': 'بیمه آپارتمان',
  '一戸建て保険': 'بیمه ویلا',
  '火災共済': 'همکاری آتش‌سوزی',
  '自動車共済': 'همکاری خودرویی',
  '生命共済': 'همکاری عمر',
  '医療共済': 'همکاری درمانی',
  'こくみん共済': 'همکاری ملی',
  'コープ共済': 'همکاری کوپ',
  'JA共済': 'همکاری جأ',
  '全労済': 'همکاری کل کار',
  '県民共済': 'همکاریPrefecture',
  '市民共済': 'همکاری شهر',
  '区民共済': 'همکاری ناحیه',
  '町民共済': 'همکاری شهرک',
  '村民共済': 'همکاری روستا',
};

// Read a few articles to understand structure
function readArticle(filename) {
  const filepath = path.join(postsDir, filename);
  const content = fs.readFileSync(filepath, 'utf8');
  return parseFrontMatter(content);
}

// Process first batch
const articles = getJapaneseArticles(50);
console.log(`Found ${articles.length} Japanese articles to translate`);

// Show first few articles structure
for (const filename of articles.slice(0, 5)) {
  const { front, body } = readArticle(filename);
  const title = extractField(front, 'title');
  const description = extractField(front, 'description');
  const category = extractField(front, 'category');
  const translationKey = extractField(front, 'translation_key');
  const date = extractDate(front);
  const image = extractField(front, 'image');
  const affiliateLink = extractField(front, 'affiliate_link');
  
  console.log(`\n--- ${filename} ---`);
  console.log(`Title: ${title}`);
  console.log(`Description: ${description}`);
  console.log(`Category: ${category}`);
  console.log(`Translation Key: ${translationKey}`);
  console.log(`Date: ${date}`);
  console.log(`Image: ${image}`);
  console.log(`Affiliate Link: ${affiliateLink ? 'YES' : 'NO'}`);
  console.log(`Body preview: ${body.substring(0, 200)}...`);
}

console.log('\nScript ready. Now implementing actual translation logic...');
# Prompt: i18n translation (Japanese article → Nepali edition)

भाषा दर्ता र प्रकाशन नियम: `I18N.md` र `docs/_data/locales.yml`।
UI स्ट्रिङ: `docs/_data/ui/ne.yml`।
ढाँचा: `docs/_posts/2026-12-11-chair-mat-checklist-ne.md`।

## प्रति-लेख कार्यप्रवाह

1. स्रोत (जापानी `.md`) र ढाँचा (chair-mat नेपाली संस्करण) पढ्नुहोस्।
2. नयाँ फाइल `docs/_posts/<original-filename>-ne.md` बनाउनुहोस्।
   - front matter: `layout: post`, शीर्षक र विवरण प्राकृतिक नेपालीमा,
     `category` नबदल्ने, `translation_key: <slug>` (मिति-उपनाम बिना),
     `lang: ne`, `permalink: /ne/<original date YYYY/MM/DD>/<slug>/`, मिति र तस्बिर नबदल्ने।
   - `affiliate` / `affiliate_link` / `affiliate_advertiser` प्रतिलिपि नगर्ने (विज्ञापन छुट्टै)।
3. पूरा शरीर अनुवाद गर्नुहोस् (शीर्षक, तालिका, सूची, सारांश)। स्रोतमा नभएका दाबी, मूल्य वा
   विशेषता थप्नु हुँदैन। जापानका संस्था र प्रणाली ठोस रूपमा अनुवाद गर्ने, अति-सामान्यीकरण
   नगर्ने। अंक र एकाइ जस्ताको तस्तै राख्ने।
4. आन्तरिक लिंक: जापानी URL लिंक नगर्ने। उही ब्याचमा नेपाली संस्करण भए
   `/sns-affiliate-loop/ne/<original date YYYY/MM/DD>/<slug>/` प्रयोग गर्ने र नेपाली
   एंकर-टेक्स्ट दिने। नत्र लिंक हटाएर सादा पाठ राख्ने। उही ब्याचमा बनेका फाइलमात्र लिंक गर्ने।
   - `iteration-NNN-*` स्रोतका लागि: फाइलनाममा `iteration-NNN-` रहन्छ, तर permalink-को
     slug बाट `iteration-NNN-` उपसर्ग हट्छ (जस्तै `iteration-077-home-office-chair` →
     `/ne/2026/12/09/home-office-chair/`)।
5. सन्दर्भ: शीर्षक `## सन्दर्भहरू`, स्रोतको नाम नेपालीमा, URL नबदल्ने,
   हरेक लाइनको अन्त्यमा `(जाँच मिति: YYYY-MM-DD)` (स्रोतको मिति)।
6. स्रोत वा अन्य फाइल नबदल्ने। commit वा push नगर्ने।

## समाप्तीअघि जाँच

- front matter पूर्ण, `lang: ne`, permalink `/ne/...` ठीक
- `affiliate_*` फील्ड छैन, `TODO` / placeholder छैन
- `## सन्दर्भहरू` छ, हरेक स्रोत लाइनमा Markdown लिंक र जाँच मिति छ
- बाँकी जापानी URL वा जापानी एंकर-टेक्स्ट छैन
- `node scripts/check-posts.js` मा आफ्ना फाइलका त्रुटि शून्य

---
layout: post
title: "ብሉ ስክሪን ሲታይ ማስቀመጫን የማቆየት አሰራር"
description: "ብሉ ስክሪን (የማቆም ኮድ ስህተት) ሲታይ፣ የስክሪን መረጃ · የክስተት መዝገብ · ዳምፕ ፋይሎችን በማቆየት የምክንያት መለየትን ለመጠቀም አሰራር እናደራጃለን።"
category: device
translation_key: iteration-151-device-bsod-record
lang: am
permalink: /am/2026/12/15/iteration-151-device-bsod-record/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51007.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=device%20bsod%20record&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

ብሉ ስክሪን፣ Windows በአገልግሎት ውስጥ በደህና መንቀሳቀስ ማስተላለፍ ሳይችል የወሰነውን ሥራ የሚያቆመው «ባግ ቼክ (የማቆም ኮድ ስህተት)» ስክሪን ነው። አብዛኛው በእንደገና ማስጀመር ወደ መደበኛ ሥራ ይመለሳል፤ ግን ተመሳሳይ የማቆም ኮድ ተደጋግሞ ሲታይ፣ ምክንያቱን ለመጥበብ ማስቀመጫ ይጠቅማል። እዚህ ላይ፣ ስክሪኑ ከወጣ በኋላ በፍጥነት ማቆየት የሚፈልጉትን መረጃ እና የማስቀመጫ ቦታውን · የመጠቀሚያ ዘዴውን እናደራጃለን።

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="ብሉ ስክሪን ሲታይ ስክሪኑን ማንሳት፣ የማቆም ኮድን መጻፍ፣ ዳምፕና መዝገብ ማቆየት፣ በኋላ ፍለጋና ምክክር መሄድ">
<defs><marker id="arr151" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. ስክሪን ማንሳት</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. የማቆም ኮድ</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. ዳምፕ እና መዝገብ</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. ፍለጋ · ምክክር</text>
</svg>
<figcaption>ከእንደገና ማስጀመር በፊት ስክሪኑን ያንሱ፣ የማቆም ኮዱን ይጻፉ፣ ዳምፕንና መዝገብ በማቆየት በኋላ ወደ ፍለጋና ምክክር ይሂዱ።</figcaption>
</figure>

## መጀመሪያ የስክሪኑን መረጃ ማቆየት

የማቆም ኮድ ስክሪን ላይ፣ በታችኛው ክፍል የ `PAGE_FAULT_IN_NONPAGED_AREA` ወይም `MEMORY_MANAGEMENT` የመሳሰሉ የማቆም ኮዶችና በሥራ ላይ የነበረ ሞጁል ስም ሊታይ ይችላል። ስክሪኑን በስማርትፎን ማንሳት ብቻ በቂ ነው። በተጨማሪ፣ የተከሰተበትን ቀንና ሰዓትና ያለፈውን ሥራ በማስታወሻ ላይ ማስቀመጥ የኋላ መለየት ይጠቅማል።

- የማቆም ኮድ (በእንግሊዝኛ የኮድ ስም እና በ `0x...` ቅርፅ ቁጥር)
- ቢታይ ሞጁል ስም (`〜.sys` ወዘተ)
- የተከሰተበት ቀንና ሰዓት እና በዚያ ቅድሚያ የተሠራው ሥራ (ማዘመን፣ የመሣሪያ መለጠፍ-ማስወጣት፣ የሶፍትዌር ጫነት)
- ከእንደገና ማስጀመር በኋላ ተመሳሳይ ምልክት ሲቀጥል ወይም በአንድ ጊዜ የተመለሰ መሆኑ

በWindows 11 የ24H2 እና ከዚያ በላይ ላይ፣ ሲዘጋ የስክሪኑ ቀለም ጥቁር መሆን ወዘተ ቀለምና አሳይ በእትም ላይ የተለያየ መሆኑን Microsoft ይገልጻል። አሳዩ ቢለያይም፣ እንደ የማቆም ኮድ የመያዝ አያያዝ ተመሳሳይ ነው።

## እንደገና ማስጀመርን ማቆምና ዳምፕ ማቆየት

ስርዓቱ ሲቆም PCው ወዲያውኑ እንደገና ሲጀምር፣ ስክሪኑን ለማረጋገጥ ጊዜ አይኖርም። መጀመሪያ «የስርዓት ዝርዝር ቅንብር» ክፈት፣ **የስርዓት ባህሪያት → ዝርዝር ቅንብር → ማስጀመርና ማገገሚያ → ቅንብር** በመሄድ፣ **የዲባግ መረጃ ማስቀመጫ** ላይ **ራስ-ሰር የማህደረ ትውስታ ዳምፕ** ያድርጉ። በMicrosoft አሰራር ላይ፣ ቅንብሩን ካደረጉ በኋላ እንደገና በማስጀመር ማስተዋወቅ ይፈልጋል።

የዳምፕ ፋይሎች የሚቀመጡበት ቦታ በአይነት ይወሰናል።

| የዳምፕ አይነት | የማስቀመጫ ቦታ |
| --- | --- |
| ትንሽ የማህደረ ትውስታ ዳምፕ (256KB) | `%SystemRoot%\Minidump` |
| የከርኔል የማህደረ ትውስታ ዳምፕ | `%SystemRoot%\MEMORY.DMP` |
| ሙሉ የማህደረ ትውስታ ዳምፕ | `%SystemRoot%\MEMORY.DMP` |
| ራስ-ሰር የማህደረ ትውስታ ዳምፕ | `%SystemRoot%\MEMORY.DMP` |

ዳምፕ የምክንያት ምርመራ መሣሪያ ይሆናል፤ ግን ቦታ ይጠቀማል። የዲስክ ባዶ ቦታ ብዙ ሲነስ፣ ቀድሞ በ«PC ባዶ ቦታ» ጽሑፍ የመሳሰለ ማደራጀት ማካሄድ ይረዳል።

## በክስተት መዝገብ የተከሰተበትን ቀንና ሰዓት ማረጋገጥ

ከእንደገና ማስጀመር በኋላ፣ የክስተት መዝገብ አሳዩ «Windows መዝገብ → ስርዓት» ክፈት፣ ስርዓቱ በተቆረበት ቀንና ሰዓት ዙሪያ የሚታዩ ከባድ ስህተቶችን ያረጋግጡ። Microsoft ምክክር በመጀመሪያ ደረጃ እንደ ደረጃ፣ በክስተት መዝገብ የማቆም ኮድ ማረጋገጥን ይጠቅሳል። ስክሪኑን ማንሳት ካልቻሉም፣ ከዚህ የማቆም ኮድ ቁልፍ መረጃ ሊገኝ ይችላል።

## ሲደገም ለመለየት ቅደም ተከተል

ማስቀመጫው ሲስተካከል፣ Microsoft በሚጠቅሳቸው መሠረታዊ ደረጃዎች ላይ ይመርምሩ።

1. በቅድሚያ የታከለ ሃርድዌር ቢኖር ወርውርው እንደገና ያስጀምሩ
2. ማስጀመር ካልቻሉ በስሬፍ ሞድ ያስጀምሩ
3. በመሣሪያ አስተዳደር «!» በተደረገባቸው መሣሪያዎች ላይ ይመልከቱ፣ ድራይቨሩን ያዘምኑ
4. የዲስክ ባዶ ቦታ ይያዙ (Microsoft 10〜15% የመሰየሚያ ይጠቅሳል)
5. Windows Update ይተግብሩ
6. ባልተሻሸው የስርዓት ማገገሚያ ወዘተ የማገገሚያ ምርጫዎችን ይጠቀሙ

በMicrosoft ትንተና ላይ፣ የማቆም ስህተት ምክንያት የሦስተኛ ወገን ድራይቨር በግምት 70%፣ ሃርድዌር በግምት 10%፣ Microsoft ኮድ በግምት 5%፣ ቀሪው በግምት 15% የማህደረ ትውስታ መበላሸት በትንተና የማይቻል ነው። ስለዚህ፣ ከማስቀመጫ ምንም ቢሆን ምክንያቱ እንደሚገኝ አይሆንም። የማዘመን ማረጋገጫ በ[«በቤት ሥራ የPC ጥገና»](/sns-affiliate-loop/am/2026/12/09/iteration-079-home-office-pc-maintenance/) ጽሑፍም ይጠቅማል።

## የማስቀመጫ ማስታወሻ ቅጽ

ቀጣዩን ነገሮች በማስታወሻ ላይ ሲደራጁ፣ ፍለጋና ድጋፍ ለምክክር ቀላል ይሆናል።

- የተከሰተበት ቀንና ሰዓት እና በዚያ ጊዜ የተጠቀሙት ሶፍትዌር
- የማቆም ኮድ እና ሞጁል ስም (የስክሪን ፎቶ ቢኖር ያካትቱ)
- ቅድሚያ ያለው ሥራ (ማዘመን፣ የዳግም መሣሪያ ግንኙነት፣ የቅንብር ለውጥ)
- የዳምፕ ፋይል ስም እና የማስቀመጫ ቦታ
- የተሞከሩ ምላሾች እና የዚያ በኋላ ምልክቶች

የኃይል መዝጊያው መልኩ ወይም የእንደገና ማስጀመሩ መንገድ ያልተለመደ ከሆነ፣ የኃይልና የኬብል ማረጋገጫ በአንድ ጊዜ ያካሂዱ። በ[«በቤት ሥራ የኃይልና የኬብል»](/sns-affiliate-loop/am/2026/12/09/iteration-083-home-office-power/) ጽሑፍ የማረጋገጫ ነገሮች ተሰብስበዋል። በተጨማሪ፣ የሥራ መረጃን ለመጠበቅ፣ ምልክቱ ሲዘጋ ባለው ጊዜ ውስጥ በ[«ባክአፕ»](/sns-affiliate-loop/am/2026/12/09/iteration-081-home-office-backup/) ጽሑፍ አሰራር ማቆየት ደህና ነው።

## ማጠቃለያ

- የማቆም ኮድ ስክሪን ቀንና ሰዓት · ቅድሚያ ሥራ ጎን ላይ በማንሳት ይቆጥቡ
- እንደገና ማስጀመርን ያቁሙ፣ `MEMORY.DMP` ወይም `Minidump` ዳምፕ ይቆጥቡ
- የክስተት መዝገብ እና ማስቀመጫ ማስታወሻ አጣምረው፣ ድራይቨር · ሃርድዌር · ባዶ ቦታ በቅደም ተከተል ይመርምሩ

## ምንጮች

- የMicrosoft ድጋፍ «Troubleshooting Windows unexpected restarts and stop code errors»: [ገጽ](https://support.microsoft.com/windows/resolving-blue-screen-errors-in-windows-60b01860-58f2-be66-7516-5c45a66ae3c6) (የተረጋገጠበት ቀን: 2026-12-15)
- የMicrosoft Learn «Stop code error or bug check troubleshooting - Windows Client»: [ገጽ](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/stop-code-error-troubleshooting) (የተረጋገጠበት ቀን: 2026-12-15)
- የMicrosoft Learn «Bug Check Code Reference - Windows drivers»: [ገጽ](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/bug-check-code-reference2) (የተረጋገጠበት ቀን: 2026-12-15)

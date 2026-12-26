---
layout: post
title: "नाम-समाधान चल्दैन बेलाको छुट्याउने क्रम — DNS बाट क्रमशः जाँच्ने"
description: "नाम-समाधान चल्दैन बेला, IP ठेगानाबाट जडान हुन्छ कि, DNS क्यास, DNS सर्भरको सेटिङ, राउटर-पक्षको क्रममा छुट्याउने क्रम यहाँ सङ्गठित गरिएको छ।"
category: network
translation_key: dns-not-resolving
lang: ne
permalink: /ne/2026/12/15/dns-not-resolving/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52012.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

«सर्भर भेटिएन» भनी देखिने हुँदै पनि, Wi-Fi आफै जडान भएको हुन सक्छ। यस बेला शङ्का गर्ने कुरा नाम-समाधानको जिम्मा लिने DNS हो। IP ठेगानाबाट जडान हुन्छ कि हुँदैन भन्नेबाट छुट्याएमा, कारणको स्थान देखिन्छ।

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="नाम-समाधान चल्दैन बेला IP-जडान, क्यास, DNS सेटिङ, राउटरको क्रममा जाँच्ने">
<defs><marker id="arr52012" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. IP बाट जडान-जाँच</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. क्यास</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. DNS सेटिङ</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. राउटर-पक्ष</text>
</svg>
<figcaption>नामबाट खोल्न नमिल्दा, नम्बरकै अवस्थामा खोल्न मिल्छ कि भन्नेबाट, DNS को समस्या हो कि भन्ने बुझिन्छ।</figcaption>
</figure>

## IP ठेगानाबाट जडान हुन्छ कि जाँच्ने

पहिले, नाम होइन IP ठेगानाको नम्बरबाट सामुपक्षमा पुग्छ कि हेर्नुहोस्। Windows मा कमाण्ड-प्रम्प्टबाट `ping` प्रयोग गरी, पूर्वनिर्धारित गेटवे वा DNS सर्भरमा जवाफ आउँछ कि जाँच्नुहोस्। `ipconfig` बाट अहिलेको IP ठेगाना र DNS सर्भर पुष्टि गर्नु सुरुवात-बिन्दु हो। नम्बरबाट जडान हुँदै नामबाट खोल्न नमिले, लाइन वा Wi-Fi होइन, नाम-समाधान-पक्षको समस्या हो।

## DNS क्यास मेट्ने

पुरानो समाधान-नतिजा क्यासमा बाँकी भएमा, सामुपक्षको ठेगाना फेरिएको ठीकपछि जस्ता अवस्थामा नाम-समाधान असफल हुन सक्छ। Windows मा `ipconfig /flushdns` बाट DNS क्लाइन्ट-क्यास मेट्न मिल्छ। Microsoft Learn को `ipconfig` व्याख्यामा पनि यो विकल्प उल्लेख छ। मेटेपछि फेरि एक पटक ब्राउजरबाट खोल्नुहोस्।

## नामबाट खोजेर हेर्ने

`nslookup` प्रयोग गरेमा, तोकिएको नामका लागि DNS सर्भरले के फर्काउँछ जाँच्न मिल्छ। Microsoft Learn को `nslookup` व्याख्यामा, DNS सर्भरमा सोध्ने तरिका व्याख्या गरिएको छ। नाम खोज्न नमिल्ने, समय-सीमा नाघ्ने, जस्ता नतिजा फर्किए, DNS सर्भर-पक्षको सेटिङ वा जवाफको समस्या शङ्का गर्नुहोस्। Google Public DNS को समस्या-समाधानमा पनि, DNS मा सोधिएको कुरा पुगेको छ कि जाँच्ने क्रम जानकारी दिइएको छ।

## DNS सर्भरको सेटिङ र राउटर-पक्ष हेर्ने

IP ठेगाना प्राप्ति स्वतः-सेटिङ भएको अवस्थामा, DNS सर्भर पनि राउटरबाट दिइने सामान्य हुन्छ। PC-पक्षमा हातले DNS सेटिङ हालेको भएमा, एक छिन स्वतः-सेटिङमा फर्काएर प्रयास गर्नुहोस्। कुनै यन्त्रमा पनि नाम-समाधान नचले, राउटर-पक्षको DNS सेटिङ वा, राउटर पुनःसुरु गर्दा समाधान हुन सक्छ। सेटिङ फेरेको ठीकपछिदेखि नराम्रो भएको भएमा, त्यो फेरबदल फर्काउने कुरा प्राथमिकता दिनुहोस्।

## चासो पर्ने कुराबाट छुट्याउने

| चासो पर्ने कुरा | शङ्का गर्ने ठाउँ | जाँच्ने कुरा |
| --- | --- | --- |
| नामबाट मात्र खोल्न मिल्दैन | DNS क्यास·सेटिङ | `ipconfig /flushdns`, स्वतः-सेटिङमा फर्काउने |
| IP बाट पनि पुग्दैन | लाइन·Wi-Fi | `ping` बाट गेटवेमा जवाफ |
| ठीक साइट मात्र खोल्न मिल्दैन | सामुपक्षको नाम-समाधान | `nslookup` बाट खोज्न मिल्छ कि |
| सबै यन्त्रमा खोल्न मिल्दैन | राउटर-पक्ष | DNS सेटिङ र पुनःसुरु |

## सारांश

- नामबाट खोल्न नमिल्दा, पहिले IP ठेगानाबाट पुग्छ कि जाँच्ने
- `ipconfig` बाट अहिलेको सेटिङ हेरी, क्यास `/flushdns` बाट मेट्ने
- `nslookup` बाट DNS सर्भरको जवाफ पुष्टि गर्ने
- सबै यन्त्रमा हुने भएमा, राउटर-पक्षको सेटिङ र पुनःसुरु जाँच्ने

लाइन आफैको जाँच [घरको इन्टरनेट लाइन छान्ने तरिका](/sns-affiliate-loop/ne/2026/12/09/home-internet-line/)सम्बन्धी लेख, घर समग्रको नेटवर्क-वातावरण [घरबाट काम गर्दाको होम-अफिस नेटवर्क](/sns-affiliate-loop/ne/2026/12/09/home-office-network/)सम्बन्धी लेख पनि सन्दर्भ हुन्छ।

साथै पढ्नुहोस्: VPN मा जडान नहुने बेलाको जाँच — लाइन·लगइन-सूचना·एप-सेटिङ·कम्पनी-भित्रको सम्पर्कको क्रममा छुट्याउने, LAN केबलको बत्ती बल्दैन बेलाको जाँच — घुसार्ने·पोर्ट·केबल·सेटिङको क्रममा हेर्ने, रिमोट-डेस्कटपको ढिलाइ छुट्याउने — लाइन·सामुपक्ष PC·देखाउने भार·समयको क्रममा हेर्ने, IPv6 बाट जडान नहुने बेला — लाइन·राउटर·यन्त्र छुट्याउने, [5GHz को SSID देखिँदैन बेला — यन्त्र र राउटर दुवै जाँच्ने](/sns-affiliate-loop/ne/2026/12/15/wifi-5ghz-invisible/)

## सन्दर्भहरू

- Microsoft Learn "ipconfig": [पृष्ठ](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (जाँच मिति: 2026-12-15)
- Microsoft Learn "nslookup": [पृष्ठ](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) (जाँच मिति: 2026-12-15)
- Google for Developers "Troubleshooting | Public DNS": [पृष्ठ](https://developers.google.com/speed/public-dns/docs/troubleshooting) (जाँच मिति: 2026-12-15)

---
layout: post
title: "नाम हल न हो तब का अलग-करना — DNS से क्रम में जाँचें"
description: "नाम हल न होने पर, IP पते से जुड़ता है या नहीं, DNS कैश, DNS सर्वर की सेटिंग, राउटर की तरफ़ के क्रम में समस्या अलग करने की प्रक्रिया व्यवस्थित करता है।"
category: network
translation_key: dns-not-resolving
lang: hi
permalink: /hi/2026/12/15/dns-not-resolving/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52012.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

'सर्वर नहीं मिला' दिखते हुए भी, Wi-Fi ख़ुद जुड़ा होता है — ऐसा हो सकता है। इस समय संदेह में लेने वाली चीज़, नाम हल करने का काम करने वाला DNS है। IP पते से जुड़ता है या नहीं देखकर समस्या अलग करें, तो कारण की जगह दिखने लगती है। 

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="नाम हल न होने पर IP कनेक्शन, कैश, DNS सेटिंग, राउटर के क्रम में जाँचें">
<defs><marker id="arr52012" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. IP से जाँच</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. कैश</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. DNS सेटिंग</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. राउटर की तरफ़</text>
</svg>
<figcaption>नाम से न खुले तब, अंकों की स्थिति में खुलता है या नहीं देखकर, DNS की समस्या है या नहीं समझ आता है।</figcaption>
</figure>

## IP पते से जुड़ता है या नहीं पुष्टि करें

सबसे पहले, नाम नहीं बल्कि IP पते के अंकों से सामने वाली जगह तक पहुँचता है या नहीं देखें। Windows में कमांड प्रॉम्प्ट से `ping` उपयोग करके, डिफ़ॉल्ट गेटवे या DNS सर्वर से प्रतिक्रिया आती है या नहीं पुष्टि करें। `ipconfig` से वर्तमान IP पता और DNS सर्वर देखना, शुरुआती बिंदु है। अंकों से जुड़ता हो फिर भी नाम से न खुले, तो लाइन या Wi-Fi नहीं, नाम हल करने की तरफ़ की समस्या है।

## DNS कैश मिटाएँ

पुराना हल-परिणाम कैश में बचा हो, तो सामने वाली जगह का पता बदलने के ठीक बाद आदि में नाम हल असफल हो सकता है। Windows में `ipconfig /flushdns` से DNS क्लाइंट कैश मिटा सकते हैं। Microsoft Learn की `ipconfig` व्याख्या में भी, यह विकल्प दर्ज है। मिटाने के बाद एक बार फिर ब्राउज़र से दोबारा खोलें।

## नाम से खोजकर देखें

`nslookup` उपयोग करें, तो बताए गए नाम के लिए DNS सर्वर क्या लौटाता है, पुष्टि कर सकते हैं। Microsoft Learn की `nslookup` व्याख्या में, DNS सर्वर से पूछताछ करने का तरीका समझाया गया है। नाम न खोजा जा सके, टाइमआउट हो जाए, जैसा परिणाम लौटे, तो DNS सर्वर की तरफ़ की सेटिंग या प्रतिक्रिया की समस्या को संदेह में लें। Google Public DNS के ट्रबलशूटिंग में भी, DNS की पूछताछ पहुँचती है या नहीं पुष्टि करने की प्रक्रिया मार्गदर्शित है।

## DNS सर्वर की सेटिंग और राउटर की तरफ़ देखें

IP पता प्राप्ति स्वतः सेटिंग हो, तो DNS सर्वर भी राउटर से दिया जाना सामान्य है। PC की तरफ़ मैनुअल DNS सेटिंग डाली हो, तो अस्थायी रूप से स्वतः सेटिंग पर वापस लाकर आज़माएँ। किसी भी उपकरण से नाम हल न हो, तो राउटर की तरफ़ की DNS सेटिंग या, राउटर पुनः आरंभ से हल हो सकता है। सेटिंग बदलने के ठीक बाद से बिगड़ना हो, तो उस बदलाव को वापस लाना प्राथमिकता रखें।

## लक्षण से अलग करें

| लक्षण | संदेह की जगह | जाँचने की बात |
| --- | --- | --- |
| केवल नाम से न खुले | DNS कैश/सेटिंग | `ipconfig /flushdns`, स्वतः सेटिंग पर वापसी |
| IP से भी न पहुँचे | लाइन/Wi-Fi | `ping` से गेटवे की प्रतिक्रिया |
| केवल कोई विशेष साइट न खुले | सामने वाली जगह का नाम हल | `nslookup` से खोजा जाता है या नहीं |
| सभी उपकरणों से न खुले | राउटर की तरफ़ | DNS सेटिंग और पुनः आरंभ |

## सारांश

- नाम से न खुले तब, पहले IP पते से पहुँचता है या नहीं पुष्टि करें
- `ipconfig` से वर्तमान सेटिंग देखें, कैश `/flushdns` से मिटाएँ
- `nslookup` से DNS सर्वर की प्रतिक्रिया पुष्टि करें
- सभी उपकरणों में हो, तो राउटर की तरफ़ की सेटिंग और पुनः आरंभ जाँचें

लाइन ख़ुद की जाँच '[घर के इंटरनेट लाइन की चुनाई](/sns-affiliate-loop/hi/2026/12/09/iteration-068-home-internet-line/)' में, और घर का पूरा नेटवर्क वातावरण '[वर्क फ़्रॉम होम का होम ऑफ़िस नेटवर्क](/sns-affiliate-loop/hi/2026/12/09/iteration-139-home-office-network/)' में संकलित है।

इसके अतिरिक्त पढ़ें: VPN से जुड़ न सके तब की जाँच — लाइन, लॉगिन जानकारी, ऐप सेटिंग, कंपनी अंदरूनी संपर्क के क्रम से अलग करें, LAN केबल का लैंप न जले तब की जाँच — लगाना, पोर्ट, केबल, सेटिंग के क्रम में देखें, रिमोट डेस्कटॉप की देरी का अलग-करना — लाइन, सामने वाले PC, दिखावे का भार, समय के क्रम में देखें, IPv6 से जुड़ न सके तब — लाइन, राउटर, उपकरण अलग करें, [5GHz का SSID न दिखे तब — उपकरण और राउटर दोनों जाँचें](/sns-affiliate-loop/hi/2026/12/15/wifi-5ghz-invisible/)

## संदर्भ

- Microsoft Learn "ipconfig": [पृष्ठ](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (जाँच तिथि: 2026-12-15)
- Microsoft Learn "nslookup": [पृष्ठ](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) (जाँच तिथि: 2026-12-15)
- Google for Developers "Troubleshooting | Public DNS": [पृष्ठ](https://developers.google.com/speed/public-dns/docs/troubleshooting) (जाँच तिथि: 2026-12-15)

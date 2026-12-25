---
layout: post
title: "Pag-unawa sa Libreng Tier ng AI Translation — Paghahambing sa Bilang ng Karakter, Tampok, at Paghawak ng Data"
description: "Batay sa opisyal na impormasyon ng libreng bersyon ng DeepL, Google Cloud Translation, at Azure Translator, iniaayos ang bilang ng karakter ng libreng tier, mga magagamit na tampok, pagkakaiba ng paraan ng pagbilang, paraan ng pagtantiya kung sapat sa sariling layunin, at pagkumpirma ng data bago i-paste."
category: ai
translation_key: ai-translation-free-tier
lang: tl
permalink: /tl/2026/12/15/ai-translation-free-tier/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52194.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20free%20tier&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

Ang salitang "libreng magagamit" ng AI translation ay lubos na magkaiba ang nilalaman ayon sa serbisyo. Ang mga translation tool na ginagamit mula sa screen ay pinaghihiwalay ng buwanang bilang ng karakter at tampok, at ang API ay ng buwanang libreng bahagi o limitasyon kada oras. Sa paghahambing ng mga numero lamang, nakakaligtaan ang pagkakaiba ng tampok at limitasyon. Dito, mula sa saklaw na nakumpirma sa mga opisyal na pahina ng bawat kumpanya, iniaayos ang paraan ng pagbasa ng libreng tier at ang mga hakbang sa pagkumpirma kung sapat.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Ang libreng tier ay kinukumpirma sa pagkakasunod ng bilang ng karakter, magagamit na tampok, paghawak ng data, at kung sapat sa layunin">
<defs><marker id="arrow-ai-translation-free-tier" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Bilang ng karakter</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Magagamit na tampok</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Paghawak ng data</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Pasya ayon sa layunin</text>
</svg>
<figcaption>Huwag magpasya sa laki ng bilang ng karakter lamang; kumpirmahin hanggang sa tampok at paghawak ng data.</figcaption>
</figure>

## Ang libreng tier ay napagpapasyahan sa tatlong bahagi: "bilang ng karakter, tampok, at paghawak ng data"

Ang libreng tier ay tingnan nang paghihiwalay sa tatlo: bilang ng karakter, tampok, at paghawak ng data. Ang bilang ng karakter, depende kung kada buwan o kada oras, nagbabago ang kilos kapag mahabang panahong ginagamit. Kahit magawa ang pagsasalin ng teksto, ang pagsasalin ng file, glossary, at pagpapanatili ng layout ay maaaring ibang kuwadra. Dahil sa libreng bersyon ang paghawak ng nilalamang ininput ay maaaring iba sa bayad na bersyon, ang paghawak ng data ay kumpirmahin bago ang bilang ng karakter.

## Libreng tier ng uri ng kasangkapan: libreng bersyon ng DeepL

Sa pahina ng presyo ng DeepL, ang libreng bersyon ay: pagsasalin ng teksto na 50,000 karakter sa buwan, pagsasalin ng file na isang beses sa buwan hanggang 5MB bawat file, isang glossary (5 aytem bawat pares ng wika), at isang naka-imbak na salin. Sapat para isalin ang mga pangungusap sa screen, ngunit hindi angkop sa paggamit na nagsasalin ng PDF at Word araw-araw. Ang bilang ng pagsasalin ng file ang hangganan kung sapat ba sa libreng bersyon.

## Libreng tier ng uri ng API: Google Cloud Translation at Azure Translator

May libreng bahagi din ang API. Sa pahina ng presyo ng Google Cloud Translation, sa Basic at Advanced, ang unang 500,000 karakter sa buwan ay libre, na inilalapat bilang kreditong $10 sa bawat buwan. Ang kredit ay pinagsama ng Basic at Advanced, walang carryover, at hindi inilalapat sa pagsasalin ng mga naka-format na dokumento. Sa pahina ng presyo ng Azure Translator, sa libreng tier na F0, hanggang 2 milyong karakter sa buwan (pinagsamang pamantayang pagsasalin at pag-aaral ng custom na pagsasalin) ay libre. Gayunpaman, sa pahina ng mga limitasyon ng Microsoft Learn, nakasulat na ang F0 ay 2 milyong karakter kada oras, at 50,000 karakter kada request na pinagsama sa lahat ng target na wika. Dahil may singil kapag lumampas sa libreng tier ang API, unang kumpirmahin ang kalagayan ng pagpaparehistro ng card at setting ng limitasyon sa gastos.

## Magkaiba ang paraan ng pagbilang ng karakter kahit sa parehong dokumento

Magkaiba rin ang paraan ng pagbilang ng karakter ayon sa serbisyo. Bino-bilang ng Google sa yunit ng 1 karakter (code point) kasama ang mga puwang, at kasama rin ang mga hindi naisaling karakter na kasama sa request. Bino-bilang ng Azure bawat target na wika; halimbawa, kung isasalin ang 3,000 karakter sa 3 wika, itinuturing na 9,000 karakter. Pinaghihiwalay ng DeepL sa kabuuang bilang ng karakter sa buwan. Kahit sa parehong dokumento, nagbabago ang pagkonsumo depende sa bilang ng wikang isasalin at sa may puwang o wala, kaya hindi maaaring ihambing nang simpleng.

## Tantiyahin kung sapat sa sariling layunin

Una, bilon ang bilang ng karakter ng mga dokumentong madalas isalin gamit ang bilang ng karakter ng word processor, at i-multiply ang bilang ng karakter kada beses sa bilang ng beses sa buwan. Kapag 10,000 karakter na dokumento ay 5 beses sa buwan, ang kabuuan ay 50,000 karakter, pareho sa laki ng buwanang kuwadra ng libreng bersyon ng DeepL. Ang pagsasalin ng file ay kumukunso din ng kuwadra ng bilang na hiwalay sa bilang ng karakter. Kapag lumapit sa limitasyon, tugunan sa pagkakasunod ng paghahati ng mga kahilingan nang maikli, pagliit ng mga wikang isasalin, at sabayang paggamit ng ibang serbisyo. Ang kung ano at aling kasangkapan ang ipagkakatiwala ay tinipon sa [Pagpili kung Kailan Gagamitin ang AI Translation — Paghihiwalay ng Kasangkapan at Tao sa Tatlong Uri na Bumasa, Magpahayag, at Panatilihin](/sns-affiliate-loop/tl/2026/12/15/ai-translation-when-to-use/), at ang pagkakaiba sa libreng tier ng panig ng AI chat ay sa [pag-unawa sa libreng tier ng AI chat](/sns-affiliate-loop/tl/2026/12/15/ai-chat-free-tier/).

## Paghawak ng data na kinukumpirma bago gamitin ang libreng tier

Ang paghawak ng orihinal na tekstong ininput ay hindi laging pareho sa libreng bersyon at bayad na bersyon. Sa talahanayan ng paghahambing ng DeepL, ang libreng bersyon ay walang aytem na "hindi gagamitin sa pag-aaral", at ang bayad na plano ay mayroon. Ang mga pangalan ng customer, dokumento bago ang kontrata, at impormasyon ng HR ay kumpirmahin ang panloob na patakaran at patakaran sa privacy bago i-paste, at kung kinakailangan, palitan ang mga proper noun. Ang mga hakbang sa pagkumpirma ng salin ay tinipon sa [Pagkumpirma ng Salin ng AI Translation — Pagsasaayos ng Terminolohiya, Numero, at Wakas ng Pangungusap nang Magkatabi sa Orihinal](/sns-affiliate-loop/tl/2026/12/15/ai-translation-review-check/).

## Buod

- Ang libreng tier ay tingnan nang magkasama ang bilang ng karakter, tampok, at paghawak ng data
- Ang libreng bersyon ng DeepL ay 50,000 karakter sa buwan at isang beses sa buwan ang file; sa API, 500,000 karakter sa buwan ang Google, at 2 milyong karakter sa buwan ang F0 ng Azure
- Magkaiba ang paraan ng pagbilang ng karakter ayon sa serbisyo, at nagbabago ang pagkonsumo depende sa bilang ng wikang isasalin at mga puwang
- Tantiyahin mula sa bilang ng karakter ng sariling dokumento at bilang ng beses sa buwan, at kapag lumapit sa limitasyon, tugunan ng paghahati at sabayang paggamit
- Ang mga sensitibong dokumento ay kumpirmahin ang setting sa paggamit sa pag-aaral at mga tuntunin bago i-paste sa libreng bersyon

## Mga Sanggunian

- DeepL "Pricing": [Pahina](https://www.deepl.com/en/pro) (Sinuri noong: 2026-12-15)
- Google Cloud "Cloud Translation pricing": [Pahina](https://cloud.google.com/translate/pricing) (Sinuri noong: 2026-12-15)
- Microsoft Learn "Service limits - Translator": [Pahina](https://learn.microsoft.com/en-us/azure/ai-services/translator/service-limits) (Sinuri noong: 2026-12-15)
- Microsoft Azure "Azure Translator in Foundry Tools pricing": [Pahina](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/translator/) (Sinuri noong: 2026-12-15)

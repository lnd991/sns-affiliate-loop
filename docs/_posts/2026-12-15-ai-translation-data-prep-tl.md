---
layout: post
title: "Paghahanda ng Data na Ibibigay sa AI Translation — Hakbang sa Pagsasaayos ng Orihinal na Teksto, Terminolohiya, at mga Simbolo"
description: "Isinasama ang mga hakbang sa pagsasaayos bago ibigay ang orihinal na teksto sa AI translation: pagpapasya ng layunin, pag-alis ng mga hindi kinakailangang elemento, paghahati ng mga pangungusap nang maikli, at pagpapanatili ng glossary at mga simbolo ng insertion."
category: ai
translation_key: ai-translation-data-prep
lang: tl
permalink: /tl/2026/12/15/ai-translation-data-prep/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52189.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20data%20prep&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

Kapag hindi natural ang resulta ng AI translation, ang dahilan ay madalas hindi lamang sa salin kundi sa orihinal na tekstong ibinigay. Kahit pagsasaayos ng orihinal na teksto nang maikli, pagpapasya ng terminolohiya, at pagpapanatili ng posisyon ng mga simbolo, gagawing madali ang pagkumpirma ng salin. Isinasama ang mga hakbang sa pagsasaayos bago ibigay sa AI translation.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Ang datang ibibigay sa AI translation ay iniaayos sa pagkakasunod ng layunin, orihinal na teksto, terminolohiya, at simbolo">
<defs><marker id="arrow-ai-translation-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Layunin</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Orihinal na teksto</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Terminolohiya</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Simbolo</text>
</svg>
<figcaption>Huwag ibigay nang diretso ang orihinal na teksto; ayusin sa pagkakasunod ng layunin, orihinal na teksto, terminolohiya, at simbolo.</figcaption>
</figure>

## Unang pagpasyahan ang layunin at mambabasa

Isulat sa isang pangungusap ang "para sa ano ang pagsasalin". Kung babasahin lamang ang dokumento, sapat na ang kabuuang kahulugan, ngunit ang email na ipapadala sa customer o gabay na ilalathala ay nangangailangan ng kawastuhang magagamit nang diretso. Magkaiba ang paraan ng pagpapuno ng paliwanag sa panloob at para sa customer. Ang istilo ng pagsulat, paraan ng pagsulat ng petsa at pera, at pangalan ng produktong nag-aalinlangan kung isasalin ay, kapag napagpasyahan sa yugtong ito, nababawasan ang mga pagwawasto. Ang paraan ng pagpili ng kasangkapan ayon sa layunin ay iniaayos sa [Pagpili kung Kailan Gagamitin ang AI Translation — Paghihiwalay ng Kasangkapan at Tao sa Tatlong Uri na Bumasa, Magpahayag, at Panatilihin](/sns-affiliate-loop/tl/2026/12/15/ai-translation-when-to-use/).

## Alisin mula sa orihinal na teksto ang mga hindi kailangang isalin

Ang orihinal na teksto mula sa PDF o web page ay naghalo ng mga elementong hindi kailangang isalin tulad ng numero ng pahina, header, talaan ng nilalaman, ad, labi ng footnote, at maling pagkilala ng OCR. Kapag iniwan ito, maraming maikling piyesa ang isasalin at mahihirapang maintindihan ang kaugnayan ng pangunahing teksto. Kunin lamang ang pangunahing teksto, ikonekta ang mga line break sa gitna ng talata, at hatiin ang maraming talatang natipon sa isang linya. Kumpirmahin ang talahanayan bawat cell, at lagyan ng marka ang mga pinagsamang cell at blangko. Ang caption ng figure at pamagat ng talahanayan ay hawakan nang hiwalay sa pangunahing teksto.

## Paikliin ang isang pangungusap, at gawing isang paksa ang isang talata

Sa AI translation, kapag mas mahaba ang isang pangungusap, tinatanggal ang paksa, at marami ang mga demonstrative, mas madaling mabasa nang mali. Kung may dalawa o higit pang paksa sa isang pangungusap, hatiin sa punto ng pagkakahati ng kahulugan. Ang kundisyon tulad ng "huwag gagawin" at ang kaugnayan ng "kung A ay B" ay gawing nagtutuloy kahit pagkatapos hatiin. Palitan ang "ito", "iyan", "ang kumpanya" ng mga tiyak na pangalan. Sa isang talata, maglagay lamang ng isang paksa, at ang mga hakbang ay gawing listahan. Ang mga pamagat ay huwag ihalo sa pangunahing teksto; kapag ginawang hiwalay at maikling pangungusap, napapanatili ang istruktura sa salin din.

## Unang gumawa ng glossary at mga patakaran sa paglalahad

Ang mga proper noun at terminolohiyang pangnegosyo ay pagpasyahan bago isalin. Ang glossary ng Cloud Translation ay diksyunaryong nagkakaisa sa pagsasalin ng mga terminolohiyang espesipiko sa larangan, at angkop sa isang salita o maikling pagpapahayag na wala pang 5 salita. Ang file ay maaaring TSV, CSV, o TMX; ang TSV/CSV ay walang linya ng header, at ang wika ay itinutukoy sa oras ng pagpaparehistro. Sa default, pinaghihiwalay ang malaki at maliit na titik. Ang glossary ng DeepL ay maaari ding magparehistro ng mga saling magkapatid sa TSV/CSV, at may limitasyon sa laki at haba ng bawat aytem. Ang document translation ng Azure Translator ay sumusuporta rin sa mga glossary ng CSV, XLIFF, at TSV. Isama ang pangalan ng produkto, kumpanya, tungkulin, at mga abbreviation na hindi isasalin, at tipunin din sa ibang talahanayan ang anyo ng mga honorific at petsa, at ang paglalahad ng yunit.

## Huwag wasakin ang mga simbolo ng insertion at format

Ang format at mga simbolo ay mga bahaging madaling mawala o gumalaw sa salin. Ang mga tag ng HTML, simbolo ng Markdown, mga variable ng insertion (tulad ng {name}), URL, email address, code, at filename ay hindi mga bagay na isasalin. Kapag kasama, palitan ng natatanging pansamantalang token at isalin, at ibalik sa orihinal pagkatapos ng pagsasalin — iyon ang tiyak. Ang pansamantalang token ay gawing string na hindi lalabas sa pangunahing teksto, at iwanang talahanayan ng kaugnayan. Ang talahanayan ay ihanay ang pagkakasunod ng mga column, at kumpirmahin din ang line break code at character code (UTF-8).

## Checklist bago ipadala

Bago ipadala, kumpirmahin ang mga sumusunod na aytem mula sa itaas.

| Lugar na susuriin | Karaniwang pagkasira | Pagtugon bago ibigay |
| --- | --- | --- |
| Pangalan, contact, pangalan ng customer | Nanatili sa orihinal na teksto ang personal at sensitibong impormasyon | Palitan o tanggalin, at kumpirmahin ang paghawak sa panig ng serbisyo |
| Pamagat at line break | Napuputol sa gitna ang talata | Ibalik sa yunit ng talata at hiwalayin ang mga pamagat |
| Terminolohiya | Ang parehong salita ay nagiging ibang salin | Isama sa glossary at pagpasyahan kung isasalin o hindi |
| Simbolo at variable | Nawawala ang mga tag at { } | Palitan ng natatanging pansamantalang token at ibalik pagkatapos ng pagsasalin |
| Numero, petsa, yunit | Nagbabago ang separator ng digit at format | Pagpasyahan ang format at itugma sa orihinal pagkatapos ng pagsasalin |

Naglathala ang Personal Information Protection Commission ng babala tungkol sa paggamit ng mga generative AI na serbisyo. Ang orihinal na tekstong naglalaman ng pangalan o contact ay kumpirmahin ang paghawak sa panig ng serbisyo bago ipadala, at kung kinakailangan, alisin o palitan. Kumpirmahin din ang filename, may-akda, kasaysayan ng pagbabago, at mga nakatagong linya o column.

## Buod

- Pagpasyahan ang layunin at mambabasa, at paliitin ang saklaw na isasalin
- Alisin ang mga elementong hindi kailangang isalin, paikliin ang isang pangungusap, at gawing isang paksa ang isang talata
- Unang gumawa ng glossary at mga patakaran sa paglalahad, at ipagtanggol ang mga simbolo ng insertion gamit ang pansamantalang token
- Kumpirmahin ang personal na impormasyon bago ipadala, at pagkatapos ng pagsasalin, ikumpara nang magkatabi sa orihinal

Ang pangkalahatang pagsasaayos ng data bago ibigay sa AI ay tinipon sa paghahanda ng data na ibibigay sa AI chat, at ang pagkumpirma ng salin ay sa [Pagkumpirma ng Salin ng AI Translation — Pagsasaayos ng Terminolohiya, Numero, at Wakas ng Pangungusap nang Magkatabi sa Orihinal](/sns-affiliate-loop/tl/2026/12/15/ai-translation-review-check/).

## Mga Sanggunian

- Personal Information Protection Commission "Tungkol sa Babala at Iba Pa sa Paggamit ng mga Generative AI na Serbisyo": [Pahina](https://www.ppc.go.jp/news/careful_information/230602_AI_utilize_alert) (Sinuri noong: 2026-12-15)
- Google Cloud "Creating and using glossaries (Advanced)": [Pahina](https://cloud.google.com/translate/docs/advanced/glossary) (Sinuri noong: 2026-12-15)
- Microsoft Learn "What is Azure Translator document translation?": [Pahina](https://learn.microsoft.com/en-us/azure/ai-services/translator/document-translation/overview) (Sinuri noong: 2026-12-15)
- DeepL "Create a glossary": [Pahina](https://developers.deepl.com/docs/api-reference/glossaries) (Sinuri noong: 2026-12-15)

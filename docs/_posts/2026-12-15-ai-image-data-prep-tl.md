---
layout: post
title: "Paghahanda ng Data na Ipopasa sa AI Image Generation — Pagsasaayos sa Pagkakasunod ng Materyal, Anyo, Karapatan, at Record"
description: "Bago ipasa ang mga reference na imahe o materyal sa AI image generation, iniaayos dito ang pagpapasya sa layunin at anyo ng output, paghahati ng tungkulin ng mga materyal, pagpapantay ng file format at laki, pagkumpirma ng mga karapatan at personal na impormasyon, at paraan ng pag-iwan ng record ng paggawa."
category: ai
translation_key: ai-image-data-prep
lang: tl
permalink: /tl/2026/12/15/ai-image-data-prep/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52187.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20data%20prep&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

Ang AI image generation ay hindi isang bagay na ipinapasa lamang ang prompt. Dumadami ang mga sitwasyong ginagawang input ang mga materyal na hawak, tulad ng pag-edit ng umiiral na litrato o pagsasama ng mga reference na imahe ng tao o produkto. Kapag magkakalat ang pangalan at anyo ng mga materyal, hindi malalaman kung aling imahe ang anong tungkulin, at dumadami ang paggawa muli. Tinatipon dito ang mga hakbang sa paghahati at pagsasaayos ng data sa apat — "layunin at output, tungkulin ng materyal, anyo at laki, karapatan at record" — bago ipasa.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Ang pagsasaayos ng data na ipapasa sa paggawa ng imahe ay isinasagawa sa pagkakasunod ng layunin at output, tungkulin ng materyal, anyo at laki, at karapatan at record">
<defs><marker id="arraidataprep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Layunin at output</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Tungkulin ng materyal</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Anyo at laki</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Karapatan at record</text>
</svg>
<figcaption>Pagpasyahan muna ang layunin at piliin ang materyal, at pagkatapos ayusin ang anyo, gawing iisang pangkat ang pagkumpirma ng karapatan hanggang sa record.</figcaption>
</figure>

## Unang pagpasyahan ang layunin at anyo ng output

Una, pagpasyahan kung saan gagamitin ang imahe. Sa blog thumbnail, ilustrasyon ng dokumento, post sa SNS, at pagputol ng larawan ng produkto, magkakaiba ang kinakailangang aspect ratio at resolusyon. Sa gabay sa paggawa ng imahe ng OpenAI, ipinapakita ang mga laki ng output na 1024x1024 (parisukat), 1536x1024 (pahalang), at 1024x1536 (patayo), at ang custom na laki ay kapwa nakabatay sa multiple ng 16 sa taas at lapad, at ang ratio ay mula 1:3 hanggang 3:1. Sa gabay ng Imagen ng Google Cloud, iniaayos din ang mga ratio na 1:1, 4:3, 3:4, 16:9, at 9:16. Kung kinakailangan ang transparency, piliin ang PNG o WebP. Ang pagpapasya sa anong imahe gagamitin ang AI ay iniaayos sa [pagpili kung kailan gagamitin ang AI image generation](/sns-affiliate-loop/tl/2026/12/15/ai-image-when-to-use/).

## Hatiin ang mga materyal ayon sa tungkulin

Ang mga reference na imahe ay hindi pinagsasama sa pagpapasa kundi pinagpasyahan ang tungkulin ng bawat isa. Inirerekomenda ng prompt guide ng OpenAI na tukuyin ang bawat input na imahe gamit ang numero at layunin (paksa, estilo, damit, background, at iba pa) at ipaliwanag kung paano sasamahin at aling elemento ang ililipat saan. Hatiin ang folder sa "paksa", "estilo", "background", "teksto", at isama ang tungkulin sa pangalan ng file. Upang hindi maghalo ang mga duplicate at lumang bersyon, piliin ang pinakabagong 1-2 piraso sa bawat tungkulin.

| Materyal | Halimbawa ng tungkulin | Kumpirmahin bago ipasa |
| --- | --- | --- |
| Litrato ng tao | Paksa, damit | Pahintulot ng mismong tao, taong lumilitaw sa background |
| Litrato ng produkto | Hugis, tekstura | Kung pinakabago ang model number, background |
| Logo at teksto | Atmospera, limitasyon | Karapatan sa paggamit, kung maaari bang idagdag pagkatapos gawin |
| Reference na imahe | Estilo, kulay | Pinagmulan, kung pinapayagan ba ang komersyal na paggamit |

## Pantayin ang anyo at laki ng file

Bago ipasa sa AI, kumpirmahin ang anyo, bilang ng pixel, aspect ratio, at laki ng file. Sa gabay sa paggawa ng imahe ng OpenAI, ang input sa pag-edit ay mga raster na imahe tulad ng PNG, JPEG, at WebP, at kahit sa paglalabas ng SVG, ang input ay nakabatay sa raster. Kapag gumagamit ng markup (transparent na imahe para sa pagtuturo ng bilog), gumawa ng transparent na PNG na pareho ang lapad at taas sa orihinal na imahe. Ang orihinal na imahe at annotation na imahe ay hanggang 16,777,216 pixel bawat isa, at ang annotation file ay hanggang 50MB. Dahil magkakaiba ang anyo at laki ng mask ayon sa modelo at endpoint, kumpirmahin ang detalye ng serbisyo. Kung transparent, ihanda ang PNG na pinutol ang background, at tingnan ng mata pagkatapos ng output kung hindi ito naging opaque. Ang pangalan ng file, kapag ginawang "petsa_layunin_tungkulin_serye", ay nagiging madaling itugma sa record. Ang pagtuturo ng komposisyon ay makatutulong din sa [mga tip sa pagtuturo ng komposisyon sa AI image generation](/sns-affiliate-loop/tl/2026/12/15/ai-image-composition/).

## Kumpirmahin ang mga karapatan at personal na impormasyon

Sa mga materyal, kinasasangkutan ang pahintulot ng taong lumilitaw at ang lisensya sa paggamit ng imahe. Ang mga litratong may tao ay gamitin lamang ang may pahintulot ng mismong tao, at ang prinsipyo ay hindi gamitin ang mga imaheng nakuha mula sa SNS o resulta ng paghahanap. Pareho rin ang litrato ng customer, mga dokumentong pampag-iimbestigahan ng kumpanya, at mga akda o logo ng iba — kumpirmahin ang panloob na patakaran at mga tuntunin ng serbisyo. Ang paghawak ng personal na impormasyon ay makukumpirma sa "Personal Information Protection Act at iba pa" ng Personal Information Protection Commission. Dahil nananatili sa litrato ang karagdagang impormasyon tulad ng lugar at oras ng pagkuha, alisin ang hindi kinakailangang impormasyon mula sa kopyang ipapasa, at itago ang orihinal na file nang hiwalay. Kapag gumagamit ng cloud, kumpirmahin din ang setting kung hindi gagamitin sa pag-aaral at ang panahon ng pag-iimbak. Ang mga hakbang sa anonymization ay nakatipon sa checklist sa pag-anonymize ng data bago ipasa sa AI.

## Iwanan ang record ng paggawa

Upang mabawasan ang paggawa muli, iwanan ang kung ano ang naipasa at ano ang lumabas. Bago ang paghahambing, ang pag-save ng kinatawang prompt, reference na imahe, at output bilang batayan ay nagpapadali sa paghahambing ng mga pagkakaiba sa huli. Kapag naghahambing, pantayin ang prompt, reference na imahe, laki, kalidad, at anyo ng output, at palitan ang kundisyon nang isa-isa. Itala sa talahanayan ang petsa, layunin, pangalan ng modelo, prompt, pangalan ng file at pinagmulan ng reference na imahe, aspect ratio, pangalan ng output file, at dahilan ng paggamit. Kapag nais muling buuin ang parehong output, kumpirmahin sa opisyal na dokumentasyon kung magagamit ang setting ng random na numero tulad ng seed (magkakaiba ang suporta ayon sa serbisyo).

## Buod

- Unang pagpasyahan ang layunin at anyo ng output (ratio, laki, transparency)
- Hatiin ang mga reference na imahe ayon sa tungkulin at piliin ang pinakabagong 1-2 piraso
- Kumpirmahin ang limitasyon sa anyo, pixel, at laki, at panatilihin ang orihinal na file
- Iwanan bilang iisang pangkat ang pagkumpirma ng tao, karapatan, at personal na impormasyon at ang record ng paggawa

## Mga Sanggunian

- OpenAI "Image prompting": [Pahina](https://developers.openai.com/api/docs/guides/image-prompting) (Sinuri noong: 2026-12-15)
- OpenAI "Image generation": [Pahina](https://developers.openai.com/api/docs/guides/image-generation) (Sinuri noong: 2026-12-15)
- Google Cloud "Imagen prompt guide": [Pahina](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (Sinuri noong: 2026-12-15)
- Personal Information Protection Commission ng Japan "Personal Information Protection Act at iba pa": [Pahina](https://www.ppc.go.jp/personalinfo/) (Sinuri noong: 2026-12-15)

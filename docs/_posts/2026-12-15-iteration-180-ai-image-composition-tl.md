---
layout: post
title: "Mga Tip sa Pagtukoy ng Komposisyon sa AI Image Generation — Isalin sa mga Salita ang Pangunahing Tauhan, Pagkakalagay, at Ratio"
description: "Kapag hindi naging ayon sa gusto ang komposisyon sa AI image generation, iniaayos dito ang pag-iisip ng pagtukoy sa pagkakasunod ng laki ng pangunahing tauhan, pagkakalagay, aspect ratio, pananaw, at mga elementong nais panatilihin."
category: ai
translation_key: iteration-180-ai-image-composition
lang: tl
permalink: /tl/2026/12/15/ai-image-composition/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51036.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20composition&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

Kapag naramdamang "wala sa inaasahang lugar ang pangunahing tauhan" o "naiilibing sa background" sa AI image generation, hindi lamang ang limitasyon ng modelo ang dahilan. Ang parehong inirerekomenda ng mga opisyal na dokumento ay ang paghahati ng komposisyon sa mga tiyak na impormasyon tulad ng pangunahing tauhan, pagkakalagay, ratio, at pananaw, hindi sa mga salita ng hangin. Para sa mga gumagamit ng imahe sa trabaho at paggawa ng dokumento, iniaayos ang pagkakasunod ng pagtukoy.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Ang pagtukoy ng komposisyon ay isinusulong sa pagkakasunod ng layunin at ratio, pangunahing tauhan at pagkakalagay, pananaw at liwanag, at pagwawasto">
<defs><marker id="arr180" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="85" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Layunin at ratio</text>
<path d="M165 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="215" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="290" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Tauhan at pagkakalagay</text>
<path d="M370 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="420" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="495" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Pananaw at liwanag</text>
<path d="M575 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="625" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="700" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Isang pagwawasto</text>
</svg>
<figcaption>Pasyahan muna ang ratio, isulat ang pangunahing tauhan at pagkakalagay, sa dulo ayusin ang pananaw, at itama nang isang pagbabago kada beses.</figcaption>
</figure>

## Hatiin ang komposisyon sa "pangunahing tauhan, pagkakalagay, ratio"

Inirerekomenda ng prompt guide sa image generation ng OpenAI na una, pasyahin ang kinakailangang imahe, at ilarawan ang subject, komposisyon, estilo, at constraint. Ang mga masalimuot na kahilingan ay nagiging madaling basahin kapag pinangalanan ang mga heading tulad ng "tagpuan, subject, detalye, constraint".

| Elemento | Tiyak na isusulat | Halimbawa |
| --- | --- | --- |
| Pangunahing tauhan | Ano, at gaano kalaki sa screen | Laptop sa gitna ng mesa, mga isang-ikatlo ng screen |
| Pagkakalagay | Ano ang ilalagay at saan | Ang tao ay sa kanan, ang bintana ay sa kaliwang likod |
| Ratio | Aspect ratio ng output | Pahalang na 16:9 |
| Pananaw | Taas, distansya, lens | Taas ng mata, pagkalapit na katumbas ng 50mm |
| Constraint | Mga ayaw isama | Walang sobrang teksto o logo |

## Pasyahin muna ang aspect ratio

Bago isipin ang komposisyon, pasyahin ang aspect ratio ng output. Sa gabay ng Imagen ng Google Cloud, ipinaliliwanag ang 5 uri — square (1:1, default), 4:3, 3:4, 16:9, 9:16. Tinutukoy ng Midjourney sa `--ar`, at ang API ng OpenAI sa `size` (1024x1024, 1536x1024, 1024x1536 at iba pa). Ang custom na laki ay multiple ng 16 sa parehong haba at lapad, at ang ratio ay mula 1:3 hanggang 3:1.

Kapag nagbago ang ratio, nagbabago din ang saklaw na papasok. Kapag isiniksik ang pahalang na komposisyon sa pahaba, magkakagupit ang mga elemento sa gilid o magiging maliit ang pangunahing tauhan. Dahil magkaiba ang lugar ng pagtukoy bawat tool, kumpirmahin muna.

## Gamitin ang mga salita ng camera bilang pahiwatig ng "paraan ng paglitaw"

Ang mga salita tulad ng "top-down view", "low angle", at "macro lens" ay nakatutulong sa pagpaparating ng komposisyon. Sa gabay ng Imagen, iniaayos bilang mga item ang kalapitan ng camera (malapit o malayo), posisyon (itaas o ibaba), lens (35mm, 50mm, fisheye, wide angle, macro), at liwanag.

Gayunpaman, tinatrato ng gabay ng OpenAI ang spec ng camera bilang "pahiwatig ng paraan ng paglitaw" at hindi niniyak ang eksaktong physical simulation. Sa halip na mga numero, mas madaling hawakan kapag isipin kung malapit o malayo, mataas o mababa ang posisyon.

## Tukuyin hanggang sa direksyon ng pangunahing tauhan, tingin, at mga paa't kamay

Kapag maglalagay ng tao o bagay, isulat hindi lamang ang posisyon kundi pati ang relasyon ng laki, ang tingin, at ang paraan ng pakikihalubilo sa mga bagay. Sa mga halimbawa ng gabay ng OpenAI, gawing tiyak ang pose at kilos tulad ng "isama ang buong katawan hanggang sa mga paa", "nakatingin pababa sa bukas na libro", "natural na humahawak sa manibela".

Sa "kape sa mesa" lamang, hindi napagpasyahan ang laki ng tasa ni ang direksyon nito. Kapag dinagdag lamang na "puting tasa sa harap na mesa, ang hawakan ay sa kanan, bukas na notebook sa likod", nababawasan ang kalabuan ng pagkakalagay.

## Kapag itatama, isang beses bawat isa, at isulat din ang maiiwang mga bagay

Huwag pasyahin sa isang beses ang resulta ng paggawa; patunguin ang mga pagwawasto gamit ang nakaraang imahe bilang input. Inirerekomenda ng gabay ng OpenAI na humingi ng isang pagbabago lamang kada beses, at muling isulat bawat beses ang mga detalyeng nais panatilihin. Ilahad ang mga elementong iiwan tulad ng mukha ng tao, pagkakalagay, liwanag, at gawing malinaw na "ang pagbabago ay X lamang".

Ang tip sa mga elementong gustong iwasan ay ang pagsulat nang tulad-tulad ng mga ayaw makita, hindi sa utos ng pagtanggi. Inirerekomenda ng gabay ng Imagen ang tapat na paglalarawan tulad ng "pader, picture frame", at ipinaliliwanag na iwasan ang mga utos tulad ng "walang pader" o "huwag kunan ng litrato ang pader".

## Pagsusuri muli kapag gumuho pa rin

Bilang mga limitasyon ng modelo, binabanggit ng gabay ng OpenAI na mahirap ilagay nang eksakto ang mga elemento sa komposisyong sensitibo sa layout, at hindi pa bihasa sa pagtataas ng posisyon at mababasa ng teksto. Kapag susuriin sa mga sumusunod na pagkakasunod, madaling ihiwalay ang dahilan.

- Kung magkataliwas ang ratio at komposisyon (hindi ba isiniksik ang pahalang na tagpuan sa pahabang ratio)
- Kung lumalampas sa mga elemento (hindi ba isang beses lang isinama ang pangunahing tauhan, sa tabi, background, at teksto)
- Kung malabo ang mga salita ng posisyon (palitan ang "pakanan" ng "isang-ikatlo sa kanan ng screen")
- Kung ang teksto o logo ay maaaring patungan sa pagwawasto pagkatapos ng paggawa

Ang mga batayan ng pang-araw-araw na prompt ay ang [6 bagay na kumpirmahin bago magsulat ng prompt sa AI](/sns-affiliate-loop/tl/2026/12/12/ai-prompt-basics-checklist/). Para sa mga item ng pagkumpirma ng image generation sa trabaho, ang checklist ng paggamit ng AI image generation sa trabaho, at para sa karapatan at kaligtasan, ang [safety checklist bago gumawa ng imahe sa AI](/sns-affiliate-loop/tl/2026/12/12/ai-image-generation-safety-checklist/) ay mga sanggunian din.

## Buod

- Hatiin ang komposisyon sa pangunahing tauhan, pagkakalagay, ratio, pananaw, at constraint sa pagsulat
- Pasyahan muna ang aspect ratio, at gawing komposisyon na hindi sumasalungat sa saklaw na papasok
- Kapag itatama, gawing isang pagbabago kada beses, at ipakita nang malinaw ang mga elementong nais panatilihin

## Mga Sanggunian

- OpenAI "Image prompting": [Pahina](https://developers.openai.com/api/docs/guides/image-prompting) (Sinuri noong: 2026-12-15)
- Google Cloud "Imagen prompt guide": [Pahina](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (Sinuri noong: 2026-12-15)
- Midjourney "Parameter List": [Pahina](https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameters) (Sinuri noong: 2026-12-15)
- OpenAI "Image generation": [Pahina](https://platform.openai.com/docs/guides/image-generation) (Sinuri noong: 2026-12-15)

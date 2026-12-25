---
layout: post
title: "Paraan ng Pag-iiwan ng Tala Kapag Lumabas ang Blue Screen"
description: "Kapag lumabas ang blue screen (stop code error), iniaayos dito ang mga hakbang ng pag-iiwan ng impormasyon sa screen, event log, at dump file para magamit sa paghihiwalay ng dahilan."
category: device
translation_key: iteration-151-device-bsod-record
lang: tl
permalink: /tl/2026/12/15/device-bsod-record/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51007.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

Ang blue screen ay ang screen ng "bug check (stop code error)" na humihinto sa proseso kapag nahusgahan ng Windows na hindi na ligtas na ipagpapatuloy ang paggana. Karamihan ay bumabalik sa karaniwang operasyon sa pamamagitan ng pag-restart, ngunit kapag paulit-ulit sa parehong stop code, nakatutulong ang tala para paliitin ang dahilan. Dito, iniaayos ang impormasyong nais iwan mula sandali pagkatapos lumabas ang screen, at ang lugar ng pag-iimbak at paraan ng paggamit nito.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Kapag lumabas ang blue screen, kunan ng litrato ang screen, itala ang stop code, iimbak ang dump at log, at pagkatapos ay magpatuloy sa paghahanap at konsulta">
<defs><marker id="arr151" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Kunan ang screen</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Stop code</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Dump at log</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Paghahanap at konsulta</text>
</svg>
<figcaption>Bago mag-restart, kunan ng litrato ang screen, itala ang stop code, at pagkatapos iimbak ang dump at log, magpatuloy sa paghahanap at konsulta.</figcaption>
</figure>

## Itala muna ang impormasyon sa screen

Sa screen ng stop code, maaaring ipakita sa ibaba ang stop code tulad ng `PAGE_FAULT_IN_NONPAGED_AREA` o `MEMORY_MANAGEMENT`, at ang pangalan ng module na tumatakbo. Sapat na ang pagkuha ng litrato ng screen gamit ang smartphone. Sabay, kapag itinatala ang petsa at oras ng paglitaw at ang huling operasyon, magagamit sa paghihiwalay ng dahilan sa kalaunan.

- Stop code (pangalan ng code sa mga titik at numero sa anyong `0x...`)
- Pangalan ng module kung ipinapakita (`~.sys` at iba pa)
- Petsa at oras ng paglitaw at ang operasyon bago iyon (update, pagkabit at pag-alis ng device, pag-install ng software)
- Pagkatapos mag-restart, nagpapatuloy ba ang parehong sintomas o bumalik nang isang beses lamang

Bukod pa rito, ipinapaliwanag ng Microsoft na sa Windows 11 24H2 at mas bago, nagiging itim ang screen sa oras ng paghinto, at iba-iba ang kulay at pagpapakita ayon sa bersyon. Kahit magkaiba ang itsura, pareho ang paghawak bilang stop code.

## Pihitin ang awtomatikong pag-restart at iwan ang dump

Kapag muling nag-restart agad ang PC pagkatapos huminto, walang panahon para kumpirmahin ang screen. Una, buksan ang "Advanced system settings", magpatuloy sa **System Properties → Advanced → Startup and Recovery → Settings**, at gawing **Automatic memory dump** ang **Write debugging information**. Sa pamamaraan ng Microsoft, i-restart pagkatapos ng setting para tumagos.

Nakatakdang ayon sa uri ang lugar ng pag-iimbak ng dump file.

| Uri ng dump | Lugar ng pag-iimbak |
| --- | --- |
| Small memory dump (256KB) | `%SystemRoot%\Minidump` |
| Kernel memory dump | `%SystemRoot%\MEMORY.DMP` |
| Complete memory dump | `%SystemRoot%\MEMORY.DMP` |
| Automatic memory dump | `%SystemRoot%\MEMORY.DMP` |

Ang dump ay materyal ng pagsisiyasat ng dahilan, ngunit gumagamit ng kapasidad. Kapag kaunti ang bakante ng disk, panatag kung tinapos muna ang pagsasaayos tulad ng sa artikulo ng bakanteng kapasidad ng PC.

## Kumpirmahin sa event log ang petsa at oras ng paglitaw

Pagkatapos mag-restart, buksan ang "Windows Logs → System" ng Event Viewer, at kumpirmahin ang malalaking error na lumalabas sa paligid ng petsa at oras ng paghinto. Binabanggit din ng Microsoft ang pagkumpirma ng stop code sa event log bilang unang hakbang ng troubleshooting. Kahit nabigo ang pagkuha ng litrato ng screen, maaaring makuha dito ang pahiwatig ng stop code.

## Pagkakasunod ng paghihiwalay kapag muling lumitaw

Kapag kumpleto ang mga tala, ihiwalay ang dahilan ayon sa mga batayang hakbang na binanggit ng Microsoft.

1. Kung may hardware na idinagdag kamakailan, alisin ito at mag-restart
2. Kapag hindi makaboot, mag-boot sa safe mode
3. Kumpirmahin sa Device Manager ang mga device na may "!" at i-update ang driver
4. Siguruhin ang bakanteng kapasidad ng disk (binabanggit ng Microsoft ang 10–15% bilang gabay)
5. I-apply ang Windows Update
6. Kapag hindi umulos, gamitin ang mga recovery option tulad ng system restore

Sa pagsusuri ng Microsoft, mga 70% ng dahilan ng stop error ay third-party driver, mga 10% ay hardware, mga 5% ay code ng Microsoft, at ang natitirang mga 15% ay hindi maisusuri dahil sa pagkasira ng memorya. Ibig sabihin, hindi laging matutukoy ang dahilan mula sa tala. Ang pagkumpirma ng update ay makatutulong din sa [artikulo ng PC maintenance para sa work-from-home](/sns-affiliate-loop/tl/2026/12/09/home-office-pc-maintenance/).

## Template ng tala

Kapag isinasama sa tala ang mga sumusunod na item, gumagap ang paghahanap at konsulta sa support.

- Petsa at oras ng paglitaw at ang software na ginamit noon
- Stop code at pangalan ng module (isama ang litrato ng screen kung mayroon)
- Huling operasyon (update, pagkakakonekta ng peripheral, pagbabago ng setting)
- Pangalan ng dump file at lugar ng pag-iimbak
- Mga nasubukang paraan at ang sintomas pagkatapos

Kapag hindi natural ang paraan ng pagpatay ng kuryente o ang paraan ng pag-restart, isagawa nang sabay ang pagkumpirma ng kuryente at wiring. Ang mga item ng pagkumpirma ay nakatipon sa [artikulo ng kuryente at wiring para sa work-from-home](/sns-affiliate-loop/tl/2026/12/09/home-office-power/). Bukod pa rito, para protektahan ang data ng trabaho, ligtas kung inililipat sa pamamaraan ng [artikulo ng backup](/sns-affiliate-loop/tl/2026/12/09/home-office-backup/) habang panatag pa ang sintomas.

## Buod

- Kunan ng litrato at itala ang screen ng stop code kasama ang petsa, oras, at huling operasyon
- Pihitin ang awtomatikong pag-restart at iwan ang dump ng `MEMORY.DMP` o `Minidump`
- Ihanda ang event log at tala bago ihiwalay ang dahilan sa pagkakasunod ng driver, hardware, at bakanteng kapasidad

## Mga Sanggunian

- Microsoft Support "Troubleshooting Windows unexpected restarts and stop code errors": [Pahina](https://support.microsoft.com/windows/resolving-blue-screen-errors-in-windows-60b01860-58f2-be66-7516-5c45a66ae3c6) (Sinuri noong: 2026-12-15)
- Microsoft Learn "Stop code error or bug check troubleshooting - Windows Client": [Pahina](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/stop-code-error-troubleshooting) (Sinuri noong: 2026-12-15)
- Microsoft Learn "Bug Check Code Reference - Windows drivers": [Pahina](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/bug-check-code-reference2) (Sinuri noong: 2026-12-15)

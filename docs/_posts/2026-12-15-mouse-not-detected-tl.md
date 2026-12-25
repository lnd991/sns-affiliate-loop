---
layout: post
title: "Kapag Hindi Nakikilala ang Mouse — Pagkumpirmahin sa Pagkakasunod mula sa Koneksyon, Pairing, at Driver"
description: "Kapag hindi tumutugon o nakikilala ang mouse, iniaayos dito ang mga hakbang ng pagkumpirmahin sa pagkakasunod ng USB port at cable, wireless pairing, Device Manager, at paghihiwalay sa ibang PC, batay sa impormasyon ng suporta ng Microsoft."
category: device
translation_key: mouse-not-detected
lang: tl
permalink: /tl/2026/12/15/mouse-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56021.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

Kapag hindi tumutugon ang mouse, hindi laging ang mismong mouse ang sanhi. Kadalasan ay humihinto ito sa isa sa power supply, USB port, hub, baterya, pairing, o driver. Dito, batay sa impormasyon ng suporta ng Microsoft, iniaayos ang mga hakbang ng pagkumpirmahin mula sa magaan na pagsusuri.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Kapag hindi nakikilala ang mouse, tingnan sa pagkakasunod ng koneksyon at power, pairing, driver, at pagkumpirmahin sa ibang PC">
<defs><marker id="arr-mouse-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Koneksyon at power</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Pairing</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Driver</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Kumpirmahin sa ibang PC</text>
</svg>
<figcaption>Kumpirmahin mula sa kaliwa, at kapag natagpuan ang sanhi, ayusin ang bahaging iyon.</figcaption>
</figure>

## Una, hiwalayin ang sintomas

Kahit sabihing "hindi nakikilala" sa isang salita, nagbabago ang titingnan ayon sa sintomas.

| Sintomas | Paghihinalaang lugar | Unang gawin |
| --- | --- | --- |
| Hindi kahit ilaw ang naka-on | Power supply · cable · baterya | Ikonekta nang direkta sa ibang port at palitan ang baterya |
| Naka-on ang ilaw ngunit walang lumalabas na cursor | Pagkilala · driver | Tingnan ang Device Manager |
| Hindi lang umaangkop ang Bluetooth mouse | Pairing | Burahin muna at idagdag muli |
| Gumagana sa ibang PC | Panig ng PC | Kumpirmahin ang port at driver |

## Kumpirmahin ang koneksyon at power

Una, tingnan kung dumadating ang kuryente at kung kinikilala bilang USB device. Sa suporta din ng Microsoft, ginagabayan ang paraan ng paghihintay nang kaunti pagkatapos hubutin ang USB cable para palayain ang driver bago isakay muli.

- Maghintay nang mga 10 segundo bago isakay muli
- Subukan ang ibang USB port (harap·likod, USB 2.0·3.0)
- Alisin ang hub at ikonekta nang direkta; kapag gumagamit ng hub, kumpirmahin ang power supply
- Tingnan ang gasgas ng cable, pagkaubos ng baterya, kakulangan sa charge, power switch sa ilalim, at dumi ng sensor

## Kumpirmahin ang wireless na koneksyon

Hubutin ang receiver nang 10 segundo at isakay muli. Kapag may reset button sa ilalim o sa receiver, pindutin ito. Sa Bluetooth, kumpirmahin ang on sa "Settings > Bluetooth and devices", at kapag hindi lumalabas sa listahan, gawing "Advanced" ang device detection. Kapag hindi pa rin, burahin ang device at idagdag muli. Kapag kahina-hinala ang mismong Bluetooth, isagawa ang troubleshooting at pag-update ng driver ng adapter.

## Tingnan ang kalagayan sa Device Manager

Kapag walang lumalabas na cursor, i-right-click ang Start at buksan ang Device Manager, at tingnan ang "Mice and other pointing devices", "Human Interface Devices", at "Universal Serial Bus controllers". Basahin ang code sa "Device status" ng item na may babala.

- Code 10: hindi maisimula → i-update ang driver
- Code 28: hindi naka-install ang driver → burahin at i-scan muli
- Code 43: huminto pagkatapos iulat ang problema → i-install muli
- Code 22: naka-disable → i-enable

I-update ang driver sa pamamagitan ng "Update driver" o Windows Update, at kapag hindi umayos, i-uninstall pagkatapos ay isagawa ang "Scan for hardware changes". Kapag pareho ang sintomas sa USB device sa pangkalahatan, unang tingnan ang [paraan kapag hindi nakikilala ang USB device](/sns-affiliate-loop/tl/2026/12/15/usb-device-not-recognized/).

## Ihiwalay ang dahilan gamit ang ibang PC o ibang mouse

Subukan ang parehong mouse sa ibang PC. Kapag hindi gumana doon din, ang mismong mouse; kapag gumana, ang panig ng PC. Sa kabaliktaran, subukan ang ibang mouse sa kasalukuyang PC; kapag gumana, ang orihinal na mouse ang sira, kapag hindi, ang panig ng PC. Kapag lumalabas ang cursor ngunit napuputol o tumatalon, kumpirmahin ang bilis ng pointer at "Enhance pointer precision" sa "Settings > Bluetooth and devices > Mouse", at para sa detalye, tingnan ang [artikulo kapag napuputol ang mouse](/sns-affiliate-loop/tl/2026/12/15/mouse-disconnects/). Kapag hindi rin tumutugon ang keyboard, tingnan din ang artikulo kapag hindi nakikilala ang keyboard.

## Buod

- Tingnan muna ang power supply at USB koneksyon, at subukan sa pagkakasunod ng port, walang hub, at baterya
- Sa wireless, tingnan ang muling pagsakay ng receiver, reset, at muling pag-pair
- Husgahan sa code ng Device Manager kung driver o naka-disable
- Ikumpara sa ibang PC o ibang mouse at hiwalayin kung mismong mouse o panig ng PC
- Bago makipag-ugnayan, itala ang sintomas, mga sinubukan, at error code

Kaugnay na pagbabasa: [kapag hindi nakikilala ang mikropono — pagkumpirmahin sa pagkakasunod mula sa input destination, pahintulot, app, at driver](/sns-affiliate-loop/tl/2026/12/15/microphone-not-detected/).

## Mga Sanggunian

- Microsoft Support "Mouse and keyboard problems in Windows": [Pahina](https://support.microsoft.com/en-us/windows/hardware/input-devices/mouse-and-keyboard-problems-in-windows) (Sinuri noong: 2026-12-15)
- Microsoft Support "Change mouse settings": [Pahina](https://support.microsoft.com/en-us/windows/hardware/input-devices/change-mouse-settings) (Sinuri noong: 2026-12-15)
- Microsoft Support "Error codes in Device Manager in Windows": [Pahina](https://support.microsoft.com/en-us/windows/hardware/drivers/error-codes-in-device-manager-in-windows) (Sinuri noong: 2026-12-15)
- Microsoft Support "Fix Bluetooth problems in Windows": [Pahina](https://support.microsoft.com/en-us/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows) (Sinuri noong: 2026-12-15)

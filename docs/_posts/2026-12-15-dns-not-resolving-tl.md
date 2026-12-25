---
layout: post
title: "Paghihiwalay ng Sanhi Kapag Hindi Maisasagawa ang Name Resolution — Kumpirmahin mula sa DNS sa Pagkakasunod"
description: "Kapag hindi maisasagawa ang name resolution, iniaayos ang mga hakbang na ihiwalay ang sanhi sa pagkakasunod ng kung dumadating ba gamit ang IP address, DNS cache, setting ng DNS server, at gilid ng router."
category: network
translation_key: dns-not-resolving
lang: tl
permalink: /tl/2026/12/15/dns-not-resolving/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52012.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

May mga pagkakataong ipinapakita ang "Hindi makita ang server" kahit konektado ang mismong Wi-Fi. Ang pinagsuspetsahan sa oras na ito ay ang DNS na may responsabilidad sa name resolution. Kapag ihihiwalay gamit ang kung makakonekta ba gamit ang IP address, makikita ang lugar ng sanhi.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Kapag hindi maisasagawa ang name resolution, kumpirmahin sa pagkakasunod ng koneksyon sa IP, cache, DNS setting, at router">
<defs><marker id="arr52012" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Kumpirmahin sa IP</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Cache</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. DNS setting</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Gilid ng router</text>
</svg>
<figcaption>Kapag hindi mabuksan sa pamamagitan ng pangalan, makikita sa kung mabubuksan ba nang bilang numero kung problema sa DNS.</figcaption>
</figure>

## Kumpirmahin kung dumadating gamit ang IP address

Una, tingnan kung dumadating sa kabila gamit ang numero ng IP address sa halip na pangalan. Sa Windows, gamitin ang `ping` sa command prompt, at kumpirmahin kung may tugon sa default gateway o DNS server. Ang panimulang punto ay ang pagkumpirma ng kasalukuyang IP address at DNS server gamit ang `ipconfig`. Kapag dumadating gamit ang numero ngunit hindi mabuksan gamit ang pangalan, ang problema ay sa panig ng name resolution, hindi sa linya o Wi-Fi.

## Burahin ang DNS cache

Kapag may natirang lumang resulta ng resolusyon sa cache, maaaring mabigo ang name resolution pagkatapos lamang magbago ang address ng kabila, at iba pa. Sa Windows, maaaring burahin ang DNS client cache gamit ang `ipconfig /flushdns`. Nakasulat din sa paliwanag ng `ipconfig` sa Microsoft Learn ang opsyong ito. Pagkatapos burahin, buksan muli sa browser.

## Subukang hanapin gamit ang pangalan

Kapag ginamit ang `nslookup`, makukumpirma kung ano ang ibinabalik ng DNS server sa tinukoy na pangalan. Sa paliwanag ng `nslookup` sa Microsoft Learn, ipinaliliwanag ang paraan ng pagtatanong sa DNS server. Kapag nagbalik ng resulta tulad ng hindi mahanap ang pangalan o timeout, pagsuspetsahan ang setting o tugon sa panig ng DNS server. Sa troubleshooting ng Google Public DNS din, ginagabayan ang mga hakbang sa pagkumpirma kung dumadating ba ang tanong sa DNS.

## Tingnan ang setting ng DNS server at ang gilid ng router

Kapag awtomatiko ang pagkuha ng IP address, karaniwang ibinibigay din ng router ang DNS server. Kapag may manu-manong DNS setting sa panig ng PC, pansamantalang ibalik sa awtomatikong setting at subukan. Kapag hindi maisasagawa ang name resolution sa anumang device, maaaring maayos sa DNS setting sa gilid ng router o sa pag-restart ng router. Kapag naging masama simula pagkatapos lamang baguhin ang setting, unahin ang pagbabalik ng pagbabagong iyon.

## Ihiwalay ang sanhi mula sa sintomas

| Sintomas | Pagsuspetsahang lugar | Kailangang kumpirmahin |
| --- | --- | --- |
| Hindi mabuksan lamang sa pangalan | DNS cache/Setting | `ipconfig /flushdns`, ibalik sa awtomatikong setting |
| Hindi rin dumadating sa IP | Linya/Wi-Fi | Tugon sa gateway gamit ang `ping` |
| Hindi mabuksan lamang ang isang site | Name resolution ng kabila | Kumpirmahin kung mahahanap gamit ang `nslookup` |
| Hindi mabuksan sa lahat ng device | Gilid ng router | DNS setting at pag-restart |

## Buod

- Kapag hindi mabuksan gamit ang pangalan, una kumpirmahin kung dumadating gamit ang IP address
- Tingnan ang kasalukuyang setting gamit ang `ipconfig`, at burahin ang cache gamit ang `/flushdns`
- Kumpirmahin ang tugon ng DNS server gamit ang `nslookup`
- Kapag nangyayari sa lahat ng device, kumpirmahin ang setting sa gilid ng router at ang pag-restart

Ang pagkumpirma ng mismong linya ay makatutulong ang [paraan ng pagpili ng home internet line](/sns-affiliate-loop/tl/2026/12/09/home-internet-line/), at ang network environment ng buong bahay ay makatutulong ang [home office network sa work-from-home](/sns-affiliate-loop/tl/2026/12/09/home-office-network/).

Basahin din: pagkumpirma kapag hindi makakonekta sa VPN — paghihiwalay sa pagkakasunod ng linya, login information, setting ng application, at komunikasyon sa loob ng kompanya; pagkumpirma kapag hindi sumisindi ang lamp ng LAN cable — pagtingin sa pagkakasunod ng pagkakapasok, port, kable, at setting; paghihiwalay ng delay ng remote desktop — pagtingin sa pagkakasunod ng linya, PC ng kabila, load ng display, at oras; kapag hindi makakonekta sa IPv6 — paghihiwalay ng linya, router, at device; at [pagkumpirma kapag hindi makita ang SSID ng 5GHz — pagkumpirma sa parehong device at router](/sns-affiliate-loop/tl/2026/12/15/wifi-5ghz-invisible/).

## Mga Sanggunian

- Microsoft Learn "ipconfig": [Pahina](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (Sinuri noong: 2026-12-15)
- Microsoft Learn "nslookup": [Pahina](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) (Sinuri noong: 2026-12-15)
- Google for Developers "Troubleshooting | Public DNS": [Pahina](https://developers.google.com/speed/public-dns/docs/troubleshooting) (Sinuri noong: 2026-12-15)

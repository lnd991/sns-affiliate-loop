---
layout: post
title: "Checking whether it's an ONU failure — check power, lamps, and cables in order"
description: "When your fiber connection won't connect, a step-by-step procedure for narrowing down whether it's the ONU itself, a cable, or the line. Covered: restarting the power, what each lamp state means, checking plugs, and who to contact."
category: network
translation_key: onu-outage-check
lang: en
permalink: /en/2026/12/15/onu-outage-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52222.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=onu%20outage%20check&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

The ONU (optical network unit) is the entry device that terminates the fiber cable and gathers your home internet and Hikari Denwa phone service. NTT West also explains that the ONU and home gateway are devices it provides. When the connection drops, you want to blame the ONU, but the cause can be the power, a cable, the line side, or something after the router. Here is the order for checking whether the ONU itself has failed.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When checking for an ONU failure: note the symptoms, check power and lamps, check cable connections, check line outage information, then consult about replacement or repair">
<defs><marker id="arr-onu-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Note symptoms</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-onu-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Power &amp; lamps</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-onu-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Cables</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-onu-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Line info</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-onu-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Replace/repair</text>
</svg>
<figcaption>Check in order from the ONU outward, look at the line-side information, then move on to consulting about repair or replacement.</figcaption>
</figure>

## Start from the ONU's role to decide the scope

The ONU is the "network termination device" that connects to the fiber or telephone line, and the home gateway or router is a separate device beyond it (NTT West). First, note in one sentence: since when, on which device, and what doesn't work. If it's the same on every device, suspect the ONU or the line; if only one device, suspect the device. If only Wi-Fi is affected, it's a problem on the home side of the ONU.

## Check power and lamps first

NTT West advises restarting first. Check that the power plug isn't out or loose, unplug it, wait about ten seconds, and plug it back in. Wait about two minutes for the lamps to stabilize, then check whether it connects. Try one thing at a time and note the results.

Right after power-on, the alarm lamp may light up. NTT West warns that when connecting power to an integrated home gateway, do not unplug or replug the power cord while the alarm lamp is on (about five minutes). Cutting the power during this time may make the device unusable. Lamp meanings differ by model, so check them against the manual.

## Check the fiber and LAN cables

Check that wiring isn't unplugged or loose, and reconnect it. NTT West advises pushing the optical wiring cord, LAN cable, and telephone cord in until they click. The fiber cable coming from the wall and the LAN cable from the ONU to the router have different roles, so check which one is disconnected separately. On the LAN side, comparisons like swapping the cable or trying another port are effective.

## Decide what to do next from the lamp state

What to do next depends on whether the lamps look normal but it doesn't work, or the lamps show an error. NTT West groups lamp states into these three.

| What you see | Possible cause | What to do next |
| --- | --- | --- |
| Off, red, or can't tell | Fiber line, power, or device problem | Check power and wiring; if it doesn't recover, contact support |
| Lit but won't connect | The fiber line may still be alive | Check construction/outage information, settings, and your provider |
| Lit but slow | Congestion, Wi-Fi, device performance | Test with a wired connection, try a different time of day |

Which lamp applies differs by model. Match against the diagram in the manual to identify any off or red lamps.

## Check line-side information and who to contact

If the lamps are lit but it won't connect, NTT West suggests that communication within its own scope is probably fine, and advises checking maintenance information, your device's settings and connection, and the provider's status in that order. NTT East also offers Web113, where you can check your line's connection status from your contract information and book repairs or device replacement 24 hours a day. Check construction/outage information and provider notices separately.

If it won't connect after lightning or a power outage, first try power-cycling (NTT East). If that doesn't help and you suspect the ONU itself, report the fault or contact the fault desk. The ONU is equipment provided by the carrier, so don't disassemble or replace it yourself; follow their instructions. Before calling, having the model number, lamp states, when it happened, the steps you tried, and your line and provider ready makes it go faster.

## Summary

- The ONU is the line's entry point. Split the scope by whether all devices or just one are affected
- Unplug the power for 10 seconds, plug it back in, wait 2 minutes, and check the lamps
- Push cables in until they click; on the LAN side, swap and compare
- If lamps are off or red, contact the carrier; if lit but not connecting, check outage information and settings

Also worth reading: [Checking whether it's a fiber line outage](/sns-affiliate-loop/en/2026/12/15/fiber-line-outage-check/), [Checking whether it's a router failure](/sns-affiliate-loop/en/2026/12/15/router-outage-check/), [Fiber line security check](/sns-affiliate-loop/en/2026/12/15/fiber-line-security-check/)

## References

- NTT West "Internet connection troubleshooting": [Page](https://www.ntt-west.co.jp/trouble/notconnect_selfcheck/) (checked: 2026-12-15)
- NTT West "Setup and troubleshooting support": [Page](https://flets-w.com/user/support/) (checked: 2026-12-15)
- NTT East "Fault desk Web113": [Page](https://web113.ntt-east.co.jp/) (checked: 2026-12-15)
- NTT East "About failures, outages, and disasters": [Page](https://www.ntt-east.co.jp/info/trouble.html) (checked: 2026-12-15)

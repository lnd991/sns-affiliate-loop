---
layout: post
title: "Checking whether it's an optical line outage — narrowing with ONU lamps and maintenance/failure information"
description: "When the optical line won't connect, this procedure narrows down step by step whether it's an in-home ONU or wiring problem, or a carrier or provider outage. It also covers what to do by lamp state and how to read official maintenance and failure information."
category: network
translation_key: fiber-line-outage-check
lang: en
permalink: /en/2026/12/15/fiber-line-outage-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52080.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=fiber%20line%20outage%20check&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When the optical line stops, it's hard to tell whether the cable is bad or the provider is down, and people tend to fiddle with everything. The connection has layers: ONU (optical network unit), router, carrier, provider. If you record the symptom and check in the order of lamps, official information, and a direct-connection comparison, you can separate where to act from where to wait.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Checking for an optical line outage proceeds in the order: record the symptom, ONU lamps, maintenance and failure information, comparison with direct ONU connection, consult and record">
<defs><marker id="arr-fiber-line-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Record symptom</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. ONU lamps</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Official info</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Compare direct</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Consult, record</text>
</svg>
<figcaption>Checking in order from the inside devices to the outside line makes it easier to narrow the range of the cause.</figcaption>
</figure>

## Record the symptom and separate the range

First, note in one sentence "since when, on which device, what can't be done." Where to suspect changes depending on whether it is the whole house or just one device. If the same site opens over your smartphone's mobile connection, the problem is likely on your home side. If it is only one device, check that device's settings or Wi-Fi first. Keep the time and lamp state too.

## Use ONU lamps to split in-home from line side

The ONU has lamps for power, optical line, authentication, LAN, phone and so on, and their meanings differ by model. NTT West's support divides lamp states into three: "lit but not connecting," "lit but slow," and "off, red, or unreadable."

| Lamp state | What it may mean | What to do next |
| --- | --- | --- |
| Lit but not connecting | The optical line may be alive | Check maintenance/failure info, device settings, provider |
| Lit but slow | Congestion, Wi-Fi, device performance | Measure wired, change time slot |
| Off, red, or unreadable | Optical line, power or device abnormality | Check power and wiring, consult the carrier |

The meaning of blinking and colors differs by model, so check the manual.

## Check power and wiring one at a time

NTT West first advises a restart. Unplug the connected device, wait about 10 seconds, plug it back in, and check the connection after a few minutes. Check that cables are not disconnected or loose, and reseat them. The optical cable is thin, so hold the connector and handle it gently; never pull it forcefully. Don't repeat the same step over and over; record the result of each attempt.

## Check maintenance/failure information separately at the carrier and provider

The carrier and the provider are often different companies, and their information is published separately. NTT East publishes notices on failures, outages and disasters, while NTT West publishes maintenance/failure information you can search by region and service. Since information is split among services such as Hikari Cross, Hikari Next and Hikari Denwa, choose the service that matches your contract.

For maintenance/failure information, distinguish maintenance (scheduled work) from a failure, check whether it is being handled or has recovered, and whether your area is included. Just because it isn't listed doesn't guarantee there is no outage. NTT West's page also says "Information may not be posted depending on the maintenance or failure situation." If there are notice emails or RSS, subscribe so you notice changes. How to read this information is also covered in [Procedure for checking whether it's a provider outage](/sns-affiliate-loop/en/2026/12/15/iteration-161-network-provider-outage/).

## Compare with the ONU connected directly by cable

The trick is not to judge from Wi-Fi results alone. Compare the same site through the router and with the ONU connected directly. If direct connection improves it, the router is the issue; if not, the line or the device. NTT West recommends a LAN cable and port of Category 5e or higher for FLET'S Hikari Next, and Category 6A or higher for Hikari Cross. If speed is low, see [What to check when the optical line is slow](/sns-affiliate-loop/en/2026/12/15/fiber-line-slow-speed/), and for suspicion on the router side, [Procedure for checking whether the router is at fault](/sns-affiliate-loop/en/2026/12/15/router-outage-check/) is useful.

## When it is an outage and when it isn't

If there is a posting, check the expected recovery time; switching to another line such as smartphone tethering is also an option. If not, check the device, wiring and settings in order, and if it doesn't recover, consult the provider or carrier. Having these records ready before you call speeds things up.

- The date and time it occurred, and how long the symptom lasted
- Wired or wireless, and which devices are affected
- The ONU and router model numbers, and lamp states
- What you found in official maintenance/failure information, and the steps you tried

## Summary

- Record the symptom and time, and separate whether it's the whole house or one device
- Divide ONU lamps into "not connecting, slow, off or red," and check meanings in the manual
- Try a power restart and reseating the wiring, one at a time
- Check the carrier's and provider's information separately, matching region and service
- Compare with a direct ONU connection; if unresolved, consult with model numbers and history

## References

- NTT West "Troubleshooting Internet Connection Problems": [Page](https://www.ntt-west.co.jp/trouble/notconnect_selfcheck/) (checked: 2026-12-15)
- NTT West "Maintenance and Failure Information": [Page](https://outage.ntt-west.co.jp/info-report/ku010/kU010010/) (checked: 2026-12-15)
- NTT East "About Failures, Outages and Disasters": [Page](https://www.ntt-east.co.jp/info/trouble.html) (checked: 2026-12-15)
- NTT West "Setup and Troubleshooting Support": [Page](https://flets-w.com/user/support/) (checked: 2026-12-15)

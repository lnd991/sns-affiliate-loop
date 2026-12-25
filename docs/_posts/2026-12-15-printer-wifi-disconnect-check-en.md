---
layout: post
title: "Printer Wi-Fi disconnected — start by checking the same network and reconnecting"
description: "When the printer's Wi-Fi drops, check in this order: the printer's power and Wi-Fi display, whether it is on the same network as the PC, restarting the printer, and re-adding the printer in Windows."
category: device
translation_key: printer-wifi-disconnect-check
lang: en
permalink: /en/2026/12/15/printer-wifi-disconnect-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-55005.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=printer%20wifi%20disconnect%20check&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When a printer that printed fine yesterday suddenly cannot be found, it is natural to worry that the Wi-Fi has failed. In practice the cause is often that the printer's Wi-Fi is off, that it is connected to a different network than the PC, or that a single restart fixes it. Check in order.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When the printer's Wi-Fi disconnects, check in the order of power and Wi-Fi display, same network, restarting the printer, and re-adding from the PC">
<defs><marker id="arr55005" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Power &amp; Wi-Fi display</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55005)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Same SSID?</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55005)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Restart the printer</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55005)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Re-add on PC</text>
</svg>
<figcaption>The printer and the PC being on the same network is the condition for being found.</figcaption>
</figure>

## Checking the printer's power and Wi-Fi display

First, check that the printer is on and that the Wi-Fi lamp or display shows it is enabled. Microsoft's support advises checking that the wireless option is on and using the printer's wireless connection test. If the printer shows an error such as a paper jam, an open cover, or low ink or paper, printing cannot happen regardless of the connection, so check that display too. On models that show the network name on the printer's screen, note the name down as well.

## Checking that it is on the same network as the PC

Next, check whether the PC and printer are on the same network. Microsoft's support warns that when the network name (SSID) is split across an access point, a repeater, or multiple routers, the PC must be connected to the same side as the printer. Right after changing a router or SSID, the printer's connection settings may still point at the old name. Compare the Wi-Fi name on the PC with the name shown on the printer.

## Restarting the printer and reconnecting

Turning the printer off and on again can restore the connection. Microsoft's support also lists turning it off, unplugging it, and turning it on again as a general step for printer problems. After the restart, run the wireless connection test if the model has one and check the result. If you restart the router side, restarting the printer first and then reviewing the network side makes it easier to narrow down. Comparing the printer's display before and after the restart tells you when the connection returned and helps you judge whether a settings change is needed.

## Re-adding the printer in Windows

If it is still not found after the restart, remove the printer in Windows and add it again. Go to Settings → Bluetooth & devices → Printers & scanners, remove the target, and choose "Add device" with the printer on and connected to the network. Microsoft's support also walks through checks for when a printer cannot be found. If it still shows as offline after re-adding, check the steps for fixing an offline printer; if it is still not fixed, contact the manufacturer's support.

## Narrowing down from the symptoms

| Symptom | Suspect | What to check |
| --- | --- | --- |
| Printer not found | Wi-Fi display, SSID | Power, wireless display, same network name |
| Shows as offline | Connection state | Restart the printer, re-add |
| Error right before printing | Printer condition | Paper, cover, ink display |
| Lost after changing the SSID | Connection settings | Review the printer's connection target |

## Summary

- Check the printer's power, Wi-Fi display and error display
- Compare whether the PC and printer are on the same network (SSID)
- Restart the printer and check its state with the wireless connection test
- If it is not found, remove it from Windows and add it again

If color shift bothers you, see also [Checking when printer colors look shifted](/sns-affiliate-loop/en/2026/12/15/printer-color-shift/), and if printing itself is slow, [When printing is slow](/sns-affiliate-loop/en/2026/12/15/printer-printing-slow/).

## References

- Microsoft Support "Fix printer connection and printing problems in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-connection-and-printing-problems-in-windows) (checked: 2026-12-15)
- Microsoft Support "Fix printer not found and printer not recognized errors in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-not-found-and-printer-not-recognized-errors-in-windows) (checked: 2026-12-15)
- Microsoft Support "Troubleshooting offline printer problems in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/printer/troubleshooting-offline-printer-problems-in-windows) (checked: 2026-12-15)

---
layout: post
title: "How to choose a USB-C to ExpressCard adapter"
description: "Before buying a USB-C to ExpressCard adapter, how to check six items against the card and PC spec sheets: card shape (/34 or /54), USB mode or PCIe mode, host port, driver and supported OS, power, and price."
category: device
translation_key: usb-c-to-expresscard-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-expresscard-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1362.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20ExpressCard%20%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

You want to read, on today's USB-C-only PC, an ExpressCard you used in an old laptop, camera or measuring instrument — the USB-C to ExpressCard adapter is a candidate for that. But ExpressCard is a standard laid down in 2003, with revisions stopped after the 2009 edition and a period when its spec was removed from the USB-IF site. Adapters and cards are often secondhand or limited-run, and it is not as simple as "it works if the shape fits". Before buying, write out the card you have and the PC port you will use. For card readers in general, see [USB-C card reader](/sns-affiliate-loop/en/2026/12/12/usb-c-card-reader-checklist/); for storage connections, [USB-C to SATA adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-sata-adapter-checklist/).

## What to check before you buy

Once you find a candidate, write the following items in a note and compare the adapter's product description and manual with the spec sheets of the card and PC. Do not fill in unclear items by guessing; ask the seller or card maker.

| Item to check | What to confirm |
| --- | --- |
| Card shape | Whether the ExpressCard is /34 or /54, and which the adapter slot supports |
| Connection mode | Whether the card is USB 2.0 mode or PCIe mode, and whether the adapter supports both or one |
| Supported cards | Whether the card's model number is on the adapter's supported list, and what conditions each use requires |
| Host port | Whether USB mode is enough. For PCIe mode, whether the port can carry PCIe |
| Driver and OS | Whether drivers for the card and bridge chip exist for current OS versions |
| Power | Bus power or external power, and whether it covers the card's consumption |
| Price | The total including unit, cable, power supply, shipping, warranty and return terms |

ExpressCard comes in 34mm-wide /34 and 54mm L-shaped /54. The connector part is 34mm wide for both, but a /54 card physically does not fit a /34 slot. Check whether the adapter slot is /34 only or also supports /54.

Next most important is the connection mode. ExpressCard uses two kinds of signals, PCI Express x1 and USB 2.0, and a card usually uses one of them. If the adapter is "USB mode only", a PCIe-mode card will not be recognized when inserted. Conversely, a PCIe-mode adapter needs a connection on the host side that can carry PCIe (Thunderbolt/USB4 and so on). Do not judge by the USB-C shape alone; compare the "USB"/"PCIe" labels in the product description with the card's model number.

Check supported cards by model number. Even among wired LAN cards, drivers differ by chip; storage cards may be visible with the OS standard driver, while mobile broadband, TV tuners, audio, capture and external GPUs often need a dedicated driver. The ExpressCard standard ended with the 2009 edition, and Apple also ended ExpressCard models in 2012, so new drivers for current OSes are not guaranteed. Look at three things — the card maker's support page (or archive if discontinued), the bridge chip model, and the adapter seller's compatibility table — and check whether they match your OS version and CPU (x64/ARM). Without a signed driver, Windows may install it but not run it.

Power depends on whether the adapter just draws from USB-C, or supports an AC adapter or USB-C PD supply. The ExpressCard standard assumes 1.5V or 3.3V power, and consumption differs by card. Large SSDs, external GPUs and communication cards can become unstable if the adapter's supply is insufficient, so compare the card's consumption with the adapter's power specs.

For price, compare not just the unit price but included cable, power supply, shipping, warranty and return terms. If you already have the card, consider the difference from temporarily using a secondhand ExpressCard-equipped laptop.

## After you buy

When it arrives, first use an empty or test card to confirm that the OS recognizes the adapter itself. Check in Device Manager on Windows, lsusb or lspci on Linux, or System Information on macOS whether it appears as a USB device or a PCIe device. Card drivers may be installed before or after insertion depending on the card, so follow the manual's order. Once recognized, read and write a small file and watch heat and stability. Use safe removal before detaching, and back up data on storage cards beforehand. If it is not recognized, isolate the four causes in order: mode mismatch, host port, insufficient power, driver.

## Summary

- Check the card shape (/34 or /54) and connection mode (USB/PCIe) first
- PCIe mode requires a host port that can carry PCIe (Thunderbolt/USB4 and so on)
- Check driver support at all three levels: card, bridge chip and OS
- Check power and total price, and after purchase test in the order: recognition → test → safe removal

## References

- Wikipedia "ExpressCard" (English): [Page](https://en.wikipedia.org/wiki/ExpressCard) (checked: 2026-12-13)
- Wikipedia "ExpressCard" (Japanese): [Page](https://ja.wikipedia.org/wiki/ExpressCard) (checked: 2026-12-13)

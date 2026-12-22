---
layout: post
title: "Before buying a USB-C serial conversion adapter"
description: "Before buying a USB-C serial conversion adapter, this article organizes six points to match against the connected device's manual: supported standards, chip, pinout, driver, terminal software, and price."
category: device
translation_key: usb-c-to-serial-adapter-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-serial-adapter-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1077.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20%E3%82%B7%E3%83%AA%E3%82%A2%E3%83%AB%20%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Scenarios that need serial connections are not rare in work from home: router setup, microcontroller flashing, logging from measuring instruments. Adapters that convert USB-C to RS-232 or TTL signals look similar, but the standards inside and the chips differ, so you need to check first whether they match the device you connect. If you want to add ports to peripherals, see the pre-purchase checklist for [choosing a USB hub](/sns-affiliate-loop/en/2026/12/12/usb-hub-selection-checklist/); if you will open the device and check the wiring, see the pre-purchase checklist for [precision screwdriver sets](/sns-affiliate-loop/en/2026/12/12/precision-screwdriver-kit-checklist/); for router settings themselves, see the [router settings backup checklist](/sns-affiliate-loop/en/2026/12/12/router-backup-config-checklist/).

## What to check before buying

Once you find candidates, write the following six items in a note, and match them against the connected device's manual or the manufacturer's information pages. Don't fill in unknown items by guessing; confirm with the support desk.

| Check | What to confirm |
| --- | --- |
| Supported standards | Which is the connected device: RS-232, RS-485, RS-422, or TTL, and does the adapter support the same standard? |
| Chip | The conversion chip part number used, and whether support is documented for each OS |
| Pinout | Do the positions of TX, RX, GND match, as do DB9 male/female and the need for crossover connection? |
| Driver | Is the required driver source on the manufacturer's official site, and does it support your OS version? |
| Terminal software | Is there software that can set baud rate, data bits, parity, stop bits, and flow control? |
| Price | Does the unit include a cable or conversion connector, and do you know the total payment including shipping? |

Check "supported standards" first. RS-232 represents signals with positive and negative voltages, while TTL uses 3.3 V or 5 V logic levels, so the two don't connect as is. Which devices you can connect depends on whether the adapter is labeled "RS-232" or "TTL." For the "chip," supported OS and reputation for stability differ by part number, so check not just the product page but the manufacturer's official compatibility table. For "pinout," since some cases need crossover connection swapping TX and RX and others are handled on the device side, check the positions of TX, RX, GND in the manual's wiring diagram. DB9 male/female is another easily mistaken point.

For the "driver," the adapter may not be recognized just by plugging it in. Check first whether you can get one matching your OS and version from the manufacturer's official site. "Terminal software" comes in kinds such as Tera Term, PuTTY, and minicom, and you need one that can match the device's communication settings. For "price," compare including not just the unit price but the included cable, conversion connector, shipping, and return terms.

## After purchase

When it arrives, first, before connecting the serial device, plug only the adapter into the PC and check whether it is recognized as a device. If not, check whether the driver is installed and whether the USB-C port supports data communication. Next, with the device powered off, wire TX, RX, GND as the manual says, and open the terminal software with the same settings as the device, such as baud rate. If text is garbled, suspect the baud rate and parity, and try with flow control off. If it receives but can't transmit, review whether TX and RX are reversed or GND is common. If it doesn't work, check the conversion chip part number and isolate with the official driver and diagnostic tools.

## Summary

- Before buying, match six points against the manual: supported standards, chip, pinout, driver, terminal software, and price
- Check the standard and pinout against the device-side wording and wiring diagram, and decide whether TX/RX crossover is needed
- After purchase, verify in the order of adapter-alone recognition, driver, and communication settings, and for garbled text start by reviewing baud rate and parity

## References

- Consumer Affairs Agency (Japan) "Act against Unjustifiable Premiums and Misleading Representations": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare (Japan) "Guidelines for promoting the appropriate introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)

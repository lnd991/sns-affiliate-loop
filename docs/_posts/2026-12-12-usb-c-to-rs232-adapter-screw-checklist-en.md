---
layout: post
title: "Before buying a USB-C to RS-232 adapter — screw mounting"
description: "Before fixing a USB-C to RS-232 adapter to a device, this article organizes six points to match against device and adapter documentation: the difference between 4-40 UNC and metric screws, male/female combinations, whether locking is needed, screw length, supported OS, and price."
category: device
translation_key: usb-c-to-rs232-adapter-screw-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-adapter-screw-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50164-usb-c-to-rs232-adapter-screw-checklist.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FRS232C%E5%A4%89%E6%8F%9B%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB%2F"
affiliate_advertiser: "楽天市場"
---

RS-232 equipment on your desk, such as for router console work or logging from measuring instruments, is fixed with the screws on either side of the DB9 connector. If the standard or length doesn't match, the screw won't engage, can loosen, or can damage the other side. Here we summarize the order of checks before buying and before mounting. For choosing the whole cable, see the [pre-purchase checklist for USB-C to RS-232 cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for housing and installation, see the [housing and installation checklist for USB-C to RS-232 adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-case-checklist/); for signal direction, see the [guide to reading the pinout on USB-C to RS-232 adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-pinout-checklist/).

## What 4-40 UNC is

The panel side of a D-sub connector generally accepts a #4-40 UNC jack screw. Wikipedia's D-subminiature article also notes that panel-mount connectors have #4-40 UNC jack screws, tightened with a 3/16 inch (about 5 mm) hex socket.

#4-40 UNC is a designation in the Unified Thread Standard (UTS), the inch-series screw standard. Its nominal diameter is 0.1120 inch (about 2.84 mm), with 40 threads per inch, for a pitch of about 0.635 mm.

## Inch screws vs metric screws

The one that looks close is the M3 (3 mm nominal) metric screw. Both have an outer diameter around 3 mm, but the standards differ so they are not interchangeable. 4-40 UNC has a nominal diameter of about 2.84 mm and a pitch of about 0.635 mm, while M3 has a nominal diameter of 3 mm and a pitch of 0.5 mm for common coarse threads; neither the thickness nor the thread spacing matches. Forcing one in crushes the threads and ruins the hole on the other side.

The surest way to tell which standard applies is to check the wording in the device manual or spec sheet. If there is no indication, you can measure with calipers or a pitch gauge, but if in doubt ask the manufacturer.

## Male/female combinations

Besides the pin and socket gender, D-sub connectors have a screw gender. The basic arrangement is a female screw (receiving hole) on the panel side and a male screw (jack screw) on the cable side. If the combination on the adapter side and the device side is reversed, it cannot be fixed as is.

If both sides are male, or both female, insert a male-female conversion standoff or a gender changer. Consider from how often you plug and unplug whether you want thumbscrews you can turn without tools, or a type that needs a screwdriver.

## Do you need locking?

The purpose of screwing is to keep the connector from floating up due to vibration or cable pull. In environments where feet catch the cable or the plug shifts whenever you move things, without locking the communication may drop briefly or errors increase. The screws also stabilize shell contact, so it is worth tightening them for always-on connections.

On the other hand, for applications where you plug and unplug frequently, anything but thumbscrews becomes a chore. Change the form you need depending on whether it stays put or travels.

## Screw length

A screw that is too long bottoms out inside the other side and may touch the internal board or pins and damage them. Too short and the engagement is shallow, so it loosens easily. Before buying, compare the depth of the screw holes on the other side with the length of the screws included with the adapter.

If the length doesn't match, you can adjust with washers or replace with jack screws of a different length. When tightening, the basic rule is to stop if you feel resistance rather than force it.

## Supported OS

Separate from the screws, whether communication works is determined by the built-in USB-serial conversion chip. Representative chips include FTDI, CP210x, CH340, and PL2303, and supported OS and drivers differ by chip. Beyond "Windows supported" on the product page, check the OS name, version, and CPU type (Intel or Apple Silicon) on the manufacturer's official compatibility table using the chip part number. On managed PCs, check beforehand whether you have permission to install the driver.

## Price

Products with screws, isolation, or genuine chips tend to cost more. Don't compare by unit price alone; judge by the total payment including included cables, shipping, warranty, and return terms.

## Pre-purchase checklist

| Check | What to confirm |
| --- | --- |
| Screw standard | 4-40 UNC or M3? Compare with the wording in the manual and spec sheet |
| Screw gender | Do the adapter side and device side mate as male/female? |
| Locking | Is there vibration or cable pull? Thumbscrews or tools required? |
| Screw length | Does it not bottom out? Is it not too short for shallow engagement? |
| Supported OS | Chip part number, OS and version, CPU type, driver permissions |
| Price | Total including unit, accessories, shipping, warranty, and return terms |

## Checks after mounting

1. Power off the device and PC before wiring.
2. Turn the screw by hand and check that it engages with light force. If it gets heavy partway, suspect the wrong standard or excess length and remove it once.
3. Install the driver and check that the adapter is recognized as a COM port.
4. After tightening the screws, match the speed, data length, parity, and flow control to the device side.

As related articles, you can also check the [port configuration checklist for USB-C to RS-232 adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-port-checklist/), the [shield and ground checklist for USB-C to RS-232 adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-shield-checklist/), and the [gender changer checklist for USB-C to RS-232](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-gender-changer-checklist/).

## Summary

- Check in the manual whether the screw standard is 4-40 UNC or M3, and don't judge compatibility by appearance alone
- If the male/female combination is reversed, use a conversion standoff or gender changer
- Match the screw length to the depth on the other side, and stop tightening if you feel resistance
- Check supported OS from the chip part number on the official table, and compare prices including shipping and warranty

## References

- Wikipedia "D-subminiature": [Page](https://en.wikipedia.org/wiki/D-subminiature) (checked: 2026-12-14)
- Wikipedia "Unified Thread Standard": [Page](https://en.wikipedia.org/wiki/Unified_Thread_Standard) (checked: 2026-12-14)
- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-14)
- Microsoft Learn "Communications Resources": [Page](https://learn.microsoft.com/en-us/windows/win32/devio/communications-resources) (checked: 2026-12-14)

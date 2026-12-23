---
layout: post
title: "Before you buy a USB-C to PS/2 adapter"
description: "Before using an old PS/2 keyboard or mouse on a USB-C PC, how to check six items: the device you connect, conversion direction and bidirectional support, supported OS, power, compatibility with old PCs, and price."
category: device
translation_key: usb-c-to-ps2-adapter-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-ps2-adapter-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1255.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20PS%2F2%20%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Connecting a PS/2 keyboard or mouse to a USB-C-only laptop. Or the reverse: connecting USB-C input devices to an old PC with only PS/2 ports. A USB-C to PS/2 adapter bridges the connector difference, but matching shapes alone does not make it work. Write out first the conversion direction, devices, OS, power and compatibility with the old PC. For USB connection basics, see [USB-C to USB-A adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-usb-a-adapter-checklist/); for keyboards, [keyboard layout selection](/sns-affiliate-loop/en/2026/12/12/keyboard-layout-selection-checklist/); for mice, [mouse selection for working from home](/sns-affiliate-loop/en/2026/12/12/mouse-selection-checklist/).

## What to check before you buy

Once you find a product page, write the following six items in a note and compare them with the device manuals. Do not fill in unclear items by guessing; ask the seller or manufacturer.

| Item to check | What to confirm |
| --- | --- |
| Device to connect | Keyboard or mouse. The PS/2 side color (purple/green) and the USB-C side device |
| Conversion direction | USB-C (host) to PS/2 (device), or the reverse. Even if bidirectional, whether both work |
| Supported OS | Which of Windows, macOS or Linux. Whether it also works in BIOS/UEFI |
| Power | Whether it covers the PS/2 side's current draw, and whether external power or a self-powered hub is needed |
| Compatibility with old PCs | Whether the PC is PS/2-only, and whether USB legacy support and USB-C data support exist |
| Price | Passive or active. The total including shipping, accessories and warranty |

## Devices and connectors

The PS/2 connector is a 6-pin mini-DIN, conventionally purple for keyboard and green for mouse. Even with the same pin arrangement, many PCs do not recognize a device in the wrong port. If you want to use keyboard and mouse at the same time, you need two PS/2 ports or a product that supports a splitter. A laptop's combined port may require a splitter.

## Conversion direction and "bidirectional"

Adapters come in passive types that are just wiring, and active types with a chip that converts signals. A passive type works only if the device itself supports both USB and PS/2. To connect an old PS/2-only device to a USB host, you need an active type. Even when labeled "bidirectional", whether it supports both directions, both keyboard and mouse, and simultaneous use are separate questions.

## Supported OS and BIOS

Active types appear as USB HID keyboards and mice, and usually work with standard drivers after the OS boots. In the BIOS/UEFI screen, however, USB HID boot protocol support is needed, and it may work in the OS but not in the BIOS. Some features, such as media keys or the maximum number of simultaneous keys, are lost in conversion, so check the supported OS versions and limitations.

## Power

PS/2 ports supply 5V at a maximum of 275mA. Old keyboards draw current for LEDs, so going through a converter or hub can leave too little. If recognition is unstable, specific keys cause disconnects, or the LEDs are dim, consider a product with external power or a self-powered USB hub.

## Compatibility with old PCs

Connecting USB-C devices to a PS/2-only PC is usually a "reverse" conversion. If the BIOS does not recognize a USB keyboard, PS/2 connection is more reliable. On a PC without USB-C ports, combine with a USB-C to USB-A adapter. PS/2 does not support hot plugging, so connect with the power off, keep the PS/2 side plugged into the adapter, and do insertion and removal on the USB side.

## Price

Passive types are cheap but work with limited devices. Active, bidirectional, and keyboard-and-mouse models cost more. Compare including shipping, included cable, splitter cable, warranty and return terms. Rather than cheapness, choose a product whose compatibility table explicitly lists your combination.

## After you buy

With the power off, connect the PS/2 side to the adapter, then plug the USB-C side into the PC. After booting, test typing and LEDs for a keyboard, or the pointer and clicks for a mouse, and then check whether it also works in the BIOS/UEFI screen. If it is not recognized, isolate with another USB-C port, another OS, another PC. If abnormal heat or disconnects continue, stop using it and contact the seller or support early.

## Summary

- Before buying, write out the device you connect, direction, supported OS, power, and compatibility with old PCs
- Passive types work only with dual-mode devices. Check the scope of "bidirectional" in the manual
- PS/2 does not support hot plugging. Connect with the power off and test in both OS and BIOS

## References

- Wikipedia "PS/2 connector" (Japanese): [Page](https://ja.wikipedia.org/wiki/PS/2%E3%82%B3%E3%83%8D%E3%82%AF%E3%82%BF) (checked: 2026-12-13)
- Wikipedia "PS/2 port": [Page](https://en.wikipedia.org/wiki/PS/2_port) (checked: 2026-12-13)
- USB Implementers Forum "Human Interface Devices (HID) Specifications and Tools": [Page](https://www.usb.org/hid) (checked: 2026-12-13)
- ASCII.jp, Yusuke Ohara "DIN and PS/2 connectors for keyboards and mice": [Page](https://ascii.jp/elem/000/004/196/4196507/) (checked: 2026-12-13)

---
layout: post
title: "Before buying a USB-C to RS-232 adapter — shield and ground"
description: "Before buying a USB-C to RS-232 adapter, this article organizes the procedure for matching against device documentation and wiring diagrams: the role of the shield, connection of the GND pin to shell/shield, ground loops, differences from isolated models, thinking in noisy environments, supported OS, and price."
category: device
translation_key: usb-c-to-rs232-shield-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-shield-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50114-usb-c-to-rs232-shield-checklist.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FRS232C%E5%A4%89%E6%8F%9B%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB%2F"
affiliate_advertiser: "楽天市場"
---

RS-232 equipment is used in work from home too: router console operation, PLC maintenance, logging from measuring instruments, and more. A USB-C to RS-232 adapter seems to work if the signal lines (TX, RX) and GND match, but how the shield and ground are handled changes communication stability. For the basics of the cable type, see the [guide to choosing a USB-C to RS-232 cable](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for comparison with isolated models, see the [pre-purchase checklist for USB-C to RS-232 isolated adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-isolation-checklist/); for GND pin positions, see the [guide to reading the pinout on USB-C to RS-232 adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-pinout-checklist/).

## What a shield is

The shield is the braid or metal foil covering the outside of the signal lines, plus the drain wire that runs along it. It blocks electromagnetic noise from outside and suppresses noise radiated from the signal lines. It is usually connected to the connector's metal shell.

However, the shield is not a "wall that electricity can't pass" but a metal conductor. If there is a potential difference between the grounds of the devices at both ends, the shield becomes one of the paths for that current. The very part meant to prevent noise can become a path that disturbs communication for another reason, which is what makes checking difficult.

## Connection to GND

RS-232 is a signaling method referenced to GND (signal ground). On a DB9 connector pin 5, on DB25 pin 7 is GND, and this is the reference for the PC side and device side.

What to check in the wiring diagram before buying:

| Check | What to confirm |
| --- | --- |
| GND pin | On DB9 pin 5, on DB25 pin 7, is it connected commonly with the device? |
| Shell and GND | Is the connector's metal shell continuous with the GND pin, or independent? |
| Shield connection | Is the shield connected at only one end, or to the shells at both ends? |
| USB-C side | Is the USB-C shell continuous with the RS-232 side's shell or GND? |

Depending on the product, the shield may be tied to the GND pin, connected only to the shell, or cut at one end. Which is correct depends on the device and installation environment, so give priority to the notes in the wiring diagram and the device maker's instructions.

Once it arrives, with the power off, use the tester's continuity mode to check continuity between the GND pin and the shell, and between the shells. If it differs from what you expected, ask the dealer before connecting the device.

## Ground loop

When the PC and RS-232 device are connected to different power systems, a potential difference arises between their grounds. Since RS-232 is referenced to the GND line, this difference drives a current through the GND line or shield. This is a ground loop, and it causes garbled text, communication dropouts, and noise. If the difference is large or a surge is added, it can damage equipment.

If the shield is connected at both ends, it can become a path for this loop. First check the power systems, and if possible connect to outlets on the same system as the first step of isolation.

## Differences from isolated models

A non-isolated model shares GND between the PC and device, and is continuous including the shield. With a short cable and the same power supply it is often sufficient, but under conditions where a loop readily forms it can become unstable.

An isolated model conveys the signal through isolation elements and cuts electrical continuity between the PC side and RS-232 side. Because it cuts the ground loop path with a barrier, it is chosen when separate power supplies, long distances, and noise sources coincide. Even with an isolated model, though, the isolated side needs wiring that matches the device's signal ground reference. Prices differ by product, so compare by the total including isolation, withstand voltage, and connectors.

## Noisy environments

In environments such as the following, check the shield and ground carefully.

- Near noise sources such as motors, inverters, and welding machines
- Long cables, or wiring run parallel to power lines
- Running outdoors, or connecting to equipment in another building or control panel
- Communication drops intermittently and the cause isn't identified

Measures are considered in the order of shortening the cable, moving away from noise sources, organizing shield connection points, using a ferrite core, and choosing an isolated model. Measures against the underlying potential difference or lightning surge are installation-side issues, so consult the equipment maker and an electrical work professional.

## Supported OS

USB serial appears to the OS as a communication resource such as a COM port. Since the driver source and supported OS differ by conversion chip, check not the product page but the chip maker's official compatibility table for the OS and its version, CPU type (Intel or Apple Silicon), and signature guidance. On managed PCs, check the installation rights first too.

## Price

The price varies with the conversion chip, isolation, shield and connector construction, and cable length. Compare by the total payment including not just the unit price but shipping, warranty, and return terms.

## Pre-purchase checklist

- Did you check in the wiring diagram where the device's GND pin (DB9 pin 5, DB25 pin 7) and the shell/shield connect?
- Do you know whether the shield is at one end or both, and whether it is common with the GND pin?
- Are the PC and device on different power systems, far apart, or near noise sources?
- If so, did you include an isolated model among the candidates?
- Did you check the conversion chip part number and supported OS in the chip maker's official table?
- Do you have the tools and procedure to test continuity, shorts, and loopback after arrival?
- Did you compare by the total including shipping and warranty?

## Summary

- The shield prevents noise, but with both ends connected it can become a ground loop path
- Check continuity of the GND pin, shell, and shield with the wiring diagram and a tester
- Consider an isolated model when separate power supplies, long distance, and noise sources coincide
- Check supported OS in the chip maker's official table, and price by the total

## References

- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- TI "RS-232 Glossary and Selection Guide (SLLA607)": [Page](https://www.ti.com/document-viewer/lit/html/slla607) (checked: 2026-12-13)
- TI "Isolation technologies": [Page](https://www.ti.com/en-us/technologies/isolation) (checked: 2026-12-13)
- Microsoft Learn "Communications Resources": [Page](https://learn.microsoft.com/en-us/windows/win32/devio/communications-resources) (checked: 2026-12-13)
- USB Implementers Forum (USB-IF): [Page](https://www.usb.org/) (checked: 2026-12-13)

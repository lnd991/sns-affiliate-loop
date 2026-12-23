---
layout: post
title: "How to choose a USB-C to JTAG adapter"
description: "Before buying a USB-C to JTAG adapter, how to check the supported signal lines and standard, voltage level, pinout, drivers and software, target chips, and total price against the device manual."
category: device
translation_key: usb-c-to-jtag-adapter-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-jtag-adapter-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1104.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20JTAG%20%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

There are times when you handle a JTAG port from the PC — debugging a board, flashing a microcontroller, configuring an FPGA. A USB-C to JTAG adapter is a small board that converts USB signals to JTAG lines such as TCK, TMS, TDI and TDO. They look similar but differ in supported voltage, pin order and usable software. If you want more USB ports, see [USB hub selection](/sns-affiliate-loop/en/2026/12/12/usb-hub-selection-checklist/); if you connect by another method, [USB-C to SPI adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-spi-adapter-checklist/).

Write out the JTAG connector names, operating voltage, connector pin count and pin-1 position from the device manual or the board silkscreen. Line them up with the candidate's spec sheet and mark the items that do not match. Do not fill in unclear items by guessing; check with the manufacturer's support.

## What to check before you buy

| Item to check | What to confirm |
| --- | --- |
| Supported standard | Which IEEE 1149.1 (JTAG) signals you use (TCK, TMS, TDI, TDO, and TRST/SRST if needed), and whether the adapter exposes them |
| Voltage level | Whether the target's I/O voltage (1.8V, 2.5V, 3.3V and so on) matches the adapter's VREF/VTREF input and I/O range, and whether level conversion is needed |
| Pinout | Whether the connector standard and pin count (10, 14, 20 pin and so on) match, and whether the pin-1 mark, notch orientation and included cable wiring agree |
| Drivers/software | Whether a driver is provided for each OS, and whether OpenOCD, vendor tools or sample config files exist |
| Supported chips | Whether the target CPU core or FPGA, or the chip you will debug, is in the adapter and software compatibility table |
| Price | Compare the total including shipping, customs and whether a cable is included |

Voltage level is especially easy to overlook, and if the target runs at 3.3V while the adapter only handles 5V, it may destroy the device. Look for the "VREF" or "target voltage" row in the spec sheet, and decide whether you can feed the target's supply voltage in, or whether you assume a level-conversion board. The same goes for pinout: even if the connector shape matches, TDI and TDO are sometimes swapped, so check against the wiring diagram.

## After you buy

When it arrives, first connect it to the PC without the target device, and check whether the device name and VID/PID are recognized as specified. Next, with a tester, check continuity between VREF and GND and measure the voltage on each signal line, confirming the state before powering the target. For the first connection, set TCK to a low frequency (a few kHz), and check in the software log whether the scan chain is detected and whether the chip ID code matches the manual. If it does not work, suspect in order: TDI/TDO mix-up, TCK/TMS swap, common GND connection, and whether the target is powered.

## Summary

- Before buying, check the JTAG signals you need, voltage level, pinout, drivers, supported chips and total price against the manual
- A voltage mismatch can damage the device, so decide first on the VREF range and whether level conversion is needed
- When it arrives, test in order: recognition, voltage measurement, scan chain detection at a low clock. Suspect swapped signal lines

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations and related rules": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting appropriate telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)

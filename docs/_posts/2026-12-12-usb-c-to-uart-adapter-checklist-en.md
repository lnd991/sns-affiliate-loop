---
layout: post
title: "Before buying a USB-C to UART conversion adapter"
description: "Before buying a USB-C to UART conversion adapter, this article organizes six points to match against the connected device's manual: the difference between TTL and RS-232, voltage levels, pinout, driver, flow control, and price."
category: device
translation_key: usb-c-to-uart-adapter-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-uart-adapter-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1101.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20UART%20%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When exchanging data between a PC and a microcontroller board, measuring instrument, or router console, you use an adapter that converts USB to UART (serial). Even if the connector shape fits, mismatches in signal type, voltage, pin order, or driver can mean it doesn't work after it arrives. First, write out the voltage and pin roles in the other device's manual. For USB connection basics, see the pre-purchase checklist for [choosing a USB hub](/sns-affiliate-loop/en/2026/12/12/usb-hub-selection-checklist/); for cables, see the pre-purchase checklist for [USB-C cables](/sns-affiliate-loop/en/2026/12/11/usb-c-cable-checklist/); for switching devices, see the pre-purchase checklist for [choosing a USB switch](/sns-affiliate-loop/en/2026/12/12/usb-switch-selection-checklist/).

## What to check before buying

Once you find candidates, write the following six items in a note, and match them against the product page or manual. Don't fill in unknown items by guessing; ask the seller or manufacturer.

| Check | What to confirm |
| --- | --- |
| Supported standards | Is it TTL (logic level) or RS-232 (about ±12 V), does it match the other side's signal type? |
| Voltage level | Is the other side 3.3 V or 5 V, is VCC supply needed? |
| Pinout | The order of TX, RX, GND, VCC, and whether TX and RX are crossed |
| Driver | Chip name and whether drivers for Windows/macOS/Linux exist |
| Flow control | Does the device use RTS/CTS, or is software control enough? |
| Price | Included jumper wires and pin headers, total including shipping |

Supported standards: the key point is that even with a UART name, the output isn't necessarily TTL level. Most USB-to-UART adapters output 3.3 V or 5 V logic signals, but USB-to-RS-232 adapters output about ±12 V on a DB9 connector. Connecting RS-232 directly to a microcontroller's UART causes failure, so don't confuse them.

Voltage level: check in the manual whether the other side is 3.3 V or 5 V. Feeding 5 V into a 3.3 V board can damage it. For switch jumpers, check whether both the signal and VCC change. If the other side is self-powered, connect only TX, RX, GND and do not connect VCC.

Pinout: basically connect the adapter's TX to the other side's RX, RX to the other side's TX, and GND to GND. Wire after checking in the manual which side the TXD/RXD labels are from.

Driver: check the chip name (FTDI, CP210x, CH340, PL2303, etc.) and supported OS on the product page. Even with the same shape, support differs by OS, and macOS or Windows may need an additional driver.

Flow control: check whether the product has RTS/CTS wiring. An adapter with only 4 pins cannot use hardware flow control. If you want automatic reset when flashing, also check whether DTR/RTS are brought out.

Price: compare including not just the unit price but included jumper wires and pin headers, shipping, warranty, and return terms.

## After purchase

When it arrives, insert the adapter alone and see whether it appears as a serial port in the device list. Short TX and RX with a jumper wire and check whether input in the terminal comes back unchanged (loopback); this isolates wiring and driver. Before connecting to the other side, measure the signal voltage with a tester and confirm the expected 3.3 V or 5 V. Start the connection with GND, and don't connect VCC to a self-powered device. If not recognized, change the cable or port, and review the port number and baud rate too. If you suspect an initial defect, contact the return terms and support desk early.

## Summary

- Before buying, match six items against the manual: TTL or RS-232, voltage level, pinout, driver, flow control, and price
- Don't feed 5 V into a 3.3 V device. Don't connect VCC on self-powered equipment
- After purchase, verify in the order of port recognition, loopback, and voltage measurement before connecting

## References

- Consumer Affairs Agency (Japan) "Act against Unjustifiable Premiums and Misleading Representations": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare (Japan) "Guidelines for promoting the appropriate introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)

---
layout: post
title: "Before buying a USB-C to TTL conversion adapter"
description: "Before buying a USB-C to TTL conversion adapter, this article organizes six points to match against the connected device's manual: voltage selection, pinout, chip, driver, isolation, and price."
category: device
translation_key: usb-c-to-ttl-adapter-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-ttl-adapter-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1112.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20TTL%20%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

There are situations where you want to output TTL-level signals from a USB-C port: flashing microcontroller boards, router console operation, sensor logging. TTL is a method of communicating with 3.3 V or 5 V logic voltages, and even though it is also "serial," the way voltages are conceived differs from RS-232. First, write out the voltage and pin roles from the manual. For the difference in signaling, see the [pre-purchase checklist for USB-C to UART conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-uart-adapter-checklist/); for choosing including RS-232, see the [pre-purchase checklist for USB-C serial conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/); if you want more USB ports, see the [pre-purchase checklist for choosing a USB hub](/sns-affiliate-loop/en/2026/12/12/usb-hub-selection-checklist/).

## What to check before buying

Once you find candidates, write the following six items in a note, and check them side by side with the product page and the device manual. Ask about any item you don't understand.

| Check | What to confirm |
| --- | --- |
| Voltage selection | Is the other side 3.3 V or 5 V, can the adapter's output voltage be switched? |
| Pinout | The order of TX, RX, GND, VCC, and whether TX and RX are crossed |
| Chip | Conversion chip part number, and whether support per OS is documented |
| Driver | Can you get one matching your OS version from the official site? |
| Isolation | Isolated or non-isolated, are the other side and the power system separate? |
| Price | Included jumper wires and pin headers, total including shipping |

Check voltage selection first. Feeding a 5 V signal into a 3.3 V board can damage it, so match the logic voltage in the manual with the adapter setting. On products with a switch jumper, check whether it changes not just the signal but also the VCC voltage. If the other side is self-powered, connect only TX, RX, GND and do not connect VCC.

Pinout: basically connect the adapter's TX to the other side's RX, RX to the other side's TX, and GND to GND. Wire after checking in the manual which side the board's silkscreen labels are from. Chip: required OS and driver differ by part number, such as FTDI, CP210x, CH340, PL2303. Check the part number in the manufacturer's official compatibility table.

Driver: it may not be recognized immediately when plugged in. Check first whether you can get a signed driver from the official site for each of Windows, macOS, and Linux. Isolation: an isolated type separates the grounds of the PC and the other side, making it easier to avoid trouble from potential differences and noise, but it costs more. If the other side shares the power system and the wiring is short, a non-isolated type suffices, but when the other side has its own power supply, include an isolated type among the candidates.

Price: compare including not just the unit price but included jumper wires, pin headers, conversion connectors, shipping, warranty, and return terms.

## After purchase

When it arrives, insert the adapter alone without connecting the other side, and see whether it appears as a serial port. Short TX and RX with a jumper wire and check whether input in the terminal comes back unchanged (loopback); this isolates wiring and driver. Before connecting to the other side, measure with a tester whether the signal voltage is the expected 3.3 V or 5 V. Start the connection with GND, and don't connect VCC to a self-powered device. For garbled text check the baud rate and parity; if not recognized, review the cable, port, and driver version. If you suspect an initial defect, contact the return terms and support desk early.

As related articles, you can also check the [guide to choosing a USB-C to LIN conversion adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-lin-adapter-checklist/), the [guide to choosing a USB-C to JTAG conversion adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-jtag-adapter-checklist/), and the [guide to choosing a USB-C to CAN FD conversion adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-can-fd-adapter-checklist/).

## Summary

- Before buying, match six items against the manual: voltage, pinout, chip, driver, isolation, and price
- Don't feed 5 V into a 3.3 V device. Don't connect VCC on self-powered equipment
- After purchase, verify in the order of port recognition, loopback, and voltage measurement before connecting

## References

- Consumer Affairs Agency (Japan) "Act against Unjustifiable Premiums and Misleading Representations": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare (Japan) "Guidelines for promoting the appropriate introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)

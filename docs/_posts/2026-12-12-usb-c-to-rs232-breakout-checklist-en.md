---
layout: post
title: "Before buying a USB-C to RS-232 breakout board"
description: "Before buying a breakout board that extracts RS-232C from USB-C and lets you wire it to a terminal block or header, this article summarizes six points to match against the connected device's manual: how terminals are brought out, pin labeling, combining with jumper wires, DCE/DTE switching, supported OS, and price."
category: device
translation_key: usb-c-to-rs232-breakout-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-breakout-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9040.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20%E3%83%96%E3%83%AC%E3%82%A4%E3%82%AF%E3%82%A2%E3%82%A6%E3%83%88&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

RS-232C equipment is still used in work-from-home environments: router console operation, logging from measuring instruments, controlling PLCs and old machine tools, and more. A breakout board that converts USB-C to RS-232C and brings pins out to a terminal block or header is easier to rewire than an all-in-one cable, but pin labeling and how pins are brought out differ by product. First decide the device you will connect. For the differences from the adapter type, see the [pre-purchase checklist for USB-C to RS-232 conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-checklist/); for comparison with the cable type, see the [pre-purchase checklist for USB-C to RS-232 cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for the difference in signal type, see the [pre-purchase checklist for USB-C to TTL conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-ttl-adapter-checklist/); for the idea of crossover connections, see the [pre-purchase checklist for USB-C to RS-232 null modem adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-null-modem-checklist/).

## What to check before buying

Once you have narrowed down candidates, write the following six items in a note, and check them side by side with the device manual and the board's wiring diagram. Don't guess at items you can't fill in; ask the dealer or manufacturer.

| Check | What to confirm |
| --- | --- |
| How terminals are brought out | Only TX, RX, GND, or also RTS, CTS, DTR, DSR, DCD, RI? Terminal screws or pin header, pitch, and whether screws are provided |
| Pin labeling | Are the terminal names referenced to the host (PC) side or the device side? DB9 male/female, pin 5 GND, whether straight or crossover is noted |
| Combining with jumper wires | If you plan to use jumper wires, the pin spacing, wire gauge, how many you need, whether grounds can be common |
| DCE/DTE switching | Is the connected device a modem (DCE) or terminal (DTE)? Are there switching jumpers or a switch on the board, does it support null modem wiring? |
| Supported OS | Chip part number, Windows/macOS/Linux compatibility table, Apple Silicon or ARM drivers, signed drivers |
| Price | Does the unit include a USB cable or conversion connector? Total payment including shipping, duties, returns, and warranty |

"How terminals are brought out" is decided by the signal lines you use. For just sending and receiving characters, TX, RX, and GND are enough, but devices using flow control need RTS and CTS, and if you want to see device status you also need DTR, DSR, DCD, and RI. Avoid boards to which you can't add control lines later. For "pin labeling," the same "TX" can mean transmit as seen from the PC or transmit as seen from the device, which reverses the meaning. Cross-check with the wiring diagram and the pin numbers on the device connector.

For "combining with jumper wires," check whether the pin header spacing (commonly 2.54 mm) matches the jumper wires you have. Do the wiring with the power off, decide beforehand whether to cross TX and RX or connect them straight, and always make GND common. Directly connecting RS-232C voltages to TTL equipment can damage it, so never connect equipment with different signal types using only jumper wires.

For "DCE/DTE switching," the direction of TX and RX changes depending on which side the device is. If the board has a switching jumper or switch you don't have to change the wiring, but check the setting direction in the wiring diagram. For "supported OS," follow the manufacturer's compatibility table from the chip part number, and see whether there is a driver that matches your OS version and CPU type. For "price," compare including not just the unit price but accessories, shipping, and return terms.

## Checks after it arrives

First, without connecting any device, plug only the board into the PC and check whether it is recognized as a device and whether a COM port name is added (Windows COM number, macOS `/dev/cu.*`, Linux `/dev/ttyUSB*`, etc.). Next, in your communication software, short TX and RX and check whether the characters you send come back unchanged (loopback). When connecting a device, power it off, wire it, and set the baud rate, data bits, parity, stop bits, and flow control to the same values as the device. If text is garbled, check the baud rate and parity; if only transmission fails, check the TX/RX swap and GND.

## Summary

- Before buying, match six points against the wiring diagram: how terminals are brought out, pin labeling, jumper wires, DCE/DTE, supported OS, and price
- Decide from the device manual first whether TX, RX, and GND are enough or control lines are needed
- When it arrives, test recognition of the board alone and loopback, then align the communication settings with the device

## References

- Nanjing Qinheng Microelectronics (WCH) "CH341": [Page](https://www.wch-ic.com/products/CH341.html) (checked: 2026-12-13)
- Texas Instruments "MAX3232 RS-232 Transceiver": [Page](https://www.ti.com/product/MAX3232) (checked: 2026-12-13)

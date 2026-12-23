---
layout: post
title: "Before buying a USB-C to RS-232 null modem cable"
description: "Before buying a null modem (crossover) cable, this article organizes six points to match against the connected device's manual and product specs: choosing between cable type and adapter type, TX/RX crossover wiring, whether 3 wires are enough or control lines are needed, DB9 male/female combinations, conversion chip and supported OS, and price."
category: device
translation_key: usb-c-to-rs232-null-modem-cable-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-null-modem-cable-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50127-usb-c-to-rs232-null-modem-cable-checklist.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FRS232C%E5%A4%89%E6%8F%9B%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB%2F"
affiliate_advertiser: "楽天市場"
---

RS-232 equipment is used in work from home too: router console operation, logging from measuring instruments, PLC maintenance, and more. USB-C to RS-232 null modem cables differ by product even when they are all "crossover": some swap only TX and RX, some cross or loop back control lines, and the ends may be male or female. For cables in general, see the [pre-purchase checklist for USB-C to RS-232 cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for the adapter type of null modem, see the [pre-purchase checklist for USB-C to RS-232 null modem adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-null-modem-adapter-checklist/); for telling DTE/DCE apart, see the [guide to telling DTE and DCE apart with USB-C to RS-232 adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-dte-dce-checklist/).

## Cable type vs adapter type

The cable type is a single product from a USB-C plug to a DB9 connector. With fewer connection points, the wiring and length are fixed per product, and the advantage is that the pin mapping is less likely to change due to parts inserted in between. The adapter type is a short USB-C to DB9 conversion part, to which you add a commercially available DB9 null modem cable or gender changer. It is easy to rearrange length and male/female later, but each added connection point can change the wiring, so you have to track the final pin mapping yourself.

You decide between them on three points: whether it fits the connector of the device directly, whether the necessary control lines are wired, and whether you can secure the needed length. For use near the device, an all-in-one type with fewer conversion parts suits; if you want to change the layout, the rearrangeable adapter type does. For both, check the product's wiring diagram and note the final wiring including every part inserted in between.

## Checking the crossover wiring

RS-232 is a standard premised on connecting DTE (such as a PC) and DCE (such as a modem), and this combination needs only straight wiring. When connecting DTE to DTE, such as PC to PC or device to device, the null modem (crossover) swaps transmit and receive. It is different from a LAN crossover cable, and the wiring method is not standardized.

The main DB9 signal assignments are:

| Signal | DB9 pin | Handling in a null modem |
| --- | --- | --- |
| DCD | 1 | Some products cross or loop it back |
| RxD (receive) | 2 | To the peer's TxD |
| TxD (transmit) | 3 | To the peer's RxD |
| DTR | 4 | Some products cross or loop it with DSR |
| GND | 5 | Common as is |
| DSR | 6 | Some products cross or loop it with DTR |
| RTS | 7 | Some products cross or loop it with CTS |
| CTS | 8 | Some products cross or loop it with RTS |

The basics are swapping pins 2 and 3 and making pin 5 common. On DB25 devices, pin 2 is TxD, pin 3 is RxD, and pin 7 is GND, so don't apply the numbers directly; check the signal names in the pin assignment table. Whether control lines are crossed or looped back on each connector side also differs by product, and this can be the cause of communication stopping partway.

## 3 wires, or control lines too?

The simplest is 3 wires: TX, RX, and GND. Many devices work with this for just sending and receiving characters, and it also suits devices with flow control "None" or XON/XOFF. On the other hand, devices that require RTS/CTS or DTR/DSR/DCD need a type that crosses or loops back the control lines. Check the device's flow control settings and align them with the cable's wiring. RS-232 signal lines are not a power supply, so for devices that draw current from DTR or RTS, also check that the cable doesn't send voltage to the device.

## Male/female combinations

DB9 comes in male (pins) and female (sockets). By the standard, DTE is male and DCE female, but implementations differ by device. Null modem cables come in female-female, male-female, and male-male combinations, so check on the actual product whether both ends fit the device sockets. If not, insert a gender changer, but conversion can also change the TX/RX mapping, so check the post-conversion wiring in the specs too. For stationary use, also check whether there are screws and their orientation.

## Conversion chip and supported OS

The USB-C side is only the shape; inside are a USB-serial conversion chip and, for RS-232 output products, a line driver. Chips include FTDI, Silicon Labs (CP210x), Prolific (PL2303), and WCH (CH340/CH341), and Windows/macOS/Linux support differs by part number. The OS sees it as a COM port (Windows), `/dev/cu.*` (macOS), or `/dev/ttyUSB*` or `/dev/ttyACM*` (Linux). Support may hinge on whether macOS is Intel or Apple Silicon, the Windows driver signature, or the presence of an in-kernel Linux driver, and drivers come from the chip maker's official source. Compatible or counterfeit products may stop being recognized by the genuine driver after an OS update. Some inexpensive products output at TTL levels instead of true RS-232 voltage, so check the "RS-232" label and part number. Also check in the PC's specs whether the USB-C port supports data communication rather than charging only.

## Price

Compare by the total including not just the unit but conversion connectors, gender changers, shipping, return terms, and warranty. Price also varies with length, isolation, and control-line support. Prefer products that clearly state the part number, wiring diagram, and driver source, and judge by the spec sheet rather than assuming a particular product or price.

## Pre-purchase checklist

- Do you know whether the device you connect is DTE or DCE, and whether you need straight or null modem?
- Do the connectors at both ends (DB9/DB25, male/female) fit the device?
- Did you check in the device settings whether 3 wires are enough or RTS/CTS and DTR/DSR/DCD are needed?
- Do you understand the final wiring including whether it is cable type or adapter type and any parts inserted in between?
- Do you know the conversion chip part number and support for your OS and CPU (Apple Silicon, etc.)?
- Is it true RS-232 output, and isolated if needed?
- Did you compare by the total including conversion parts, shipping, returns, and warranty?

## After purchase

First, plug it into the PC without connecting a device, and check that it is recognized as a serial port. Next, short TX and RX on the other end of the cable (pins 2 and 3 on DB9) and check whether characters sent from the terminal come back, isolating the cable alone (local echo and flow control off). When connecting a device, power it off, wire it, and set the baud rate, data bits, parity, stop bits, and flow control to the same values as the device. For garbled text, check the baud rate and parity; if only transmission fails, check the TX/RX swap and common ground; if it stops partway, review the control-line wiring.

## Summary

- Cable type has fewer connection points, adapter type is easier to rearrange. Choose by understanding the final wiring
- The basics are swapping pins 2 and 3 and making pin 5 common; control-line handling differs by product
- Whether 3 wires are enough is decided by the device's flow control settings; check male/female, chip and OS support, and the total price before buying

## References

- Wikipedia "Null modem": [Page](https://en.wikipedia.org/wiki/Null_modem) (checked: 2026-12-13)
- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
- Silicon Labs "CP210x USB to UART Bridge VCP Drivers": [Page](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (checked: 2026-12-13)

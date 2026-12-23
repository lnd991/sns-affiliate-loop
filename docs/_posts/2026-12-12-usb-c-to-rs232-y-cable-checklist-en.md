---
layout: post
title: "Before buying a USB-C to RS-232 Y cable (splitter)"
description: "Before buying a Y cable that splits RS-232 from USB-C into two connectors, this article organizes six points to match against the connected devices' manuals and product specs: whether the split is passive or two-port, whether two devices can be used at once, whether TX or RTS collide, when only one side is used, conversion chip, and price."
category: device
translation_key: usb-c-to-rs232-y-cable-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-y-cable-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9055.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20Y%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

RS-232 equipment is used in work from home too: router consoles, measuring instrument logs, PLC maintenance, and more. A USB-C to RS-232 Y cable splits one connector into two, but internally they divide into "one that puts one conversion chip's signal in parallel onto two connectors" and "one with two independent serial ports." First decide what you will use at the same time. For cables in general, see the pre-purchase checklist for [USB-C to RS-232 cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for crossover wiring, see the pre-purchase checklist for [USB-C to RS-232 null modem cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-null-modem-checklist/); for conversion adapters, see the pre-purchase checklist for [USB-C serial conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/).

## What to check before buying

Once you have narrowed down the candidates, note the following six items and check them against the device manuals and product spec sheets. For items you cannot fill in, do not guess; ask the retailer or manufacturer.

| Check | What to confirm |
| --- | --- |
| Type of split | Passive split (one chip shared by two connectors) or two independent ports? |
| Two devices at once | Do the two devices need separate COM ports? Don't communicate simultaneously with a one-port product |
| Signal collision | Are the TX, RTS, DTR of the two devices connected to the same line? Check the wiring diagram |
| Using only one side | Will you leave one side unconnected, or use a switch to use one at a time? Does the unconnected connector cause problems? |
| Chip | Part number, number of channels, driver source, supported OS, maximum baud rate, isolation |
| Price | Total including unit, conversion connectors, shipping, returns, warranty. Compare by whether it works as two ports |

## What a Y cable is for

A Y cable is a three-ended cable that splits one connector into two; for RS-232 it is intended for connecting one PC to two devices, or two PCs to one device. In either direction the lines are shared. USB-C is only the shape; inside are a USB-serial conversion chip and an RS-232 driver, and the OS sees it as a virtual COM port. The Y cable itself does not add ports.

## Whether two devices can be connected at once

You can use two devices at once only when there are two independent COM ports and the TX, RX, and control lines of each port are separate. In effect you choose a two-port USB serial adapter. With products that show only one port, the data of the two devices converges on the same UART, and one side's response reaches the other, so simultaneous communication is not possible.

## Signal collision

RS-232 assumes one-to-one connections and does not define multipoint connections. Each signal line is driven by one output, and TX keeps outputting the mark voltage even when not sending. If you connect two TX lines with a Y, the two outputs push against each other even when no data is being sent; if one is positive and the other negative, excessive current flows, the voltage becomes indeterminate, and data is corrupted. It can be shared if there is a mechanism to disconnect from the line when not in use, like tri-state outputs, but ordinary RS-232 devices do not have that.

RS-232 drivers are supposed to be designed to withstand shorts, but not all devices follow the standard, so damage cannot be ruled out entirely. The same goes for RTS and DTR, which can lead to flow control malfunctions or back-feeding devices that draw power from these lines. Because GND is made common, devices connected to different power circuits can form a ground loop. If isolation is needed, choose an isolated converter.

## When only one side is used

If you don't use two devices at once but switch one at a time, you can use just one side connected. Only one output drives the shared line, so it works as an ordinary cable. The premise is to leave the other side unconnected and not keep both connected at once. Switching is done with an A/B switch or by unplugging with the power off. If the two connectors differ in shape, such as DB9 and DB25 or male and female, using only one is safer than a conversion connector.

## Chip

USB-C-side conversion chips include FTDI, Silicon Labs, Prolific, and WCH, and the part number and channel count determine whether it is two ports or one. Even if the product says "2 ports," check in Device Manager or `/dev` whether two COM ports are added. Get drivers from the chip maker's official source, and check Windows signatures, macOS Intel/Apple Silicon, and Linux kernel support. Maximum baud rate, flow control, and isolation also differ by part number. Compatible or counterfeit products may stop being recognized after an OS update.

## Price

A passive split is inexpensive but not suited to using two devices at once. A two-port product costs more but lets you use two devices simultaneously. Compare by the total including not just the unit but conversion connectors, shipping, returns, warranty, and isolation, and judge by the usable port count. Choosing on cheapness alone and later re-buying a two-port product ends up costing more.

## Summary

- Only products with two independent ports can use two devices at once. Sharing TX with a one-port product causes collisions
- Using only one side, or switching one at a time, is possible. Check the chip, supported OS, and price by the total

## References

- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
- Wikipedia "Y-cable": [Page](https://en.wikipedia.org/wiki/Y-cable) (checked: 2026-12-13)
- Wikipedia "Three-state logic": [Page](https://en.wikipedia.org/wiki/Three-state_logic) (checked: 2026-12-13)
- Wikipedia "USB-to-serial adapter": [Page](https://en.wikipedia.org/wiki/USB-to-serial_adapter) (checked: 2026-12-13)
- Wikipedia "Serial cable": [Page](https://en.wikipedia.org/wiki/Serial_cable) (checked: 2026-12-13)

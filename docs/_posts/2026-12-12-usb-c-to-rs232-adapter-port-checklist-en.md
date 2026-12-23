---
layout: post
title: "Before buying a USB-C to RS-232 adapter — port configurations"
description: "Six points to match against the devices you connect and the adapter specs: single-port vs multi-port, COM numbers per port, caveats when going through a hub, simultaneous use, supported OS, and price."
category: device
translation_key: usb-c-to-rs232-adapter-port-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-adapter-port-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50146-usb-c-to-rs232-adapter-port-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=RS232C%E5%A4%89%E6%8F%9B%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Using a USB-C to RS-232 adapter for router console connections, PLC maintenance, logging from measuring instruments, and so on also happens in a work-from-home environment. Port configuration seems like "plug it in and it works," but connecting several devices at once can trip over mismatched COM numbers or an underpowered hub. For choosing the adapter itself, see the [pre-purchase checklist for USB-C to RS-232 conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-checklist/); for cable-type products, see the [pre-purchase checklist for USB-C to RS-232 cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for how to install the driver, see the [driver installation checklist for USB-C to RS-232 adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-driver-install-checklist/).

## The six points to check in a port configuration

Once you have narrowed down candidates, write the following six items in a note, and check them side by side with the device manual and the adapter's spec sheet. Don't guess at items you can't fill in; ask the manufacturer or dealer.

| Check | What to confirm |
| --- | --- |
| Number of ports | How many devices you connect at once, whether that will grow, whether to use several single-port models or a multi-port model |
| COM numbers | Does each port show a separate COM number, can numbers be fixed or changed, does the software specify a number? |
| Through a hub | Is bus power enough, is a self-powered hub needed, does the USB-C port support data communication? |
| Simultaneous use | Which software opens which port at the same time, total communication speed, are you opening one port from several programs? |
| Supported OS | Does the conversion chip's driver support the OS and version you use? |
| Price | Price per port, included cable, conversion connectors, shipping, returns, total payment including warranty |

**Number of ports** is decided from how many devices you connect at once. A single-port model assumes one device at a time; if you switch among several devices, you still have to swap plugs. A multi-port model consolidates everything into one cable, but it is not always cheaper, so compare a single-port model plus a hub against it in terms of price per port, installation space, and cable routing.

**COM numbers** are assigned by the OS to each port. On Windows you can check them under "Ports (COM & LPT)" in Device Manager, and in some cases change them from the advanced settings in properties. Assignment differs by OS and driver, so check on the actual screen. Keeping the same USB port tends to preserve the number, while plugging into a different hub or port can change it. If your software specifies a fixed COM number, decide the connection order and ports and write them down. Multi-port models are often assigned consecutive numbers, so watch for gaps too.

**Through a hub**, a bus-powered hub may not supply enough power, making recognition unstable or the connection drop mid-way. Isolated and multi-port models draw more power, so use a self-powered hub and don't stack several hubs. Also confirm in the PC's specs that the USB-C port supports data communication rather than charging only.

**Simultaneous use**: note that one COM port cannot be opened by several programs at the same time. A second program will fail with "in use." If you want to use a settings screen and logging at the same time, split the ports or consolidate the functions into one program. If you run several high-speed (baud rate) ports at once, test whether data is dropped and whether flow control is needed.

**Supported OS**: check the conversion chip's part number, then the versions of Windows, macOS, and Linux you use on the manufacturer's compatibility table. macOS support may differ for the Apple Silicon version, and on Linux the driver may be included in the kernel. An OS update can break it too, so check the distribution source and update status before buying.

**Price**: compare not just the unit price but also whether a cable or conversion connector is included, shipping, return terms, and warranty. The price per port is also a useful measure.

## Pre-purchase checklist

- Write out how many devices you connect at once and how many ports you need
- Decide which software uses each port, and whether they won't open at the same time
- Check the hub's power method and whether the USB-C port supports data communication
- Check the conversion chip's part number and the per-OS compatibility table
- Note the total payment including accessories, shipping, returns, and warranty

## Summary

- Decide the number of ports from the devices you connect at once, and compare a single-port model plus hub against a multi-port model by unit price and space
- Assume COM numbers can change: fix the ports and order you connect, and note the numbers the software specifies
- Prefer a self-powered hub, and avoid opening one port from several programs at once

## References

- Microsoft Learn "Serial Controller Driver Design Guide": [Page](https://learn.microsoft.com/en-us/windows-hardware/drivers/serports/) (checked: 2026-12-13)
- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- USB Implementers Forum: [Page](https://www.usb.org/) (checked: 2026-12-13)

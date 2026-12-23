---
layout: post
title: "Before buying a USB-C to RS-232 adapter for TV control"
description: "Before connecting USB-C to a TV's control port, this article organizes the procedure for matching: the TV-side connector types and enable settings, command formats by manufacturer, straight vs crossover, conversion chip and supported OS, and price."
category: device
translation_key: usb-c-to-rs232-tv-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-tv-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50020-usb-c-to-rs232-tv-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20TV&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Before controlling a TV with a USB-C to RS-232 adapter, check the model number and connector name and open the control chapter of the manual. For telling connectors apart, see [checking a monitor's connection ports](/sns-affiliate-loop/en/2026/12/12/monitor-port-selection-checklist/); for the difference from a cable, see the [USB-C to RS-232 cable checklist](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); if you want to compare with network control, see the [router admin screen checklist](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/).

### Settle the TV-side connector

Check the connector names on the back, and distinguish `RS-232C`, `SERIAL`, `CONTROL` (for control) from `EX-LINK`, `PHONE JACK` (Samsung/LG 3.5 mm control) and `SERVICE`, `USB` (for diagnostics). Shapes include DB9 male/female, 3.5 mm stereo mini, and RJ45. Check the control page of the manual. Sony's professional BRAVIA needs RS232C control enabled in settings, and Samsung consumer TVs include unsupported models and models that need a USB dongle.

### Communication settings and commands differ by manufacturer

| Manufacturer | Connector | Settings confirmed officially | Command format |
| --- | --- | --- | --- |
| Sony (professional) | 3.5 mm stereo mini | 9600, 8N1, no flow control | Binary (0x8C/0x83, checksum) |
| Samsung (consumer) | 3.5 mm ExLink | Check speed per model | Hexadecimal and checksum |
| LG | DE9 or phone jack | 9600, 8N1, ASCII | ASCII such as `k a`. Set ID 1–99 |

Samsung's ExLink is Tip = pin 2 (receive), Ring = pin 3 (transmit), Sleeve = pin 5 (GND). LG specifies a "crossover (reverse)" cable.

### Straight or crossover?

RS-232 is a standard for connecting DTE (such as a PC) and DCE (such as a modem), and this combination needs only straight wiring. If both are DTE, you need crossover (null modem) that swaps TX and RX. That is why LG specifies crossover; Sony publishes a pin assignment diagram, and Samsung's ExLink is 3-wire. Many devices work with the 3 wires TX, RX, GND, but devices that use RTS/CTS need 5 wires, so if the pin assignment is unclear, ask the manufacturer.

### Chip and supported OS

The USB-C side contains a USB-serial conversion chip. For the TV-side USB port, LG points to a product with PL2303 (vendor ID 0x0557, product ID 0x2008). Check the part number, and get drivers from the chip maker's official page. Check the Windows/macOS/Linux versions you use against the chip maker's table (Silicon Labs for CP210x).

USB-C is only the connector shape; data won't pass through a charging-only port or charging-only cable, so check that the PC port and cable support data. RS-232 is not a power supply, so connect with the TV powered off, and don't use a homemade cable that sends voltage to the device.

### Comparing prices

Compare by the total including the unit, DB9 and 3.5 mm conversion parts, null modem, shipping, return terms, and warranty. If you only need power and input switching, HDMI-CEC or infrared may be enough, so narrowing to the functions you need improves cost-effectiveness.

### Pre-purchase checklist

- Noted the speed, data length, parity, stop bits, and flow control
- Checked the command format (ASCII/hex, checksum)
- Checked the connector shape, male/female, and straight/crossover
- Checked the chip part number and driver support for your OS

## Summary

- First settle the TV-side control connector and the communication settings and command format the manufacturer publishes
- Match straight or crossover, the required chip and OS support against the manual
- After purchase, try the settings one by one, and when it doesn't work isolate in the order of cable, settings, and sent command

## References

- Sony Professional Displays "Serial Control": [Page](https://pro-bravia.sony.net/remote-display-control/serial-control/) (checked: 2026-12-13)
- LG "RS-232 Protocol Commands": [Page](https://www.lg.com/ca_en/support/product-support/troubleshoot/help-library/cs-CT20098005-20153058982994/) (checked: 2026-12-13)
- Samsung "Consumer RS232 Control Worksheet" (PDF): [Page](https://image-us.samsung.com/SamsungUS/samsungbusiness/tv-ci-resources/Samsung-RS232-Control.pdf) (checked: 2026-12-13)
- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "USB-C": [Page](https://en.wikipedia.org/wiki/USB-C) (checked: 2026-12-13)
- Silicon Labs "CP210x USB to UART Bridge VCP Drivers": [Page](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (checked: 2026-12-13)

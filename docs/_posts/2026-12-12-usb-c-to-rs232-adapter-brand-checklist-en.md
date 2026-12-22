---
layout: post
title: "How to tell USB-C to RS-232 adapters apart by chip maker"
description: "Organizing what is inside USB-C to RS-232 adapters by chip maker — FTDI, Silicon Labs, Prolific and WCH: how to identify them by hardware ID, where to get the official drivers, supported OS, compatibility cautions, counterfeit chips, and how to think about price."
category: device
translation_key: usb-c-to-rs232-adapter-brand-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-adapter-brand-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50167-usb-c-to-rs232-adapter-brand-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=RS232C%E5%A4%89%E6%8F%9B%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

USB-C to RS-232 adapters look the same on the outside, but if the USB-serial conversion chip inside differs, the required driver, supported OS and communication stability change. The basic approach is to identify by hardware ID, not by wording like "FTDI inside" on the product page. For choosing an adapter, see [USB-C to RS-232 adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-checklist/); for cable types, [USB-C to RS-232 cable](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for installing drivers, [USB-C to RS-232 driver installation](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-driver-install-checklist/); for LEDs, [USB-C to RS-232 adapter LED display](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-led-checklist/).

## Identify by hardware ID

Even the same model number can have different chips by production lot. With it plugged into the PC, check the following.

- Windows: Device Manager → right-click the item → Properties → Details → Hardware Ids (in the form `VID_0403&PID_6001`)
- macOS: Apple menu → System Information → USB
- Linux: `lsusb` in a terminal

| Maker | Vendor ID | Typical chips | Main source | Supported OS tendencies |
| --- | --- | --- | --- | --- |
| FTDI | 0403 | FT232R, FT232H, FT2232 | ftdichip.com | Often recognized by the OS standard driver |
| Silicon Labs | 10C4 | CP2102, CP2102N, CP2104 | silabs.com | Windows, macOS, Linux (Android via integration examples) |
| Prolific | 067B | PL2303 series | prolific.com.tw | Model numbers and drivers differ by generation |
| WCH (Qinheng) | 1A86 | CH340, CH341 | wch.cn | Windows, macOS, Linux. Automatic or manual depends on the environment |

Vendor IDs can also be confirmed in the Linux kernel's USB serial driver definitions. But compatible or counterfeit products may use the same ID, so the ID alone does not prove it is genuine.

## Cautions by maker

- **FTDI**: Easily recognized by the OS standard driver. It is reported that the 2014 Windows driver rewrote the product ID of counterfeit chips to "0000", and the 2016 version replaced sent/received data with "NON GENUINE DEVICE FOUND!" (Wikipedia "FTDI"). If it stops working after an update, check the ID first.
- **Silicon Labs**: CP210x has drivers for Windows, macOS and Linux on the official VCP page (Android is in an integration-example application note), and Linux can also use the in-kernel driver.
- **Prolific**: PL2303 has many generations and drivers are per model number. Officially there is a WHQL driver for PL2303G/HXD on Windows 11 24H2, but older generations may have no guidance for current OSes. Compare the marking on the board with the model number list.
- **WCH**: CH340/CH341 are used in many products, and an additional driver may be needed on macOS and elsewhere (Wikipedia "USB-to-serial adapter"). Check OS and CPU support (including Apple Silicon) at wch.cn.

## Compatibility cautions

- If the OS standard driver and the maker's driver coexist, the older one may be used. Note the version before installing.
- On Windows, some old software requires the `\\.\COM10` notation for COM10 and above.
- On macOS, check system-extension permission and Apple Silicon support.
- Avoid charge-only cables and weak hubs, and try a direct connection first.
- Even with the right chip, communication fails unless pinout, baud rate, parity and flow control match the other device. For sites that need isolation, see [USB-C to RS-232 isolated adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-isolation-checklist/).

## Counterfeit chips and price

Get drivers from the maker's official site, and do not use aggregator sites or "driver update tools". If you see a "not genuine" warning, do not try to restore it with a rewriting tool; consult the seller. Low price alone does not prove it is a counterfeit, but check return terms and the contact before buying.

Drivers from the chip makers' official sites are free. Do not respond to ads offering paid "drivers" or "installation on your behalf". The adapter's own price varies with chip type, isolation, case, accessories and warranty. Prices change over time, so compare the total including shipping and return terms.

## Pre-purchase checklist

| Item to check | What to confirm |
| --- | --- |
| Chip | Whether the model number is stated. Check the hardware ID when it arrives |
| Driver | Whether the official site lists your OS and CPU |
| Use | Whether you need control lines, flow control or isolation |
| Price | The total including shipping, accessories, warranty and return terms |

## Summary

- Check by vendor ID, not appearance (FTDI 0403, Silicon Labs 10C4, Prolific 067B, WCH 1A86)
- Get drivers from each maker's official site, and do not use update tools
- Watch out for Prolific generations, WCH per-OS drivers, and FTDI's history of anti-counterfeit measures
- Do not decide price by chip name alone; compare including isolation, accessories and warranty

## References

- Wikipedia "FTDI": [Page](https://en.wikipedia.org/wiki/FTDI) (checked: 2026-12-14)
- Wikipedia "USB-to-serial adapter": [Page](https://en.wikipedia.org/wiki/USB-to-serial_adapter) (checked: 2026-12-14)
- Silicon Labs "CP210x USB to UART Bridge VCP Drivers": [Page](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (checked: 2026-12-14)
- FTDI "VCP Drivers": [Page](https://ftdichip.com/drivers/vcp-drivers/) (checked: 2026-12-14)
- Prolific "PL2303G/HXD Windows11 24H2 WHQL Driver Release": [Page](https://www.prolific.com.tw/pl2303g-hxd-windows11-24h2-whql-driver-release/) (checked: 2026-12-14)
- WCH official site: [Page](https://www.wch.cn/) (checked: 2026-12-14)
- Linux kernel "USB serial drivers": [Page](https://github.com/torvalds/linux/tree/master/drivers/usb/serial) (checked: 2026-12-14)

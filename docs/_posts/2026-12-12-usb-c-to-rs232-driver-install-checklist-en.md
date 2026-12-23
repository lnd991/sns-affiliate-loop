---
layout: post
title: "Before installing the driver for a USB-C to RS-232 adapter"
description: "Before you start using a USB-C to RS-232 adapter, this article goes through identifying the conversion chip, the official driver sources, steps for Windows, macOS, and Linux, handling signatures and security warnings, checking the COM number, and troubleshooting when it doesn't work."
category: device
translation_key: usb-c-to-rs232-driver-install-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-driver-install-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50093-usb-c-to-rs232-driver-install-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B08B5M1KBZ/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

A USB-C to RS-232 adapter is often assumed to work just by plugging it in, whether for a router console, PLC maintenance, or logging from measuring instruments. In reality, though, it is recognized as a COM port only after the driver for the conversion chip inside is installed. Here we summarize the order to check before installing the driver. For choosing the adapter itself, see the [pre-purchase checklist for USB-C to RS-232 adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-checklist/); for cable-type products, see the [pre-purchase checklist for USB-C to RS-232 cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for wiring, see the [guide to reading the pinout on USB-C to RS-232 adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-pinout-checklist/).

## First, identify the chip

The part number or appearance on the product page won't tell you the chip inside. Plug the adapter into the PC and check the hardware ID (vendor ID and product ID) as follows.

- Windows: In Device Manager, right-click the entry under "Ports (COM & LPT)" or "Other devices" → Properties → Details → Hardware Ids (in the form `VID_xxxx&PID_xxxx`)
- macOS: Apple menu → System Information → USB
- Linux: `lsusb` in a terminal

Representative chips and vendor IDs are FTDI 0403, Silicon Labs (CP210x) 10C4, Prolific (PL2303) 067B, and WCH (CH340/CH341) 1A86. This is only a guide, though, and compatible or counterfeit products may claim the same IDs. Cross-check with the markings on the board and the product description, and don't treat it as certain.

## Check the official source

Get drivers from the chip maker's own official site.

| Chip | Maker | Main source |
| --- | --- | --- |
| FT232/FT2232 etc. | FTDI | VCP driver at ftdichip.com |
| CP2102/CP210x | Silicon Labs | USB to UART VCP driver at silabs.com |
| PL2303 | Prolific | prolific.com.tw |
| CH340/CH341 | WCH | Downloads at wch.cn |

Distribution pages may move, so search by the manufacturer's name rather than an ad in the search results, and check whether the domain is official. Don't use driver aggregator sites, "driver update tools," or download pages opened from ads unless the source is known.

## Steps by OS

**Windows**: use the downloaded installer or INF file. For an INF, right-click → Install, or choose "Update driver" in Device Manager. Restart after installation and check whether the COM port appears.

**macOS**: some chips are recognized out of the box, but CH34x and others need the manufacturer's driver. If "System extension blocked" appears after installation, go to System Settings → Privacy & Security → "Allow," then restart. Also check the manufacturer's notes for Apple Silicon support.

**Linux**: ftdi_sio, cp210x, pl2303, and ch341 are included in the kernel, so normally no additional driver install is needed. After plugging in, check recognition with `dmesg`, and if needed add your user to the dialout group.

## Signatures and security warnings

After obtaining the driver, check the publisher before installing. On Windows, look in the file properties → Digital Signatures to see whether the signer name is the chip maker. Don't install anything from an unknown publisher or without a signature.

Proceed with warnings such as "Do you trust this publisher" or macOS Gatekeeper prompts only after confirming the source is official. Avoid permanently disabling driver signature enforcement or leaving security settings lowered just to dismiss a warning.

## Check the COM number

- Windows: Shown in Device Manager under "Ports (COM & LPT)" as "COM3" and so on. If the number conflicts with another device, change it from Properties → Port Settings → Advanced. Old software may need the `\\.\COM10` form for COM10 and above.
- macOS: Run `ls /dev/cu.*` in a terminal and look for `/dev/cu.usbserial-xxxx` or `/dev/cu.SLAB_USBtoUART`.
- Linux: It becomes `/dev/ttyUSB0` and so on. `ls -l /dev/serial/by-id/` shows stable names per device.

Open it in terminal software (Tera Term, PuTTY, minicom, etc.) and short TxD and RxD to check whether sent characters come back (loopback); this makes it easier to isolate settings.

## About price

Drivers are generally distributed free by chip makers, and price comparison is outside the scope of this article. Don't respond to paid driver distributions or ads offering a "driver service."

## Troubleshooting when it doesn't work

| Symptom | What to check |
| --- | --- |
| It becomes an "Unknown device" | Check the hardware ID and install the official driver matching the chip |
| No COM port appears | Does the USB-C port support data communication? Remove the hub and connect directly |
| The COM number overlaps another device | Change it to an unused number in port settings |
| Garbled text | Match baud rate, parity, data bits, and stop bits to the device |
| Receives but cannot transmit | Check the TxD/RxD swap and common GND |
| Disconnects after a while | Check USB power-saving settings, power supply, and hub power |
| Not recognized after a driver update | Roll back to the previous version. Also suspect a counterfeit chip |
| Blocked on macOS | Allow in Privacy & Security and restart |

As a related article, you can also check [how to identify a USB-C to RS-232 adapter by chip maker](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-brand-checklist/).

## Summary

- Identify the chip by hardware ID before installing the driver
- Limit the source to the chip maker's official site and avoid aggregator sites and update tools
- Check the signature and publisher, and don't lower security settings to dismiss warnings
- After recognition, check the COM number, then isolate in the order of loopback and communication settings

## References

- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "USB communications device class": [Page](https://en.wikipedia.org/wiki/USB_communications_device_class) (checked: 2026-12-13)
- FTDI "VCP Drivers": [Page](https://ftdichip.com/drivers/vcp-drivers/) (checked: 2026-12-13)
- Silicon Labs "CP210x USB to UART Bridge VCP Drivers": [Page](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (checked: 2026-12-13)
- WCH official site: [Page](https://www.wch.cn/) (checked: 2026-12-13)

---
layout: post
title: "How to choose a USB-C to CAN bus adapter"
description: "Before buying a USB-C to CAN bus adapter, how to check six items — supported standard, isolation, termination resistor, drivers/software, wiring connectors, and price — against the manual of the device you connect."
category: device
translation_key: usb-c-to-can-bus-adapter-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-can-bus-adapter-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1085.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20CAN%E3%83%90%E3%82%B9%20%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

CAN bus is a communication method used in automotive equipment, industrial machines, robots, microcontroller boards and the like. USB-C to CAN adapters look similar but differ in the standards they support, whether they are isolated, and how they handle termination resistors. If conditions do not match the device you connect, problems arise: the connection drops, errors appear, or it is not recognized at all. The reliable flow is to write out the communication conditions from the device's manual first, then compare them with the adapter's specifications. If you want to check serial connection before CAN, see [USB-C serial adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/); if you want more USB ports, see [USB hub selection](/sns-affiliate-loop/en/2026/12/12/usb-hub-selection-checklist/).

## What to check before you buy

Once you find a candidate, write the following six items in a note and compare them with the manual of the device you connect and the manufacturer's guidance page. Do not fill in unclear items by guessing; ask the support desk.

| Item to check | What to confirm |
| --- | --- |
| Supported standard | Whether the device is CAN 2.0A/B or CAN FD, and whether the adapter supports the same standard and bit rates |
| Isolation | Whether the adapter is isolated, and whether the wiring is likely to have a potential difference with the device side |
| Termination resistor | Whether the 120Ω terminator is built in or external, and whether it can be switched |
| Drivers/software | Whether there is an official driver for your OS, and software that can set the bit rate |
| Wiring connectors | Whether the DB9 or screw terminals and the CAN_H, CAN_L and GND positions match the device side |
| Price | Whether you can see the total payable including included cables, conversion connectors and shipping |

Check "supported standard" first. Classic CAN and CAN FD handle data differently, and the bit rate is decided by each device. Look at which one the adapter supports, and down to the supported bit-rate range. "Isolation" changes how you think about tolerance to potential differences and noise between devices. For industrial equipment or long wiring, be aware of whether it is isolated and compare with the manual's recommendation.

The "termination resistor" is the 120Ω resistor placed at both ends of the CAN bus. If it is built into the adapter while the device side is already terminated, you get double termination and unstable communication. Check whether it is built in or external, and whether it can be switched with a switch. For "drivers/software", check that there is a source for an official driver matching your OS and version, and software that can set bit rate and filters. For "wiring connectors", check that the CAN_H, CAN_L and GND positions, the DB9 pinout and the screw terminal order match the device's manual. For "price", compare not just the unit price but included accessories, shipping and return terms.

## After you buy

When it arrives, before connecting it to the bus, plug the adapter alone into the PC and check that it is recognized as a device. If not, check whether the driver is installed and whether the USB-C port supports data communication. Next, with the device powered off, measure the resistance between CAN_H and CAN_L with a tester. If both ends are properly terminated, it should read roughly 60Ω. If it stays at 120Ω, only one side is terminated; if it is extremely low, suspect double termination. After wiring, set the same bit rate as the device and check the send/receive log. If errors continue, isolate the cause in order: termination, common GND, swapped CAN_H and CAN_L, bit rate.

## Summary

- Before buying, check six items against the manual: supported standard, isolation, termination resistor, drivers/software, wiring connectors and price
- Check whether the terminator is built in or external, and after purchase measure the resistance between CAN_H and CAN_L with a tester to prevent double termination
- Set up the driver and bit rate first, and for communication errors review termination, GND and swapped wiring in that order

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations and related rules": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting appropriate telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)

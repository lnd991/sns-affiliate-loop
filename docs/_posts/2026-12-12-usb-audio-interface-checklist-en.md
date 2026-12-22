---
layout: post
title: "What to check before buying a USB audio interface"
description: "Before buying a USB audio interface, this guide summarizes checking six items against the spec sheet: input connectors, microphone preamp, phantom power, latency, supported OS, and price."
category: device
translation_key: usb-audio-interface-checklist
lang: en
permalink: /en/2026/12/12/usb-audio-interface-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-756.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E3%2582%25AA%25E3%2583%25BC%25E3%2583%2587%25E3%2582%25A3%25E3%2582%25AA%25E3%2582%25A4%25E3%2583%25B3%25E3%2582%25BF%25E3%2583%25BC%25E3%2583%2595%25E3%2582%25A7%25E3%2583%25BC%25E3%2582%25B9%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

When recording a microphone or instrument into a PC, a USB audio interface is the device that gathers the audio inputs. But choosing without deciding the microphone type and the software you will use leads to trouble like mismatched cables, quiet voice, or delayed monitoring. First check the basics of the microphone you will use in [What to check before buying a microphone for remote work](/sns-affiliate-loop/en/2026/12/12/microphone-selection-checklist/), how to fix it in [What to check before choosing a microphone arm](/sns-affiliate-loop/en/2026/12/12/microphone-arm-selection-checklist/), and how to use it in meetings in [What to check before buying a speakerphone for web meetings](/sns-affiliate-loop/en/2026/12/12/webcam-speakerphone-checklist/), and the required connectors and features narrow down.

## What to check before setup

Check the following six items in the spec sheet and manual, not in the product photos.

| Item | What to check |
| --- | --- |
| Input connectors | How many XLR for mics, phone jacks for instruments, and line inputs there are, and whether they match the cables you use |
| Microphone preamp | Is the gain range enough to drive your microphone (especially low-output dynamic mics)? |
| Phantom power | If using a condenser mic, is there +48V supply, and can it be switched per input? |
| Latency | Is there direct monitoring, and can you adjust the buffer size in the recording software? |
| Supported OS | Are your Windows/macOS versions in the compatibility table, and is the driver download page given? |
| Price | Beyond the unit price, is the total clear, including a power adapter, cables, and bundled software? |

The number of input connectors changes with "what you record at the same time". One input is enough for one mic, but if you record mic and instrument together, or two people talk, two or more inputs is the guide. Many have combo jacks supporting both XLR and phone, but not every model is the same, so match the shape and number of connectors one by one.

The mic preamp is the item for checking whether you get enough volume when you turn the gain knob up. Even if the spec sheet lists a max gain or noise figure, if the numbers do not mean much to you, it is more reliable to ask the manufacturer's support whether it is enough for your mic.

Phantom power supplies condenser mics, generally +48V. Dynamic mics and instruments do not need it, so check whether it can be toggled per input and whether the switch position is easy to understand. On models that always supply it, read the warnings so you do not connect the wrong device.

Latency is the time until the mic sound reaches your headphones. Direct monitoring returns the sound without going through the PC, reducing the awkwardness while recording. Latency on the software side is adjusted with the buffer size, so also check whether there is a setting and whether the manual describes the procedure.

For the supported OS, open the manufacturer's compatibility table before buying and match your OS version and CPU type (Intel or Apple Silicon). Some models work without a driver, but available features may be limited, so check that the features you need work.

For price, do not judge by the listed price alone; compare including shipping, a separately sold power adapter, cables, and the license period of bundled software.

## Checking after purchase

When it arrives, install the driver, reboot the PC, and see whether the input and output appear in the OS sound settings. Next, turn phantom power off, set gain to minimum, connect the mic, and raise the gain gradually to check that the voice level changes and noise does not increase too much. Turn phantom power on only when you switch to a condenser mic, and disconnect unneeded devices before switching.

Turn on direct monitoring with headphones and compare whether you hear your own voice without delay and how latency changes when it is off. Make a short recording in the software and play it back to check that the waveform is not clipped and the left and right inputs are separated correctly. If audio cuts out, isolate the cause: connect directly to the PC's port instead of through a USB hub, or try another cable.

Related articles: [What to check before choosing a USB-C audio interface](/sns-affiliate-loop/en/2026/12/12/usb-c-to-audio-interface-checklist/) and [What to check before buying an audio interface — input connectors and placement](/sns-affiliate-loop/en/2026/12/11/audio-interface-checklist/) are also available.

## Summary

- Before buying, check six items in the spec sheet: input connectors, mic preamp, phantom power, latency, supported OS, price
- Judge the number of connectors by how many devices you record at once, and the preamp by whether it is enough for your mic
- When it arrives, check the driver, gain, phantom power, direct monitoring, and recording gaps in order

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)

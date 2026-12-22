---
layout: post
title: "Reducing microphone noise — separate room noise, electrical noise and settings in order"
description: "Split microphone noise into room sound, electrical noise and input level, and reduce them in order starting from a test recording."
category: device
translation_key: microphone-noise-reduction
lang: en
permalink: /en/2026/12/15/microphone-noise-reduction/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56000.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%9E%E3%82%A4%E3%82%AF%2F"
affiliate_advertiser: "楽天市場"
---

A "hiss" or "hum" during meetings, keyboard sounds reaching the other side, nothing but breathing. Microphone noise isn't necessarily a broken device; often it's overlapping room sound, electrical noise and input-level settings. Record the symptom and narrow it down in order.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="For microphone noise: record it, check position and direction, input level, then electrical noise and settings">
<defs><marker id="mnr-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#0ea5e9" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#0c4a6e"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Record it</text>
<path d="M175 75H205" stroke="#0ea5e9" stroke-width="3" fill="none" marker-end="url(#mnr-arrow)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#0c4a6e"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Position</text>
<path d="M380 75H410" stroke="#0ea5e9" stroke-width="3" fill="none" marker-end="url(#mnr-arrow)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#0c4a6e"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Input level</text>
<path d="M585 75H615" stroke="#0ea5e9" stroke-width="3" fill="none" marker-end="url(#mnr-arrow)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#0c4a6e"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Electrical/settings</text>
</svg>
<figcaption>Recording the symptom first makes it easier to compare which layer the problem is in later.</figcaption>
</figure>

## Split noise into three layers

"Noise" covers several things, and where to fix it changes by layer. Decide which layer to suspect from the symptom.

| Layer | Common symptom | Main places to check |
| --- | --- | --- |
| Room sound | Keyboard, air conditioner, family voices, echo | Mic position, sound absorption, time of day |
| Electrical noise | A continuing hum or buzz even when not speaking | Cable, USB port, power supply area |
| Input level, settings | Voice clips, too quiet, heavy breathing | Gain, mic boost, noise suppression |

## Record it and write out the symptom

In a 10–20 second test recording, do in order: "stay silent," "speak," "type on the keyboard," "turn on the air conditioner." A sound that continues while silent points to the room or electrical noise. If it clips only when speaking, it's the input level; if it reacts only to specific actions, suspect vibration. Keep the recording so you can compare before and after.

## Adjust the microphone position and direction

Too close to your mouth picks up breath, plosives and vibration; too far adds room sound and echo. Move it a few centimeters at a time and record, finding a position where the voice comes in well and breathing is not prominent. Picking up slightly off-axis rather than straight on also works. Avoid the air conditioner's airflow, and if the mic sits on the desk, put a soft mat underneath. If echo remains, the [soundproofing and sound absorption checklist for remote work](/sns-affiliate-loop/en/2026/12/12/home-office-soundproofing-checklist/) is also useful.

## Get the input level right

On Windows you can check the microphone and input level under "Settings" → "System" → "Sound" → "Input." Raising mic boost too high amplifies not only your voice but the surroundings. If the meter during speech pins at maximum and stays red, that's a sign it's too high. Microsoft's support also notes that audio enhancements can cause sound trouble and may fix it if turned off. Start from a setting where a normal voice lands around the middle of the meter.

## Isolate electrical noise

When a hum continues even though you aren't speaking, try the following in order, changing only one condition at a time.

- Remove the USB hub and connect directly to another port on the PC
- Keep the mic cable away from power adapters and power cables
- On a laptop, compare with the charger removed, on battery
- For a Bluetooth mic, remove it and pair it again
- If another mic shows the same symptom, judge it as the PC; if it appears on another PC too, the mic

For detailed isolation of cables, power supply and other equipment, see [microphone noise checklist](/sns-affiliate-loop/en/2026/12/12/microphone-noise-reduction-checklist/).

## Check Windows and app settings

If the mic doesn't work, check permission first. On Windows, under "Settings" → "Privacy & security" → "Microphone," turn on "Microphone access" and "Let apps access your microphone," and check each app's individual toggle. Desktop apps not in the list are controlled by "Let desktop apps access your microphone." Microsoft explains the taskbar microphone icon also shows whether it is in use.

In meeting apps, check that the input device is the intended mic and that you aren't muted. In a browser, permission is needed at all three levels: app, browser and OS (Google Meet help). Compare noise suppression on and off with the same recording, and check that it isn't so strong that your voice sounds unnatural. If other tabs' audio reaches the other side too, headphones are the basics. When echoing, use headphones, lower the speaker volume, and mute when not speaking. If the listener also wants to improve things, [reducing headset noise](/sns-affiliate-loop/en/2026/12/15/headset-noise-reduction/) is a useful reference.

Be careful about using loudness to make things easier to hear. The WHO says listening to loud sound for long periods can lead to hearing damage, and calls for safe listening. The goal is not to turn up the speakers, but to reduce noise so the voice stands out.

## Summary

- Split noise into three layers: room sound, electrical, input level and settings
- Record conditions in a test recording, and check in order: position/orientation, input level, cable/USB, permissions and suppression
- If the same symptom appears on any PC, contact the maker with what you tried

## References

- Microsoft Support "Fix sound or audio problems in Windows": [Page](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (checked: 2026-12-15)
- Microsoft Support "Windows camera, microphone, and privacy": [Page](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (checked: 2026-12-15)
- Google Meet Help "Fix audio issues in Google Meet": [Page](https://support.google.com/meet/answer/10620276) (checked: 2026-12-15)
- WHO "Making listening safe": [Page](https://www.who.int/activities/making-listening-safe) (checked: 2026-12-15)

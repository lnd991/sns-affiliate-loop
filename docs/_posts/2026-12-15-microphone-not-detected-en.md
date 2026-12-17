---
layout: post
title: "Check order when the microphone is not recognized — isolating input, permissions, app and driver in turn"
description: "When the microphone is not recognized, a step-by-step check in the order of connection and input, Windows microphone permissions, app and browser permissions, then driver and another PC, based on official Microsoft and Google support."
category: device
translation_key: microphone-not-detected
lang: en
permalink: /en/2026/12/15/microphone-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52005.svg
affiliate: true
affiliate_link: "https://af.moshimo.com/af/c/click?a_id=5987843&p_id=54&pc_id=54&pl_id=616&url=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%9E%E3%82%A4%E3%82%AF%2F"
affiliate_advertiser: "楽天市場"
---

"Microphone not recognized" can mean several things: it does not even appear in the list, it appears but the meter does not move, or only one app cannot use it. Each case points to a different place to look. Before buying a replacement, isolate the cause in the order of connection, Windows permissions, app, and driver, and you will find the part you can fix. This is organized along official Microsoft and Google support. This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When the microphone is not recognized, check connection and input, Windows permissions, app and browser, then driver and another PC, in that order">
<defs><marker id="arr-microphone-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Connection and input</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Windows permissions</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. App and browser</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Driver and another PC</text>
</svg>
<figcaption>Check from left to right, and fix the spot where you find the problem.</figcaption>
</figure>

## Split the symptoms into four

Use the table below to sort out your situation.

| Symptom | Suspect | First thing to check |
| --- | --- | --- |
| Not in the list of input devices | Connection, driver | Port, cable, Device Manager |
| In the list but the meter does not move | Default input, mute | Input device selection and volume |
| Only one app cannot use it | App or browser permissions | App settings, per-site permission |
| Works on another PC | PC-side settings | Windows permissions and driver |

## Check the connection and input device

First, check that the microphone is connected correctly. If you use a USB hub, remove it and plug directly into another USB port on the PC. For 3.5 mm jacks, as Microsoft's guide states, pink is microphone input and green is audio output. For USB-C adapters, also check that they support audio. For a Bluetooth microphone, review pairing and connection.

Next, check the Windows input device. In Settings → System → Sound → Input, select the device and see whether your voice moves the meter in the microphone test. Sometimes a different microphone is simply selected, which solves it. For isolating by connection type, see also [Check order when the headset is not recognized](/sns-affiliate-loop/en/2026/12/15/headset-not-detected/).

## Check Windows microphone permissions

If it does not appear in the list, suspect Windows permissions as well. Microsoft notes that if the microphone is not detected after an update, apps may need permission. In Settings → Privacy & security → Microphone, check that these are on:

- "Microphone access"
- "Let apps access your microphone"
- The individual toggle for each app you use

Desktop apps do not appear in the list, so they are controlled by "Let desktop apps access your microphone." If you use a webcam's built-in microphone, the "Camera" permission in the same place may also be needed.

## Check app and browser permissions

Even if Windows allows it, you cannot use it without permission in the app. In the meeting app's settings, check that the input is the intended microphone and that it is not muted. Also release the mute switch on the headset and any mute in the service.

If you use a meeting service in a browser, per-site permission is also needed. In Chrome, go to Settings → Privacy and security → Site settings → Microphone, and check the site's permission and the default microphone. Microsoft Edge also needs per-site permission in addition to Windows permission. If changes do not take effect, restart the browser or the PC. The idea of choosing the input on the app side is also covered in [When the headset microphone is not used](/sns-affiliate-loop/en/2026/12/15/iteration-149-device-headset-mic-not-used/).

## Isolate with the driver and another PC

If it still fails, reinstall the driver. In Device Manager, expand "Sound, video and game controllers," right-click the audio device and choose "Uninstall device." Check "Delete the driver software for this device," run it, and restart the PC. If it is not reinstalled, run "Action" → "Scan for hardware changes" and update with "Update driver."

If that fails too, try the same microphone on another PC. If another PC recognizes it, the problem is on the PC side; if no PC does, it is on the microphone side. Tell the manufacturer's support what you tried and any error message. Before buying a replacement, see also [Pre-purchase check for a PC microphone](/sns-affiliate-loop/en/2026/12/11/pc-microphone-checklist/).

## Summary

- Decide where to look by whether it is missing from the input list or listed but with a meter that does not move
- Remove the hub and connect directly, then check the pink microphone jack and the default input
- Check both Windows permissions and app/site permissions
- Reinstall the driver and isolate with another PC and another microphone

## References

- Microsoft Support "Fix microphone problems": [Page](https://support.microsoft.com/en-us/windows/hardware/drivers/fix-microphone-problems) (checked: 2026-12-15)
- Microsoft Support "Windows camera, microphone, and privacy": [Page](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (checked: 2026-12-15)
- Microsoft Support "Fix sound or audio problems in Windows": [Page](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (checked: 2026-12-15)
- Google Chrome Help "Use your camera and microphone in Chrome": [Page](https://support.google.com/chrome/answer/2693767) (checked: 2026-12-15)

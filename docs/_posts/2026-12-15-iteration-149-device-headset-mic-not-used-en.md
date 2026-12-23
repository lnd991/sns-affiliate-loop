---
layout: post
title: "When your headset microphone is not used — checking from the input device onward"
description: "When your headset microphone is not being used, a step-by-step way to isolate the cause: the OS input device, the mic privacy settings, app and browser permissions, and the mute switch and connection."
category: device
translation_key: iteration-149-device-headset-mic-not-used
lang: en
permalink: /en/2026/12/15/iteration-149-device-headset-mic-not-used/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51005.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=device%20headset%20mic%20not%20used&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you wear a headset but your voice does not get through, the cause is not necessarily a broken device. Often it is one of: another microphone is selected, permission has not been granted, or mute is still on. We check in order of least effort. This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When the mic is not used, check in order: input device, OS permission, app permission, mute and connection">
<defs><marker id="arr149" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Input device</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. OS permission</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. App permission</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Mute / connection</text>
</svg>
<figcaption>Checking from the upstream end makes it easier to find what needs fixing.</figcaption>
</figure>

## Check which input device is selected

First, check which device is selected as the microphone. On Windows, go to Settings → System → Sound → Input. Sometimes the microphone built into a monitor or webcam is selected. Meeting apps also have their own microphone settings, so set both the OS and the app to the headset. Google Meet's help also lists choosing the correct microphone as the first thing to check.

## Check the OS microphone permission

On Windows, open Settings → Privacy & security → Microphone and check "Microphone access", "Let apps access your microphone", and the individual toggle for the app you use. Desktop apps that are not in the list are controlled by "Let desktop apps access your microphone". While the mic is in use, a microphone icon appears in the taskbar. In Edge, per-site permission is also required.

## Check the browser and site permissions

In Chrome, go to Settings → Privacy and security → Site settings → Microphone to check the permission status and the default microphone. Meet explains that permission is needed at all three levels: Meet itself, the browser, and the OS. If the change does not take effect, restart Chrome with `chrome://restart` and rejoin.

## Check mute and the connection

Turn off the mute switch on the cable and the mute in the meeting service. For Bluetooth, check that it is on and connected to the correct audio device. The wired microphone input is usually the pink jack. Switching to another USB port or removing a hub is also a useful way to isolate the cause.

## Isolating by symptom

| Symptom | Suspect | What to check |
| --- | --- | --- |
| The meter does not move | Input device | Select the same device in the OS and the app |
| Works in another app | Site permission | Browser and Meet permissions |
| Suddenly stopped working | Mute / connection | Switch, Bluetooth, restart |
| Fails in every app | Driver / device | Another port, another PC, the manufacturer |

If it is still not fixed, check that the recording device is not disabled and that the driver is up to date, and finally contact the manufacturer's support.

## Summary

- Check the input device in both the OS and the meeting app
- Check the microphone permission and the browser's per-site permission
- Turn off the mute switch, check the Bluetooth connection, and unmute the app
- If it is not fixed, narrow the suspect by symptom and finally ask the manufacturer

For choosing a microphone, see also [Choosing a headset for working from home](/sns-affiliate-loop/en/2026/12/09/iteration-098-home-office-headset/); for isolating hard-to-hear audio, [Web meeting audio check](/sns-affiliate-loop/en/2026/12/11/iteration-144-web-meeting-audio-check/); and for checks on the PC side, [Pre-purchase check for a PC microphone](/sns-affiliate-loop/en/2026/12/11/pc-microphone-checklist/).

Related reading: [When the scanner won't scan — checking power, connection and app in order](/sns-affiliate-loop/en/2026/12/15/scanner-wont-scan/), [When the mouse cuts out or the cursor jumps — checking connection and settings first](/sns-affiliate-loop/en/2026/12/15/mouse-disconnects/), [When only one ear of the headphones works — checking the plug and left/right balance](/sns-affiliate-loop/en/2026/12/15/headset-one-ear/), [When touchpad gestures don't work — checking from the settings on/off to the driver](/sns-affiliate-loop/en/2026/12/15/touchpad-gesture-not-working/), [When the audio output switches by itself — checking the default device and the app selection](/sns-affiliate-loop/en/2026/12/15/audio-output-device-switch/), [When the PC is slow to start — checking from startup apps to a clean boot](/sns-affiliate-loop/en/2026/12/15/pc-boot-slow/)

## References

- Google Meet Help: "Fix audio issues in Google Meet": [Page](https://support.google.com/meet/answer/10620276) (checked: 2026-12-15)
- Google Chrome Help: "Use your camera and microphone in Chrome": [Page](https://support.google.com/chrome/answer/2693767) (checked: 2026-12-15)
- Microsoft Support: "Windows camera, microphone, and privacy": [Page](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (checked: 2026-12-15)
- Microsoft Support: "Fix sound or audio problems in Windows": [Page](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (checked: 2026-12-15)

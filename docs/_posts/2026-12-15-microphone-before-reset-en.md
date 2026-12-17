---
layout: post
title: "What to check before resetting your microphone settings"
description: "Before you reset your microphone settings when it misbehaves, this guide covers what a reset erases, noting the symptoms, checking mute and permissions, what to record, and how to restore settings afterward, based on official Microsoft and Google support."
category: device
translation_key: microphone-before-reset
lang: en
permalink: /en/2026/12/15/microphone-before-reset/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52018.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%9E%E3%82%A4%E3%82%AF&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When your microphone misbehaves, "reset the settings" looks like a quick fix. But a reset is not an undo: it replaces your settings with defaults. Input device, volume, per-app permissions and audio enhancements all change, and you can end up losing your settings without fixing the problem. Here we organize the checks to do before a reset, based on official Microsoft and Google support. This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Reset the microphone only after noting symptoms, recording settings and isolating the cause, then restore the settings at the end">
<defs><marker id="arr-microphone-before-reset" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Note symptoms</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-before-reset)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Record settings</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-before-reset)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Isolate</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-before-reset)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Reset and restore</text>
</svg>
<figcaption>Leave the reset for last, and keep a record of the symptoms and settings beforehand.</figcaption>
</figure>

## Know first what a reset erases

There is no single "microphone reset." There are Windows sound settings, privacy permissions, meeting apps, browser site permissions, drivers, and the settings on the device itself, such as a headset. Each layer is different, so the place to fix things differs too. Microsoft's troubleshooting also separates the steps into audio enhancements, default device, audio services, and drivers. Resetting the device itself is covered in [What to check before resetting your headset settings](/sns-affiliate-loop/en/2026/12/15/headset-before-reset/).

## Note the symptoms and the app you use

Before resetting, write one line on when it started, which app it happens in, and what goes wrong. Whether you cannot record, the other person cannot hear you, the volume is low, or the sound cuts out changes where to look. If it only happens in web meetings, suspect the app or browser; if it happens everywhere, suspect Windows or the device. With a note, you can later compare under the same conditions.

## Isolate the cause before resetting

First, check whether the microphone is muted. Microsoft also lists mute first. Next, choose the input device in Settings → System → Sound, and check recording and playback with "Test your microphone" under Properties. If the input volume is low, adjust it with the slider. If that still fails, turn off audio enhancements and check whether "Device usage" is enabled.

Check permissions too. In Settings → Privacy & security → Microphone, confirm that "Microphone access," "Let apps access your microphone," and the toggles for the apps you use are on. Desktop apps do not appear in the list, so they are controlled by "Let desktop apps access your microphone." If you use meetings in a browser, check the site's permission and the default microphone in Chrome's Settings → Privacy and security → Site settings → Microphone.

## Settings worth recording

Keep only the items you want to restore, as notes or photos.

| Layer | What a reset tends to change | Where to record it |
| --- | --- | --- |
| Windows sound | Default input device, input volume, audio enhancements | Settings → System → Sound |
| Windows privacy | Microphone access, per-app permissions | Settings → Privacy & security → Microphone |
| Meeting app | Input device, mute, noise suppression | Each app's audio settings |
| Browser | Per-site permissions, default microphone | Chrome → Site settings → Microphone |
| Device itself | Pairing, device audio settings | The manufacturer's manual |

The device items vary by model, so check them in the manual.

## Order of a reset and how to restore

First restore what you can without resetting. If you turned off enhancements, set them back to the original value; if you revoked a permission, turn it back on; if you removed a browser exception, allow it again. To reinstall a driver, open "Sound, video and game controllers" in Device Manager and run "Uninstall device" on the target. Check "Delete the driver software for this device" and restart, and Windows will try to reinstall it. If it does not come back, run "Scan for hardware changes."

If the problem persists, restart the "Windows Audio" and "Windows Audio Endpoint Builder" services. If it got worse after an update, rolling back the driver is also an option.

After a reset, restore the input device, volume, audio enhancements, app microphone, and site permissions in order, then verify with a test recording. If it still fails, isolate the cause with [Check order when the microphone is not recognized](/sns-affiliate-loop/en/2026/12/15/microphone-not-detected/) or [Web meeting audio check](/sns-affiliate-loop/en/2026/12/11/iteration-144-web-meeting-audio-check/).

## Summary

- "Reset" is different at each layer. Think of Windows, apps, browsers, drivers and the device separately
- Note the symptoms before resetting, and check mute, default input device, permissions and audio enhancements
- Record the settings you want back before resetting, and treat restoring settings plus a test recording as one set

See also: [What to check before resetting your monitor settings](/sns-affiliate-loop/en/2026/12/15/monitor-before-reset/)

## References

- Microsoft Support "Fix microphone problems": [Page](https://support.microsoft.com/en-us/windows/hardware/drivers/fix-microphone-problems) (checked: 2026-12-15)
- Microsoft Support "Windows camera, microphone, and privacy": [Page](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (checked: 2026-12-15)
- Microsoft Support "Fix sound or audio problems in Windows": [Page](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (checked: 2026-12-15)
- Google Chrome Help "Use your camera and microphone in Chrome": [Page](https://support.google.com/chrome/answer/2693767) (checked: 2026-12-15)

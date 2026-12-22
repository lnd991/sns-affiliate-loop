---
layout: post
title: "When you can't connect to a VPN — isolating in the order of connection, login, app settings and internal contact"
description: "When you can't connect to a VPN, this guide separates the home connection state, account and certificate, VPN app settings and the connection target's notices, and organizes the flow of checking according to your organization's procedure."
category: network
translation_key: vpn-connection-fails
lang: en
permalink: /en/2026/12/15/vpn-connection-fails/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53019.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When you can't connect to a VPN, it may be that the company's connection target is down, or it may be a problem with your home connection or login information. Separate the settings you may change yourself from those you should follow your organization's guidance on, and isolate in order while recording what you tried.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="For VPN issues, check the connection, login information, app settings and the connection target's notices, in that order">
<defs><marker id="arr53019" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Home connection</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53019)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Login info</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53019)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. App settings</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53019)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Internal contact</text>
</svg>
<figcaption>Keeping the error text and the time makes inquiries faster.</figcaption>
</figure>

## Check whether the home connection is working

First, check whether you can see ordinary websites without the VPN. If you can't, it is a home connection problem before the VPN. Isolate by switching Wi-Fi off and reconnecting, or switching to a wired connection. Microsoft's guidance on connecting to a VPN in Windows also describes the VPN as something built on top of a network connection. If the problem reproduces on the connection side, fix that first.

## Check login information and authentication

If the connection is fine, look at the account state. A changed password, expired additional authentication, or an expired certificate can be the cause. If your organization has a set connection procedure, enter it as the screen instructs, and don't change the connection target on a guess. If an error appears, note when, on which screen, and with what wording.

## Look at the VPN app settings

On the app side, check whether the saved connection settings are outdated. Start with basics: review the connection profile once, restart the app, restart the PC. Also check whether security software is blocking communication, but don't loosen settings your organization has set on your own judgment. Microsoft's guidance on "why the connection is slow" also treats checking connection settings and device state separately as the basics.

## Check the connection target's notices

If the problem persists on your home side, consider an outage or maintenance on the connection target. Check whether outage information is posted on internal communication channels, and if not, contact the administrator with the error text and the steps you tried. It is important not to change the connection target yourself or try to get into the company another way.

| Symptom | Suspect | What to check |
| --- | --- | --- |
| Can't open sites even without VPN | Home connection | Reconnect Wi-Fi, switch to wired |
| Authentication error | Login information | Password, additional authentication, certificate expiry |
| Disconnects midway | App settings | Restart, review the profile |
| Everyone can't connect at the same time | Connection target | Internal outage / maintenance notices |

## Summary

- First check whether the connection works without the VPN
- Check login information and authentication expiry, and keep the error text
- Try basic steps first, like restarting the app or PC
- If it isn't fixed, contact the administrator with the steps you tried

For reviewing your home connection, [internet connections for working from home](/sns-affiliate-loop/en/2026/12/09/iteration-068-home-internet-line/), and for the network environment, [the network environment for working from home](/sns-affiliate-loop/en/2026/12/09/iteration-139-home-office-network/) are also helpful.

## References

- Microsoft Support "Connect to a VPN in Windows": [Page](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/connect-to-a-vpn-in-windows) (checked: 2026-12-15)
- Microsoft Support "Why is my Internet connection so slow?": [Page](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/why-is-my-internet-connection-so-slow) (checked: 2026-12-15)
- Microsoft Support "Fix Wi-Fi connection issues in Windows": [Page](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (checked: 2026-12-15)

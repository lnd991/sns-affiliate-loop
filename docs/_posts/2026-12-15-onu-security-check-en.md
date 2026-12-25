---
layout: post
title: "ONU security check — inspect the installation location, settings screen, and connection details in order"
description: "The ONU (network termination device) is equipment provided by the carrier; it's not like a router where you configure everything yourself. Separating the roles of ONU, home gateway, and your own router, this organizes the order for checking what you can touch, the way into the admin screen, and your connection details."
category: network
translation_key: onu-security-check
lang: en
permalink: /en/2026/12/15/onu-security-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52228.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=onu%20security%20check&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

The ONU (network termination device) is the entry device connecting fiber to your home network. NTT West's activation guide explains that the ONU is provided by the carrier along with the line installation, and the setup differs by contract: a standalone ONU, an integrated home gateway, and so on. It's not a device you configure entirely yourself like a router, but if you check separately the places you can touch, the settings screen, and the connection details, you won't mix up what you may change with what to leave to the carrier.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="ONU security check: know your devices, check placement and wiring, the settings screen, connection details, then records and return">
<defs><marker id="arr-onu-security-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="78" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Know devices</text>
<path d="M150 75H164" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-onu-security-check)"/>
<rect x="166" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="236" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Placement &amp; wiring</text>
<path d="M308 75H322" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-onu-security-check)"/>
<rect x="324" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="394" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Settings screen</text>
<path d="M466 75H480" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-onu-security-check)"/>
<rect x="482" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="552" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Connection info</text>
<path d="M624 75H638" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-onu-security-check)"/>
<rect x="640" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="710" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Records &amp; return</text>
</svg>
<figcaption>After understanding the devices, check the physical entry point, the settings screen, and connection details in that order.</figcaption>
</figure>

## Separate the roles of ONU, home gateway, and router

The screen you call "ONU settings" may actually be the settings of the home gateway or your own router. Separate each device's role.

| Device | Main role | What you check yourself |
| --- | --- | --- |
| ONU | Terminates the fiber | Installation location, LAN ports, lamps |
| Home gateway | Provider connection and Wi-Fi | Admin password, SSID, connection details |
| Your own router | Home LAN and Wi-Fi | Admin screen, external exposure, connected devices |

The ONU's own settings are managed by the carrier.

## Check the installation location and wiring

Don't place the ONU or home gateway where anyone can unplug cables. Know the path from the fiber drop-in to the devices, and check whether cables are left in unused LAN ports. Don't pull the wiring by force. Lamp colors and blinking meanings differ by model, so check the manual. Wiring and connected devices around your desk are covered in detail in [the wired LAN security check article](/sns-affiliate-loop/en/2026/12/15/wired-lan-security-check/).

## Lock down the way into the settings screen

According to NTT West, you open `192.168.1.1` in a browser for the home gateway settings screen, and set a password yourself the first time. Note the password down and store it, using something hard to guess that differs from the Wi-Fi encryption key. The SSID and encryption key are printed on the device label. After changing them, keep them somewhere the family can find. For Wi-Fi, choose WPA2 or WPA3 and use a long password that is hard for others to guess (Ministry of Internal Affairs and Communications). Firmware can be checked on the support page for each model; apply updates when available. For how to check each item, [the router security check](/sns-affiliate-loop/en/2026/12/15/router-security-check/) is also a good reference.

## Record connection details and lamps

Your provider connection account and password are on the documents from activation. Don't stick them where anyone can see them; manage them like any other password. When you can't connect, check whether the home gateway's PPP lamp is lit green or orange. If it isn't lit, suspect a typo in the connection details or the line's state. Holding the reset button without knowing what it does can reset the settings, so check the setup guide and support desk first.

## Unused features and tidying up at return time

For paths in from outside, such as remote support or unused port forwarding, keep only those whose purpose you can explain. When moving or canceling, return the rental equipment, and before that initialize the home gateway and tidy up your copies of passwords and connection details. The overall picture of lines, contracts, and cancellation is covered in [the fiber line security check article](/sns-affiliate-loop/en/2026/12/15/fiber-line-security-check/).

## Summary

- Much ONU equipment is provided by the carrier; tell whether the settings screen is the home gateway or your own router
- Avoid places anyone can touch; check unused LAN ports and wiring
- Check the admin password, Wi-Fi encryption, and firmware
- Manage connection details, narrow things down with the PPP lamp, and initialize before returning

## References

- NTT West "Activation work and setup guide for customers before internet activation": [Page](https://www.ntt-west.co.jp/collabo/setting/new/) (checked: 2026-12-15)
- NTT West "Home gateway wireless LAN card (information device) support information": [Page](https://flets-w.com/user/support/service/hgw/) (checked: 2026-12-15)
- Ministry of Internal Affairs and Communications "Safe use of wireless LAN (Wi-Fi) (ensuring security)": [Page](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (checked: 2026-12-15)
- IPA "Security precautions for telework": [Page](https://www.ipa.go.jp/security/anshin/measures/telework.html) (checked: 2026-12-15)

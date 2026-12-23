---
layout: post
title: "Checklist before using Teredo"
description: "Before connecting IPv6 with Teredo: the UDP tunnel mechanism, conditions for NAT traversal, when to use it, security cautions, what to do when it is disabled, and how to revert."
category: network
translation_key: router-ipv6-teredo-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-teredo-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1281.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Teredo is a tunneling method for passing IPv6 communication from behind IPv4 NAT (address translation). It works even on lines that do not provide IPv6 directly, but native IPv6 such as IPoE is now available, so check that first. [The IPv6 tunnel checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-tunnel-checklist/) covers tunnels in general, [the IPv6 passthrough checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-passthrough-checklist/) covers delegating to upstream devices, and [the home network security checklist](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/) covers defending the home.

## What is Teredo

Teredo wraps IPv6 packets in UDP and carries them over IPv4 networks (RFC 4380). Addresses are built from the 2001:0000::/32 prefix and it uses UDP port 3544. There are three roles: the client is the host, the server helps confirm reachability, and the relay is an IPv6 router that bridges Teredo and the IPv6 Internet. The server does not carry data traffic.

## How NAT traversal works

The client first asks the server and is told its NAT-translated IPv4 address and UDP port. These values are embedded (obfuscated) in the Teredo address, and peers use them to know where to send. Before direct communication, small packets called "bubbles" are exchanged to open a mapping (a hole) in the NAT. It generally works with cone, restricted cone and port-restricted NATs, but not easily through symmetric NAT (RFC 4380). The mapping expires after a while, so it is refreshed every 30 seconds by default, and an MTU of 1280 bytes is recommended. Depending on relays and NATs, this method is prone to delay, disconnections and failures with large files.

## When it is used

- Native IPv6, 6to4 or a tunnel broker is unavailable
- You want to try an IPv6-only service or a game console's connectivity
- You want to study or verify how NAT traversal works

Conversely, for uses where stability matters (meetings, VPN, remote work), prefer native IPv6 or a VPN. RFC 4380 also positions Teredo as a last resort.

## Security cautions

Because Teredo opens a hole in NAT to pass traffic, it creates a path reachable from outside. The security considerations of RFC 4380 mention NAT holes, man-in-the-middle attacks and denial of service, and RFC 5991 updated the handling of flags in the address. Enable the host firewall, close unneeded ports and shares, and apply OS and router updates.

## What to do when it is disabled

On Windows you can check the state with `netsh interface teredo show state`. If the state is offline and it says "managed network," it may be restricted by domain or group policy; do not force it on, and follow the administrator's policy. `enterpriseclient` skips managed-network detection, but do not use it because it goes against organizational policy. If it is disabled, first decide whether Teredo is really needed; if not, consider native IPv6 or a VPN.

## How to revert

Before changes, note the output of `netsh interface teredo show state`. Disable with `netsh interface teredo set state type=disabled`; to restore, run `netsh interface teredo set state type=client` as administrator, specifying the type you noted (client, etc.). Note that `type=default` restores the system default (client). If the router has settings too, disable them in the admin screen, and after restarting check IPv4 web browsing and email.

Related articles you can also check: [the checklist before using or disabling ISATAP](/sns-affiliate-loop/en/2026/12/12/router-ipv6-isatap-checklist/), and [the checklist before using Wake-on-LAN](/sns-affiliate-loop/en/2026/12/12/router-wake-on-lan-checklist/).

## Summary

- First check whether native IPv6 is available, and use Teredo only when there is a purpose
- Understand the NAT type, MTU and refresh interval, and do not use it where stability matters
- On managed networks do not force it on; record the state before changes so you can revert

## References

- RFC 4380 "Teredo: Tunneling IPv6 over UDP through Network Address Translations (NATs)": [Page](https://www.rfc-editor.org/rfc/rfc4380) (checked: 2026-12-13)
- RFC 5991 "Teredo Security Updates": [Page](https://www.rfc-editor.org/rfc/rfc5991) (checked: 2026-12-13)
- RFC 6081 "Teredo Extensions": [Page](https://www.rfc-editor.org/rfc/rfc6081) (checked: 2026-12-13)

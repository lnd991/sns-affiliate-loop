---
layout: post
title: "Checklist for checking MLDv2 message checksums"
description: "This organizes what the MLDv2 (ICMPv6 type 143/130) checksum covers, how to tell offload apart when Wireshark shows it as invalid, symptoms when it is broken, checking steps, and how to restore settings."
category: network
translation_key: router-ipv6-mld-ssm-checksum-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-checksum-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50168-router-ipv6-mld-ssm-checksum-checklist.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Symptoms such as multicast video stopping after a few minutes or devices not appearing in the router's group list can be caused by an invalid MLDv2 message checksum. For MLDv2 basics, see [MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/), [MLD check items](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/), and [MLD snooping](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-snooping-checklist/).

## What the checksum covers

The ICMPv6 checksum is the one's complement of the one's complement sum over the IPv6 pseudo-header and the whole ICMPv6 message (RFC 4443 2.3). The pseudo-header is the 16-octet source address, 16-octet destination address, 4-octet upper-layer packet length, 3 zero octets, and 1 octet of next header (58); it does not include other IPv6 header fields or extension headers (RFC 8200 8.1). MLDv2 is the same: compute with the checksum field set to 0, and receivers must verify before processing (RFC 3810 5.1.2, 5.2.2).

- The Hop-by-Hop header containing Router Alert is not included
- Extra octets at the end indicated by the IPv6 Payload Length are included in verification (RFC 3810 5.1.12, 5.2.11)
- If the source/destination addresses or ICMPv6 length change along the way, the computation no longer matches (watch out when NAT66 and the like are in between)

## Symptoms when broken

- Routers and snooping-capable switches don't process the report and silently drop it. Because the destination is multicast, no ICMP error is returned either (RFC 4443 2.4)
- Joins disappear after a fixed time. The default query interval is 125 seconds and the robustness variable is 2 (RFC 3810 9), so video stops after a few minutes or channel switching gives a black screen
- Ports aren't registered in the MLD snooping table, so delivery floods all ports or conversely doesn't arrive
- The device's join list and the router's group list disagree

MLDv2 reports are ICMPv6 type 143 with destination ff02::16, and queries are type 130 (RFC 3810 5.2.14). If the router is MLDv1-only, v2 reports aren't interpreted, so include compatibility in your isolation.

## Wireshark display

Filter with `icmpv6.type == 143` or `icmpv6.type == 130`, and check whether the detail tree's Checksum shows [correct] or [invalid], or look at `icmpv6.checksum.status`. Expert information shows it as a Bad checksum.

But [invalid] doesn't necessarily mean "broken on the wire." With checksum offload left to the NIC, a capture taken on the sending side may show the field as 0 or garbage, and even if Wireshark marks it invalid, the packets actually sent are correct (Wireshark User's Guide 7.10). Received packets normally have correct values. Recent Wireshark may have validation disabled by default, in which case nothing is shown at all.

## Temporarily disabling offload to compare

- Linux: check the state with `ethtool -k eth0`, disable with `sudo ethtool -K eth0 tx off rx off`, restore with `sudo ethtool -K eth0 tx on rx on` (ethtool(8))
- Windows: check with `Get-NetAdapterChecksumOffload`, temporarily disable with `Disable-NetAdapterChecksumOffload -Name "*" -NoRestart`. The parameters are IPv4/TCP/UDP, and whether ICMPv6 is covered depends on the driver. Disabling can also stop RSS, RSC and LSO (Microsoft Learn)
- You can also disable only validation in Wireshark's protocol settings

## How to check

1. Capture both directions, reports and queries, on the same link (a mirror port or the device)
2. Check that the source is link-local, the destination ff02::16, hop limit 1, and whether Router Alert is present
3. Compute the checksum by hand and compare

```python
import struct

def cksum(src, dst, icmp):
    pseudo = src + dst + struct.pack("!I", len(icmp)) + b"\x00\x00\x00\x3a"
    d = pseudo + icmp
    if len(d) % 2:
        d += b"\x00"
    s = sum(struct.unpack("!%dH" % (len(d) // 2), d))
    while s >> 16:
        s = (s & 0xFFFF) + (s >> 16)
    return ~s & 0xFFFF

# SRC/DST are the IPv6 header values; ICMP is the whole ICMPv6 message with the checksum field set to 0
print(hex(cksum(bytes.fromhex(SRC), bytes.fromhex(DST), bytes.fromhex(ICMP))))
```

Right-click the ICMPv6 layer and copy the hex dump to extract just that layer. Meanwhile, compare join state on the device with `ip -6 maddr show` or `netsh interface ipv6 show joins`, and on the router with `show ipv6 mld groups` and similar (differs by model), and actually play the video to confirm.

| Item to check | What to look at |
| --- | --- |
| Destination | ff02::16 (reports) |
| Checksum | Non-zero; whether [invalid] comes from offload |
| Group | Device joins match the router's list |
| Reproduction | Playback continues for several minutes |

## How to roll back

Restore ethtool with `tx on rx on`, Windows with `Enable-NetAdapterChecksumOffload`, and Wireshark to the settings you changed. Also restore the router's MLD version and snooping settings to the recorded values one at a time, save, and reboot the devices. After rebooting, recheck IPv6 address acquisition, joined groups and video playback, and capture again to see whether checksums and groups match.

## Summary

- The checksum covers the pseudo-header and the whole MLDv2 message, not Router Alert
- Receivers verify before processing and silently drop invalid messages
- Most [invalid] displays are an artifact of checksum offload on the sending side
- Temporarily disable offload, compare with a manual computation, and restore settings at the end

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-14)
- IETF "RFC 4443: Internet Control Message Protocol (ICMPv6) for the IPv6 Specification": [Page](https://datatracker.ietf.org/doc/rfc4443/) (checked: 2026-12-14)
- IETF "RFC 8200: Internet Protocol, Version 6 (IPv6) Specification": [Page](https://datatracker.ietf.org/doc/rfc8200/) (checked: 2026-12-14)
- Wireshark "User's Guide 7.10. Checksums": [Page](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvChecksums.html) (checked: 2026-12-14)
- man7.org "ethtool(8)": [Page](https://man7.org/linux/man-pages/man8/ethtool.8.html) (checked: 2026-12-14)
- Microsoft Learn "Disable-NetAdapterChecksumOffload": [Page](https://learn.microsoft.com/en-us/powershell/module/netadapter/disable-netadapterchecksumoffload) (checked: 2026-12-14)

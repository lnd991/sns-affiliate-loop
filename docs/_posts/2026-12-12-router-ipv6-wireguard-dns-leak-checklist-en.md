---
layout: post
title: "Checklist for checking DNS leaks when connected via WireGuard"
description: "How DNS queries escape the tunnel when connected via WireGuard, how to check before and after connecting, settings that prevent leaks, using home DNS and external DNS differently, and reviewing after checking."
category: network
translation_key: router-ipv6-wireguard-dns-leak-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-wireguard-dns-leak-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1176.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Even with a WireGuard tunnel up, DNS queries alone can escape outside the tunnel. This is called a DNS leak: the server used for name resolution differs from the intended one. To organize where DNS is specified before connecting, see [the WireGuard DNS settings checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-dns-checklist/); for router-side changes [the router DNS settings checklist](/sns-affiliate-loop/en/2026/12/12/router-dns-settings-checklist/); and for overall home safety [the home network security checklist](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/).

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Where DNS is specified | Which takes priority: the DNS field in the WireGuard config, the host OS, or the browser's secure DNS (DoH) |
| Relationship with AllowedIPs | Whether the DNS server address is within the range routed through the tunnel |
| IPv6 DNS | Whether IPv6 DNS addresses from router advertisements (RA) or DHCPv6 remain on the host |
| Home DNS vs external DNS | Whether you need to resolve internal device names, or prioritize avoiding leaks |
| Hosts and browsers to check | Whether you know that settings differ per PC, smartphone and browser |
| How to revert | Whether the original DNS values, a copy of the config and how to clear the DNS cache are ready |

Leaks arise from the tunnel passing only a chosen range, not all traffic. DNS queries are normally small packets from the host to the DNS server's IP address. If that address is in AllowedIPs, they go through the tunnel; if not, the host sends them over the physical Wi-Fi or wired path. This happens easily with split tunnels that pass only the office or home range, or when the tunnel is IPv4-centric and an IPv6 route remains. Also, if the browser uses its own secure DNS, it bypasses the OS DNS settings and resolves names directly.

Home DNS is advantageous for resolving internal device names such as NAS and printers. External DNS more easily gives the same filtering or answers from anywhere, but cannot resolve internal names. Deciding first whether you want to avoid leaks or resolve internal names narrows down what to check.

## Checking after connecting

1. Record the host's DNS values before and after connecting. Show them with `ipconfig /all` on Windows, `scutil --dns` on macOS, and `resolvectl status` on Linux.
2. Run `nslookup example.com` and confirm the responding server is the configured DNS. To ask a specific server directly, specify it as in `nslookup example.com <DNS server address>`.
3. Resolve IPv6 names too. Run `nslookup -type=AAAA example.com` to see whether IPv6 DNS is being used.
4. Open a DNS leak test page in the browser and check that the resolver IP and location shown are as expected. If the DNS of your line or VPN provider appears, suspect a leak. Note that CDNs can make the location appear nearby, so prioritize the IP.
5. Resolve the names of home or office devices and check that internal names resolve.
6. Check whether secure DNS (DoH) is enabled in the browser. If it is, the OS DNS settings are not being used.
7. Disconnect the tunnel, run the same tests, and compare with the results while connected.

## Settings that prevent leaks

- Write a DNS server reachable from inside the tunnel in the DNS field of the WireGuard config.
- Include that DNS server's address in AllowedIPs. For a split tunnel, route at least the DNS address.
- If IPv6 DNS is not needed, disable IPv6 DNS on hosts, or configure the router not to distribute DNS in RA.
- Turn off the browser's DoH, or align it with using the tunnel's DNS.
- Check whether manually configured DNS remains on the host.

## Reviewing after checking

Test results can change over time. After switching lines, updating router firmware or updating the browser, check again with the same procedure. When a leak is found, change one setting at a time and rerun `nslookup` and the tests each time to isolate the cause.

## Summary

- Leaks occur when the DNS server address is outside the tunnel range, or when IPv6 or browser DoH remains
- Compare in order the host's DNS values, the `nslookup` responder, IPv6 name resolution and a leak test, before and after connecting
- Even after adding preventive settings, review with the same procedure whenever lines or devices change

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)

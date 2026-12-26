---
layout: post
title: "无法名称解析时的排查 — 从DNS顺次确认"
description: "无法名称解析时，整理按能否用IP地址连通、DNS缓存、DNS服务器的设置、路由器一侧的顺序排查的步骤。"
category: network
translation_key: dns-not-resolving
lang: zh-CN
permalink: /zh-cn/2026/12/15/dns-not-resolving/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52012.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

显示“找不到服务器”，Wi-Fi本身却连接着的情况时有发生。这时该怀疑的是负责名称解析的DNS。用能否以IP地址连接来排查，原因的位置就能看清。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="无法名称解析时按IP连接确认、缓存、DNS设置、路由器的顺序确认">
<defs><marker id="arr52012" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 用IP确认连接</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 缓存</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. DNS设置</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 路由器一侧</text>
</svg>
<figcaption>用名称打不开时，能否按数字打开，就能分辨是否DNS的问题。</figcaption>
</figure>

## 确认能否以IP地址连通

首先，看用IP地址的数字能否到达对方。在Windows中用命令提示符执行 `ping`，确认对默认网关和DNS服务器有无响应。用 `ipconfig` 确认当前的IP地址和DNS服务器是出发点。用数字连得上而用名称打不开时，问题不在线路或Wi-Fi，而在名称解析一侧。

## 清除DNS缓存

旧的解析结果留在缓存里，在对方地址刚变更后等时候，名称解析可能失败。Windows中可用 `ipconfig /flushdns` 清除DNS客户端缓存。Microsoft Learn的 `ipconfig` 解说中也记载了这个选项。清除后用浏览器再打开一次。

## 用名称查一下

使用 `nslookup`，能确认DNS服务器对指定的名称返回什么。Microsoft Learn的 `nslookup` 解说中说明了向DNS服务器查询的方法。返回名称查不到、超时之类的结果，就怀疑DNS服务器侧的设置或响应问题。Google Public DNS的故障排查中也介绍了确认对DNS的查询是否送达的步骤。

## 查看DNS服务器的设置与路由器一侧

IP地址为自动获取时，DNS服务器通常也由路由器下发。PC侧手动设置了DNS时，暂时改回自动设置试试。任何设备都无法名称解析时，路由器侧的DNS设置或重启路由器有时能解决。从更改设置之后立刻不调时，优先把该更改改回去。

## 按症状排查

| 症状 | 怀疑之处 | 确认的事 |
| --- | --- | --- |
| 只有名称打不开 | DNS缓存・设置 | `ipconfig /flushdns`、改回自动设置 |
| 用IP也到不了 | 线路・Wi-Fi | 用 `ping` 对网关的响应 |
| 只有特定网站打不开 | 对方侧的名称解析 | 用 `nslookup` 确认能否查到 |
| 所有设备都打不开 | 路由器一侧 | DNS设置与重启 |

## 总结

- 用名称打不开时，先确认能否以IP地址到达
- 用 `ipconfig` 查看当前的设置，缓存用 `/flushdns` 清除
- 用 `nslookup` 确认DNS服务器的响应
- 所有设备都发生时，确认路由器侧的设置与重启

线路本身的确认可参考《家庭互联网线路的选择方法》，整个家的网络环境也可参考《在家工作的家庭办公室网络》。

延伸阅读：《无法连接VPN时的确认 — 按线路・登录信息・应用设置・公司内联络排查》《LAN线缆指示灯不亮时的确认 — 按插接・端口・线缆・设置查看》《远程桌面延迟的排查 — 按线路・对方PC・显示负载・时间段查看》《IPv6连不上时 — 排查线路・路由器・终端》《[5GHz的SSID看不见时 — 终端与路由器都确认](/sns-affiliate-loop/zh-cn/2026/12/15/wifi-5ghz-invisible/)》。

## 参考资料

- Microsoft Learn“ipconfig”: [页面](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (确认日期: 2026-12-15)
- Microsoft Learn“nslookup”: [页面](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) (确认日期: 2026-12-15)
- Google for Developers“Troubleshooting | Public DNS”: [页面](https://developers.google.com/speed/public-dns/docs/troubleshooting) (确认日期: 2026-12-15)

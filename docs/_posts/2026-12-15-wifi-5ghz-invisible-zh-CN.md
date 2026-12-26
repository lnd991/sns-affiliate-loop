---
layout: post
title: "5GHz的SSID看不见时 — 终端与路由器都确认"
description: "5GHz的SSID不出现在终端的列表里时，整理按终端的支持、SSID的名称与设置、路由器侧的无线设置、距离与重启的顺序确认的步骤。"
category: network
translation_key: wifi-5ghz-invisible
lang: zh-CN
permalink: /zh-cn/2026/12/15/wifi-5ghz-invisible/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54022.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

明明看得见2.4GHz的SSID，却只有5GHz的SSID不出现在列表里。可能的原因有：终端侧不支持5GHz、路由器侧禁用了5GHz的SSID、命名方式难以区分等。从终端和路由器两侧按顺序确认。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="看不见5GHz的SSID时，按终端的支持、SSID的显示、路由器的无线设置、距离与重启的顺序确认">
<defs><marker id="arr54022" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 终端的支持</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54022)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. SSID的显示</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54022)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 路由器的设置</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54022)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 距离与重启</text>
</svg>
<figcaption>先分清看不见是终端侧还是路由器侧，就不容易改错设置的地方。</figcaption>
</figure>

## 看终端是否支持5GHz

首先确认该终端本身是否支持5GHz的Wi-Fi。老终端和一部分设备可能只有2.4GHz。也用别的新终端试试能否看到5GHz的SSID。别的终端也看不见时，怀疑路由器侧。终端的使用说明书或厂商的产品页面上可以确认支持的无线种类。

## 确认看得见的SSID的名称

看列表里出现的SSID在2.4GHz和5GHz上是不是同名。同名时，终端会自动切换连接目标，所以5GHz的SSID不会单独显示。在路由器的设置画面里，确认是分别命名了2.4GHz用和5GHz用的名称，还是设置为合并成一个SSID。Apple的推荐设置里也介绍了按频段分开命名的配置。

## 看路由器侧的无线设置

在路由器的管理画面里，确认5GHz的无线是否启用、SSID的广播是否开启。也看是否处于只有访客用Wi-Fi或子机功能等其他SSID被启用的设置。刚改完设置时，生效可能需要时间。固件旧时，按照厂商的指引更新。

## 拉近距离重新确认

把终端移到路由器附近，刷新列表。从远的房间难以找到、近处却看得见时，就成为考虑安装位置或中继的对象。刷新列表时，切换Wi-Fi的开与关、重启终端后再看一次。Microsoft的指引里也给出了刷新网络列表和靠近路由器尝试的步骤。

## 从症状排查

| 症状 | 可疑的地方 | 要确认的 |
| --- | --- | --- |
| 别的终端看得见 | 终端的支持 | 终端的规格与Wi-Fi设置 |
| 近处看得见 | 安装位置与距离 | 障碍物与放置地点 |
| 哪个终端都看不见 | 路由器的设置 | 5GHz无线的启用・禁用 |
| 同名只显示一个 | SSID的合并设置 | 按频段分开命名 |

改了SSID名或密码时，在已连接的终端上先删除该网络再加入一次。修不好时，逐个型号向厂商支持确认指引。

## 总结

- 比较终端是否支持5GHz、别的终端是否看得见
- 看2.4GHz和5GHz是否用了相同的SSID名
- 在路由器侧确认5GHz的无线是否启用
- 拉近后刷新列表，必要时重启

整体设置的重新审视可参考《[路由器设置的重新审视](/sns-affiliate-loop/zh-cn/2026/12/15/router-settings-review/)》，信号难以到达可参考《网状Wi-Fi的确认清单》，家庭Wi-Fi的安全设置可参考《家庭Wi-Fi的安全》。

## 参考资料

- Microsoft 支持“Fix Wi-Fi connection issues in Windows”: [页面](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (确认日期: 2026-12-15)
- Apple 支持“Recommended settings for Wi-Fi routers and access points”: [页面](https://support.apple.com/en-us/102766) (确认日期: 2026-12-15)
- 巴法络（BUFFALO）“常见问题”: [页面](https://www.buffalo.jp/support/faq/) (确认日期: 2026-12-15)

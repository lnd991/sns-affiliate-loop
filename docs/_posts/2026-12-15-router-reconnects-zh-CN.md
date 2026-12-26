---
layout: post
title: "Wi-Fi频繁重连时的排查步骤"
description: "Wi-Fi频繁断开又被重连时，整理按终端的省电设置、电波与信道、IP地址的取得、路由器的设置与固件的顺序确认的步骤。"
category: network
translation_key: router-reconnects
lang: zh-CN
permalink: /zh-cn/2026/12/15/router-reconnects/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52101.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

Wi-Fi每隔几分钟断开又连上，Web会议和网络作业就会中途停下。路由器的指示灯灭了再亮是“重启”，指示灯亮着只有终端断开是“重连”，可疑的地方不同。整理负担小的排查顺序。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Wi-Fi频繁重连时，按终端的设置、电波与干扰、IP地址、路由器本体的顺序确认">
<defs><marker id="arrRouterReconnects" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 终端的设置</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 电波・干扰</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. IP地址</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 路由器本体</text>
</svg>
<figcaption>重连频发时，从终端一侧按顺序确认；家中的终端都发生时看路由器本体。</figcaption>
</figure>

## 分开“重连”和“重启”

首先确认现象是哪一个。重启是指示灯灭一次，到重新点亮要几十秒到几分钟。重连是指示灯亮着，只有Wi-Fi图标断开，几秒后重新连上。Microsoft的支持说明，信号条上下动的时候是正在连接处理。是重连的话，先于电源和发热确认终端和IP地址。重启一侧的确认汇总在《路由器的重启频发时的确认》。

## 确认终端的省电设置

Windows的笔记本PC等，为了省电，Wi-Fi适配器会在一定时间断开，每次使用又重连。Microsoft的支持举出2点：在设备管理器的Wi-Fi适配器属性里去掉“为省电关闭此设备”的勾；把电源选项的“无线适配器设置”设为最高性能。同时把驱动更新到最新，就容易比较断开方式的变化。

## 重看电波与信道

接着是电波。Apple推荐把各频段的SSID统一成1个名字、信道设为自动、2.4GHz频段的宽度设为20MHz。2.4GHz频段容易与微波炉和蓝牙设备干扰，也可能与近邻的路由器同信道。Microsoft也介绍减少干扰的信道变更方法。距离、墙、金属制家具也有影响，放置场所的确认也可参考《[Wi-Fi出现到不了场所时的对策](/sns-affiliate-loop/zh-cn/2026/12/15/wifi-dead-zone/)》。

## 确认是否取得了IP地址

每次断开都变成“无互联网”的话，怀疑IP地址的取得。Windows在命令提示符执行 `ipconfig`，看IPv4地址是否变成 169.254.x.x。按Microsoft的支持，这是没能从路由器取得IP地址的状态，需要确认DHCP是否有效。用 `ipconfig /release` 和 `ipconfig /renew` 重新取，修不好的话看路由器的DHCP设置。DHCP服务器有多个的话地址重复会不稳定，所以Apple劝只留1台。租约（出租期间）也与断开的间隔有关。RFC 2131定义了终端请求延长、地址不正确时服务器返回拒绝应答、终端重新取设置的流程。

## 确认路由器的设置与固件

最后是路由器一侧。总务省面向自家Wi-Fi的指南举出5点：WPA2/WPA3的加密、不易被猜的密码、支持期限内的设备、最新固件、设置的定期确认。Apple也推荐固件的自动更新，和WPA3（有未对应设备时用WPA2/WPA3的迁移模式）。改了设置，在各终端删除网络后再重新加入就会反映。

## 从症状排查

| 症状 | 可疑的地方 | 要确认的 |
| --- | --- | --- |
| 每隔一定时间断开 | 终端的省电 | 适配器的电源管理、电源计划 |
| 特定房间或时段断开 | 电波・干扰 | 信道、2.4GHz的宽度、距离 |
| 断开后“无互联网” | IP地址 | 169.254.x.x、release与renew |
| 家中终端同时断开 | 路由器本体 | 固件、指示灯、连接台数 |

## 总结

- 指示灯重新点亮是重启，亮着是重连，分开判断
- 先确认终端的Wi-Fi适配器省电设置和驱动
- 重看信道与2.4GHz的宽度、SSID的统一
- 确认是否取得了IP地址，查DHCP的重复与租约
- 依然持续的话，把固件和加密的设置更新到最新

自家Wi-Fi整体的设置也可参考《自家Wi-Fi的安全设置》。

延伸阅读：[《夜里Wi-Fi才感觉慢时 — 用同样条件确认的顺序》](/sns-affiliate-loop/zh-cn/2026/12/15/wifi-slow-at-night/)。

## 参考资料

- Microsoft 支持“Fix Wi-Fi connection issues in Windows”: [页面](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (确认日期: 2026-12-15)
- Apple Support“Recommended settings for Wi-Fi routers and access points”: [页面](https://support.apple.com/en-us/102766) (确认日期: 2026-12-15)
- 总务省“关于无线LAN（Wi-Fi）的安全使用（确保安全性）”: [页面](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (确认日期: 2026-12-15)
- IETF RFC 2131“Dynamic Host Configuration Protocol”: [页面](https://www.rfc-editor.org/rfc/rfc2131) (确认日期: 2026-12-15)

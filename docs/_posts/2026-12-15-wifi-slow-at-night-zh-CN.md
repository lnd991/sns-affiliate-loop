---
layout: post
title: "只有晚上觉得Wi-Fi慢的时候 — 在相同条件下确认的顺序"
description: "只有晚上觉得Wi-Fi慢时，整理按时间段与场所、终端的连接目标、拥挤的使用方式、与有线的比较、重启路由器的顺序排查问题的步骤。"
category: network
translation_key: wifi-slow-at-night
lang: zh-CN
permalink: /zh-cn/2026/12/15/wifi-slow-at-night/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54021.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

明明白天没有问题，一到晚上Wi-Fi就变得很慢。可能的原因包括：家人使用重叠的时间段、终端移到了较远的房间、后台在同步或更新等。不要按自己猜测的顺序，而是在相同条件下边比较边确认。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="只有晚上慢的时候，按时间段与场所、终端的连接目标、拥挤的使用方式、用有线比较的顺序确认">
<defs><marker id="arr54021" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 时间段与场所</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54021)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 终端的连接目标</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54021)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 拥挤的使用方式</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54021)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 用有线比较</text>
</svg>
<figcaption>把晚上使用的条件统一起来再比较，就容易区分是时间段的问题，还是场所或终端的问题。</figcaption>
</figure>

## 统一时间段与场所再比较

首先，把白天和晚上使用的场所与终端统一起来。如果存在晚上只在卧室使用、白天在路由器附近使用之类的差别，就分不清是时间段的缘故还是场所的缘故。用同一台终端，尽量在同一个场所，白天和晚上都试一遍。也确认在其他终端上是否也慢，还是只有特定终端慢。

## 看终端连接着的SSID

取决于终端，当SSID分成2.4GHz和5GHz时，有时会自动连接到较远一侧的SSID。确认晚上使用的房间里连接着的SSID名称，并看在路由器附近是否也是同一个SSID。Microsoft的指引中也建议确认正在连接的Wi-Fi网络，必要时靠近路由器重新连接。

## 试着停掉晚上重叠的使用

家人同时看视频、下载游戏的时间段，线路的使用方式本身就重叠了。照片和视频向云端的同步、操作系统和应用的更新也常在晚上运行。先暂停同步和更新，再做同样的操作，看是否有改善。按顺序逐个停掉，就容易看清是哪一个造成了影响。

## 用有线比较

如果可以，把同一台终端用有线LAN连接，尝试同样的页面或工作。如果用有线晚上也慢，怀疑的就不是Wi-Fi，而是线路本身或时间段的拥堵。如果只有Wi-Fi慢，则重新审视路由器的安装位置、与周围电子设备的位置关系、终端与路由器的距离。Apple的路由器设置建议也敦促重新审视安装位置和设置。

## 从症状排查

| 症状 | 可疑之处 | 要确认的 |
| --- | --- | --- |
| 只有晚上，哪台终端都慢 | 线路的拥堵 | 停掉使用方式后重新确认 |
| 只有特定终端慢 | 终端的连接 | SSID、重新连接、重启 |
| 只有远的房间慢 | 安装位置与距离 | 路由器的位置、SSID的切换 |
| 用有线也慢 | 线路一侧 | 换时间段比较 |

到这里仍没有改善的话，重启路由器后在相同条件下再试。如果重启后暂时恢复但反复出现，则向厂商支持逐个型号确认指引。

## 总结

- 统一白天和晚上的场所与终端再比较
- 看连接着的SSID以及在远房间的连接状态
- 试着停掉晚上重叠的同步、更新、下载
- 与有线比较，区分问题在Wi-Fi一侧还是线路一侧

线路本身的确认可参考《家庭互联网线路的选择方法》，信号难以到达可参考《网状Wi-Fi的确认清单》，断断续续的症状可参考[路由器反复重新连接的时候](/sns-affiliate-loop/zh-cn/2026/12/15/router-reconnects/)。

## 参考资料

- Microsoft 支持“Why is my Internet connection so slow?”: [页面](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/why-is-my-internet-connection-so-slow) (确认日期: 2026-12-15)
- Microsoft 支持“Fix Wi-Fi connection issues in Windows”: [页面](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (确认日期: 2026-12-15)
- Apple 支持“Recommended settings for Wi-Fi routers and access points”: [页面](https://support.apple.com/en-us/102766) (确认日期: 2026-12-15)

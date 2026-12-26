---
layout: post
title: "重新审视中继器的设置 — 按连接状态・SSID・并用注意的顺序确认"
description: "重新审视中继器的设置时，整理按现状的记录、与主路由的连接状态、SSID与加密、与Mesh的并用、固件的顺序确认的步骤。"
category: network
translation_key: repeater-settings-review
lang: zh-CN
permalink: /zh-cn/2026/12/15/repeater-settings-review/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52225.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

中继器（repeater）往往按放置时的设置长期使用。主路由的更换、搬家、安全设置的变更、连接终端的增加一发生，就常常只有中继器拖着旧的设置。这里整理重新审视中继器的设置时确认的顺序。画面的项目名和显示的信息因机型而异，请把各公司的手册放在手边推进。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="中继器的设置重看，按记录、连接状态、SSID与加密、并用与更新的顺序确认">
<defs><marker id="arr-repeater-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 记录</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-settings-review)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 连接状态</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-settings-review)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. SSID・加密</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-settings-review)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 并用・更新</text>
</svg>
<figcaption>改设置之前记录现状，放置场所与连接的确认先做完。</figcaption>
</figure>

## 重新审视之前，写出现在的设置

登录管理画面，把中继器的SSID、主路由的SSID、连接模式（中继・桥接等）、加密方式、密码、固件版本记下来。项目名因机型而异，能保存画面截图或设置文件的话就留着。不仅为了变更后恢复原状，也为判断哪个设置现在还需要。路由器本体的点检按[重新审视路由器的设置 — 用定期点检整理要保留的设置与要删除的设置](/sns-affiliate-loop/zh-cn/2026/12/15/router-settings-review/)同样的顺序进行，就不用重复确认。

## 确认与主路由的连接状态

中继器放在主路由与终端的中间地点是基本。放在主路由旁边，中继的意义淡薄；放在电波弱的场所，中继器本身的连接就不稳定。管理画面常显示与主路由的电波强度和链路速度，数值低时换放置场所比较。哪个房间电波到不了的排查在《[Wi-Fi出现到不了场所时的对策](/sns-affiliate-loop/zh-cn/2026/12/15/wifi-dead-zone/)》中处理。

## 对齐SSID与加密的设置

中继器有继承主路由相同SSID的设置，和发出中继器独自SSID的设置。终端不自动切换、连接对象散乱等症状，原因常在SSID的发出方式。加密选WPA2或WPA3，密码定成不易被猜的。总务省面向家庭的指南也把加密方式、密码、固件的更新、设置的定期确认举为要点。

## 与Mesh功能的并用要看厂商的限制事项

把Mesh Wi-Fi和中继器混着用，连接方式有时不稳定。NEC的Aterm中继功能的连接确认信息里明确写着，Mesh网络与不使用Mesh功能的中继器的并用不保证动作。主路由和中继器的组合按型号单位对应不同，请确认各公司的连接确认信息。在考虑Mesh化的话，《Mesh Wi-Fi的导入前确认》也可参考。

## 确认固件与限制事项

更新会初始化设置、部分功能会变等注意，写在厂商的介绍里。更新前记下设置，以更新后重新连接为前提作业。Aterm的介绍要求，使用中继功能时必须用最新版的固件，阅读注记（限制事项）。支持期间结束的设备，更换也是选项。

## 变更后确认的项目

| 确认项目 | 看的地方 | 判断的标准 |
| --- | --- | --- |
| 与主路由的电波强度 | 中继器的管理画面 | 是否放在了弱的场所 |
| 终端的连接对象 | 终端的Wi-Fi设置 | 是否连上了预想的SSID |
| 加密方式 | 中继器的设置画面 | 是否WPA2或WPA3 |
| 固件 | 管理画面 | 是否最新版 |
| 连接台数 | 中继器的管理画面 | 是否有预想外的终端连着 |

## 总结

- 变更前记录SSID、连接模式、加密、固件
- 看与主路由的电波强度，先调整放置场所
- 与Mesh的并用，按厂商的连接确认信息和限制事项逐型号确认

延伸阅读：[《重新审视Mesh Wi-Fi设备的设置 — 从节点的配置到漫游都点检》](/sns-affiliate-loop/zh-cn/2026/12/15/mesh-device-settings-review/)。

## 参考资料

- 总务省“关于无线LAN（Wi-Fi）的安全使用（确保安全性）”: [页面](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (确认日期: 2026-12-15)
- NEC Platforms“Aterm系列 Wi-Fi（无线LAN）中继功能 连接确认信息”: [页面](https://www.aterm.jp/support/connect/relay/index.html) (确认日期: 2026-12-15)
- Buffalo“客户支持”: [页面](https://www.buffalo.jp/support/) (确认日期: 2026-12-15)

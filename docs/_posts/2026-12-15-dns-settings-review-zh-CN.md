---
layout: post
title: "重看DNS设置 — 检查家庭名称解析的项目与恢复方法"
description: "重看DNS设置时，整理当前值的记录、确认PC・路由器・终端的哪一层在指定、优先查看的项目、更改后的测试与恢复方法。"
category: network
translation_key: dns-settings-review
lang: zh-CN
permalink: /zh-cn/2026/12/15/dns-settings-review/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52085.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

线路更换、路由器更换、工作用终端的追加。在这些时机的前后，有时只有DNS的设置旧着留下。重看的目的不是塞进“变快的设置”，而是掌握现在哪里指定了什么，减少无法说明的覆盖。前提是更改之前先做成能恢复的状态。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="DNS设置的重看按记录、现状确认、优先项目、逐项更改、确认与记录的顺序进行">
<defs><marker id="arr-dns-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="76" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 记录</text>
<path d="M144 75H168" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="168" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="236" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 现状确认</text>
<path d="M304 75H328" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="328" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="396" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 优先项目</text>
<path d="M464 75H488" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="488" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="556" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 逐项更改</text>
<path d="M624 75H648" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="648" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="716" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. 确认与记录</text>
</svg>
<figcaption>更改之前先记录，从优先度高的项目逐项进行，结束后更新记录。</figcaption>
</figure>

## 重看之前记下当前的设置

Windows用命令提示符执行 `ipconfig /all`，就能一览包含各适配器的DNS服务器地址在内的设置。Microsoft Learn的解说中也记载，ipconfig是用于显示TCP/IP的设置值和更新DNS设置的命令。也打开路由器的管理画面、智能手机的Wi-Fi设置，同样记下当前值。Google Public DNS的步骤也推荐更改前先记下当前的服务器地址。把日期・理由・原值3点留在备忘里，不调时恢复的判断就快。

## 设置分为“PC・路由器・终端”

DNS的指定不只是一处。路由器用DHCP分发给全部终端的值、PC上手动输入的值、智能手机的“私人DNS”和浏览器的DoH（经HTTPS的DNS）等，有多个层。Cloudflare的1.1.1.1的说明中也解释，默认使用ISP的DNS服务器，可按终端或路由器选择更改目标。PC上残留手动设置时，有时比路由器侧的值优先。首先按层整理“自动还是手动”，也确认是否把相同的DNS地址同时填进了主和辅。Google也指导，为可靠性设置至少2个地址，不要指定相同的值。

## 优先查看的项目

不要一次全部更改，按下面的顺序确认。

- 是否残留没有理由的手动设置（原则改回自动获取看情况）
- 前运营商或旧路由器的地址是否残留在IPv4・IPv6的哪一侧
- 辅DNS是否未设置，或与主DNS是相同的值
- VPN、浏览器、终端的设置是否覆盖了DNS
- 包括家人的终端在内，是否出现相同的症状

路由器侧的检查项目在《[重看路由器的设置](/sns-affiliate-loop/zh-cn/2026/12/15/router-settings-review/)》一文中，Wi-Fi侧的设置在《重看Wi-Fi的设置》一文中处理。

## 从症状决定查看之处

DNS的角色分为代行查询的解析器（resolver）与持有域信息的权威服务器（RFC 1034）。只有某网站异常的情况与全部名称都查不到的情况，怀疑的地方不同。

| 症状 | 先查看之处 | 确认的事 |
| --- | --- | --- |
| 所有终端名称都查不到 | 路由器 | 上游的DNS、重启 |
| 只有特定的PC | PC的设置 | 手动DNS、VPN、hosts |
| 只有特定的网站打不开 | 终端・浏览器 | 缓存、DoH、私人DNS |
| 更改设置之后立刻不调 | 刚才的更改 | 改回原值 |
| 只有外出时打不开 | 终端 | 每个网络的单独设置 |

## 更改逐项进行，做到确认与记录

更改后，用 `ipconfig /flushdns` 清除DNS的缓存，用浏览器重新打开。Microsoft Learn也说明了DNS出问题时清除缓存的用途。Google的步骤中介绍了尝试用名称打开、用IP地址打开的方法。用IP打得开而用名称打不开时，怀疑DNS的设置。反过来两者都打不开时，先确认线路或Wi-Fi侧。名称解析的排查汇总在[无法名称解析时一文](/sns-affiliate-loop/zh-cn/2026/12/15/dns-not-resolving/)中。使用一段时间有问题就恢复原值，最后重新记录更改日・值・理由。

## 总结

- 重看不是更改，从记录PC・路由器・终端的当前值开始
- 手动设置没有理由就改回自动获取，IPv4和IPv6都看
- 主与辅设为不同的地址，按层确认覆盖的来源
- 更改逐项进行，清除缓存与用名称・IP的双重确认配套
- 有问题就恢复原值，更新更改日・值・理由

## 参考资料

- Google for Developers“Get Started | Public DNS”: [页面](https://developers.google.com/speed/public-dns/docs/using) (确认日期: 2026-12-15)
- Cloudflare Docs“Set up | 1.1.1.1”: [页面](https://developers.cloudflare.com/1.1.1.1/setup/) (确认日期: 2026-12-15)
- Microsoft Learn“ipconfig”: [页面](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (确认日期: 2026-12-15)
- RFC 1034“Domain Names - Concepts and Facilities”: [页面](https://www.rfc-editor.org/rfc/rfc1034.html) (确认日期: 2026-12-15)

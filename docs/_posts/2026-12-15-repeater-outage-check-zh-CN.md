---
layout: post
title: "确认是不是中继器的故障 — 按主路由・中继器・线路的顺序排查"
description: "Wi-Fi中继器不调时，整理按连接对象的确认、放置场所、中继器的设置、主路由或线路侧的故障的顺序排查的步骤。"
category: network
translation_key: repeater-outage-check
lang: zh-CN
permalink: /zh-cn/2026/12/15/repeater-outage-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52223.svgaffiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BITNH+2LH2R6+5XO8+5ZEMQ"
affiliate_advertiser: "即モバ"

---

为延伸家中的Wi-Fi而放置的中继器不调时，会想把主路由和线路也怀疑上。但中继器只是夹在“主路由与终端之间”的1跳。排查按是否连着中继器、能否从主路由收到电波、是否线路侧的顺序推进是捷径。本简体中文版不包含日文版的联盟营销链接。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="确认中继器的故障时，按连接对象的确认、症状的记录、放置场所、设置与主路由、线路与咨询的顺序推进">
<defs><marker id="arr-repeater-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 确认连接对象</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. 记录症状</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. 放置场所</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 设置・主路由</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 线路・咨询</text>
</svg>
<figcaption>中继器是夹在中间的设备，所以按顺序确认终端侧和主路由侧两方。</figcaption>
</figure>

## 先确认“是否连着中继器”

确认终端显示的SSID。主路由和中继器是相同SSID的话，分不清连着哪一个。TP-Link的设置步骤里，为了切实区分主路由和中继器，也推荐改写中继器一侧的SSID。把SSID分开，“能连中继器但不能通信”“中继器的SSID本身看不见”就能分开考虑。

## 记录症状，分开可疑的地方

把“从什么时候、哪个终端、做不了什么”用1句备忘。同样是“连不上”，可疑的地方随症状而变。

| 症状 | 先怀疑的地方 | 确认的方法 |
| --- | --- | --- |
| 中继器的SSID不出 | 中继器的电源・故障 | 电源、指示灯、管理画面 |
| 能连中继器但慢・断 | 放置场所・电波的接收 | 与主路由的距离、障碍物、带宽 |
| 只经中继器不能通信 | 中继器的设置・与主路由的相性 | 管理画面、主路由的DHCP或MAC过滤 |
| 直接连主路由也不行 | 主路由・线路 | 用有线试、看故障信息 |
| 只有特定终端不行 | 终端侧 | 用别的终端比是否相同 |

## 确认放置场所与电波的接收

中继器接收主路由的电波再送出。离主路由太远，收到的电波弱，中继了品质也上不去。放在主路由与电波到不了场所的中间附近，离开障碍物和微波炉等干扰源。换了位置，就在同一场所・同一终端做同样的确认比较结果，不要一次改多个条件。断线频发时，《Wi-Fi断开时的排查》也可参考。

## 看中继器的管理画面与设置

在中继器的管理画面，确认到主路由的连接状态、SSID、安全方式、固件的版本。初始设置，一般的流程是连上中继器的SSID后打开管理画面，扫描主路由的SSID输入密码（TP-Link的步骤）。该公司提醒，主路由一侧MAC地址过滤有效、DHCP服务器无效、隐身SSID有效时，中继器有时连不上主路由。改了设置就1个1个试。

## 排除主路由・线路侧的可能性

在中继器附近直接连主路由的SSID，试试能否打开同样的网站。直连主路由能用只经中继器不行就是中继器侧，都不行就是主路由或线路侧。有线LAN也是同样症状的话，中继器外侧的可能性高。在同一时段确认线路运营商（NTT东日本等）的故障信息。终端显示“已连接”也可能因DHCP收不到地址而不能通信，租约到期之前会一直用旧地址（RFC 2131）。排查的全貌汇总在《确认是不是Wi-Fi的故障》，主路由一侧汇总在[确认是不是路由器的故障 — 按线路・路由器・终端的顺序排查](/sns-affiliate-loop/zh-cn/2026/12/15/router-outage-check/)。

## 总结

- 最先用SSID确认“是否连着中继器”，主路由和中继器的SSID分开
- 记录症状，换了放置场所就在同样条件下比较，1个1个试
- 按直连主路由・有线・故障信息的顺序排除外侧的可能性
- 修不好的话，附上型号、固件版本、发生时刻、试过的步骤去咨询

延伸阅读:[中继器放置位置的确定 — 按与主路由的距离・高度・障碍物的顺序确认](/sns-affiliate-loop/zh-cn/2026/12/15/repeater-placement/)。

## 参考资料

- TP-Link“关于中继器的初始设置（网页浏览器）”: [页面](https://www.tp-link.com/jp/support/faq/1577/) (确认日期: 2026-12-15)
- TP-Link“关于无线LAN中继器的初始设置步骤”: [页面](https://www.tp-link.com/jp/support/faq/1699/) (确认日期: 2026-12-15)
- NTT东日本“关于故障・障碍・灾害”: [页面](https://www.ntt-east.co.jp/info/trouble.html) (确认日期: 2026-12-15)
- RFC 2131“Dynamic Host Configuration Protocol”: [页面](https://www.rfc-editor.org/rfc/rfc2131) (确认日期: 2026-12-15)

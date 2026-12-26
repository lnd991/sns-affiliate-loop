---
layout: post
title: "确认是不是路由器的故障 — 按线路・路由器・终端的顺序排查"
description: "连不上互联网时，整理按线路运营商的故障、路由器的不调、终端侧的问题顺序排查的确认步骤。"
category: network
translation_key: router-outage-check
lang: zh-CN
permalink: /zh-cn/2026/12/15/router-outage-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52076.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

互联网突然连不上，最先想怀疑路由器。但若是线路运营商的故障，重启也好更换也好路由器都不会有变化。相反若路由器是原因，等故障信息也不会恢复。先分开“线路侧还是终端侧”确认。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="确认路由器的故障时，按症状的记录、指示灯与管理画面、线路侧的故障信息、直连的比较、重启与咨询的顺序推进">
<defs><marker id="arr-router-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 记录症状</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. 指示灯・画面</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. 线路的故障信息</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 直连与比较</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 重启・咨询</text>
</svg>
<figcaption>先排除线路侧的可能性，再怀疑路由器和终端，弯路就少。</figcaption>
</figure>

## 先用1句记录症状

排查之前，把“从什么时候、哪个终端、做不了什么”记下。是网页打不开、只有特定应用、还是Wi-Fi连着，可疑的地方不同。别的终端也一样的话影响广，只有1台的话终端侧可能性高。时刻也留下。

## 用指示灯和管理画面看状态

本体指示灯一般分成电源、线路侧、LAN、Wi-Fi等。颜色和点灯・闪烁的意思因机型而异，所以不要只凭外观断定故障，与使用说明书对照。管理画面确认线路侧的连接状态、IP地址的取得状况、固件的版本。读法在《确认路由器指示灯意思》一文中详细讨论。

## 看线路运营商・提供商的故障信息

NTT东日本在官方网站公开通信服务的故障・障碍・灾害相关通知。请在同一时段确认签约的线路运营商和提供商的故障信息。按地区一揽子的故障或维护中的话，动路由器也解决不了。停电和工程的影响也一起看。

| 症状 | 先怀疑的地方 | 确认的方法 |
| --- | --- | --- |
| 所有终端都连不上 | 线路侧・路由器 | 故障信息、指示灯、重启 |
| 只有1台连不上 | 终端侧 | 用别的终端试、终端的Wi-Fi设置 |
| Wi-Fi看得见但不能通信 | 路由器〜线路 | 管理画面的连接状态 |
| 只有速度上不去 | 线路・电波・终端 | 与直连比较、统一测定条件 |

## 直连比较，缩小范围

可能的话，把PC不连路由器而直接连到线路终端装置（ONU・调制解调器），与经路由器时比较同样的网站。TP-Link也介绍经路由器与不经过时比较同样条件下载的方法。直连有改善就是路由器侧，不行的话剩下线路侧或PC侧。无线的话也看与有线的差异。速度可参考《路由器速度上不去时要确认的事》一文。

## 重启与布线1个1个确认

重启，基本是关掉线路终端装置和路由器的电源，稍等之后按线路终端装置、路由器的顺序开回去。线缆不要搞错线路侧和LAN侧的插口。TP-Link也介绍重启后速度会变。不要反复多次，1次1次确认结果。重启后取得不了IP地址时，可能是DHCP没有应答。DHCP是把地址出租一定期间的机制，没有应答时终端会用到期限为止一直用旧地址（RFC 2131）。

## 依然修不好时的咨询对象

没有线路侧的故障、直连也没有改善、多个终端同样症状的话，向提供商或线路运营商咨询。直连能用只经路由器不调的话，厂商支持更合适。联系之前，把型号、固件版本、发生时刻、指示灯状态、试过的步骤汇总，说明就短。断线或重启频发时也请确认《[路由器的重新连接与重启频发时](/sns-affiliate-loop/zh-cn/2026/12/15/router-reconnects/)》一文。

## 总结

- 最先分开“线路侧・路由器・终端”的哪里，记录症状和时刻
- 指示灯的意思因机型而异，所以用使用说明书和管理画面确认
- 看运营商的故障信息之后，用与直连的比较缩小原因的地方
- 重启1次1次确认结果，修不好的话附上型号和经过去咨询

延伸阅读：《确认是不是有线LAN的故障 — 按线缆・端口・线路的顺序排查》《确认是不是光线路的故障 — 用ONU的指示灯与工程・故障信息排查》《确认是不是VPN的故障 — 排查的顺序与要记录的项目》《[确认是不是中继器的故障 — 按主路由・中继器・线路的顺序排查](/sns-affiliate-loop/zh-cn/2026/12/15/repeater-outage-check/)》《确认是不是ONU的故障 — 按电源・指示灯・线缆的顺序点检》《确认是不是Mesh Wi-Fi设备的故障 — 分开子机离线与线路停止的步骤》。

## 参考资料

- NTT东日本“关于故障・障碍・灾害”: [页面](https://www.ntt-east.co.jp/info/trouble.html) (确认日期: 2026-12-15)
- TP-Link“关于路由器的速度”: [页面](https://www.tp-link.com/jp/support/faq/690/) (确认日期: 2026-12-15)
- RFC 2131“Dynamic Host Configuration Protocol”: [页面](https://www.rfc-editor.org/rfc/rfc2131) (确认日期: 2026-12-15)

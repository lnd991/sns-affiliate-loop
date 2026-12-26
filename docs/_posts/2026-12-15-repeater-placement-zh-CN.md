---
layout: post
title: "中继器放置位置的确定 — 按与主路由的距离・高度・障碍物的顺序确认"
description: "定中继器的放置位置时，按与主路由的距离、高度与朝向、障碍物、变更后的比较方法，以厂商的介绍为依据按顺序整理。"
category: network
translation_key: repeater-placement
lang: zh-CN
permalink: /zh-cn/2026/12/15/repeater-placement/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52256.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

中继器（repeater）是把主路由的电波重新送出的设备。放错位置就没有效果。以厂商的介绍为依据，整理决定的顺序。

<figure class="article-figure">
<svg viewBox="0 0 800 190" width="100%" role="img" aria-label="中继器放在主路由与使用房间之间、主路由电波能到达的范围内">
<defs><marker id="arr-repeater-placement" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<ellipse cx="120" cy="85" rx="230" ry="60" fill="none" stroke="#6366f1" stroke-width="1.5" stroke-dasharray="6 6"/>
<text x="120" y="14" text-anchor="middle" fill="#6366f1" font-size="13">主路由电波能到达的范围</text>
<rect x="35" y="57" width="140" height="56" rx="10" fill="#312e81"/>
<text x="105" y="91" text-anchor="middle" fill="#ffffff" font-size="16">主路由</text>
<rect x="330" y="57" width="140" height="56" rx="10" fill="#312e81"/>
<text x="400" y="91" text-anchor="middle" fill="#ffffff" font-size="16">中继器</text>
<rect x="625" y="57" width="140" height="56" rx="10" fill="#312e81"/>
<text x="695" y="91" text-anchor="middle" fill="#ffffff" font-size="16">使用的房间</text>
<path d="M180 85H320" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-placement)"/>
<path d="M475 85H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-placement)"/>
<text x="250" y="168" text-anchor="middle" fill="#4b5563" font-size="13">主路由与使用房间的中间附近</text>
<text x="545" y="168" text-anchor="middle" fill="#4b5563" font-size="13">太近太远效果都会变差</text>
</svg>
<figcaption>中继器放在主路由电波能到达的范围内、主路由与使用房间的中间地点。</figcaption>
</figure>

## 中继器放在“主路由与使用房间之间”

TP-Link介绍，把中继器放在路由器与使用终端的中间地点较好。但需要在主路由电波能到达的范围内。主路由旁边意义不大，到不了的房间深处连不上。先定想用的房间和主路由，找它们之间。候选地点，把智能手机等连到主路由的SSID，也确认能否打开网页。能打开就在主路由的范围内。TP-Link举出，作为几乎没有障碍物、主路由电波良好时的标准，外置天线的中继器约12m，内置的约10m远的场所。数值作为标准使用，按实际的连接情况判断。到不了场所的排查在《[Wi-Fi出现到不了场所时的对策](/sns-affiliate-loop/zh-cn/2026/12/15/wifi-dead-zone/)》中处理。

## 对齐高度与朝向

Buffalo说明，Wi-Fi的电波以路由器为中心球状扩散，所以放在家的中心较好。中继器也避开地板和角落，放在容易取得通视的高度。TP-Link举出：放在与主路由差不多高度的架子上、天线垂直立起、正面朝向主路由。架子避免金属制。电波通视越好越容易到达，所以也避开家具的阴影和电视背面。

## 避开吸收电波的东西・反射电波的东西

TP-Link介绍，避开镜子、大块金属、墙壁、柜子，离开微波炉、无绳电话、冰箱等。水槽旁边也避开。微波炉只有使用中会干扰，症状随时间段变化时怀疑附近的设备。避不开障碍物时，也有把中继器设为AP模式用LAN线缆连接的方法（TP-Link）。

## 换了放置场所，在同样条件下比较

一次改多个条件，就分不清什么起了作用。场所、高度、朝向1个1个改，用同样的终端・场所・时段比较。把变更前后的场所和数值备忘，恢复原状时也不为难。用电源插排调整更容易（TP-Link）。把主路由和中继器的SSID分开，就容易确认连着哪一个（TP-Link）。设置的重看请参考[重新审视中继器的设置 — 按连接状态・SSID・并用注意的顺序确认](/sns-affiliate-loop/zh-cn/2026/12/15/repeater-settings-review/)。

## 即便如此也不改善时

- 中继器附近也慢: 离主路由远、有障碍物
- 使用的房间不改善: 中继器太远、朝向不对
- 有时断开: 微波炉等的干扰、位置太低

范围扩不开时，也重看设备的组合。TP-Link说明，终端未必会自动切换到附近的接入点，必要时需要换成对应Mesh的设备。要Mesh化的话，在《Mesh Wi-Fi的导入前确认》确认台数和放置位置。

## 总结

- 放在主路由与使用房间之间、主路由电波能到达的范围内
- 避开地板和角落，与主路由同样高度、正面朝向
- 避开金属・水・微波炉，条件1个1个改着比较

## 参考资料

- TP-Link“寻找中继器最佳放置位置的方法”: [页面](https://www.tp-link.com/jp/support/faq/3103/) (确认日期: 2026-12-15)
- TP-Link“放置了中继器却不能如愿扩展范围时”: [页面](https://www.tp-link.com/jp/support/faq/3052/) (确认日期: 2026-12-15)
- Buffalo“Wi-Fi电波的传播方式”: [页面](https://www.buffalo.jp/topics/select/detail/wifi-radiowave.html) (确认日期: 2026-12-15)

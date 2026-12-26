---
layout: post
title: "重新审视Mesh Wi-Fi设备的设置 — 从节点的摆放到漫游逐一检查"
description: "重新审视Mesh Wi-Fi的设置时，整理按现状的记录、节点的摆放与连接方式、SSID与频段、漫游、IP地址、更新与保护的顺序确认的步骤。"
category: network
translation_key: mesh-device-settings-review
lang: zh-CN
permalink: /zh-cn/2026/12/15/mesh-device-settings-review/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52226.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

Mesh Wi-Fi是多台设备作为一个网络工作的机制。增加节点时、搬家或改变布局使摆放位置变化时、固件更新时，设置会在不知不觉间与"现在的住所"不再匹配。重新审视的目的不是把全部初始化，而是在保留现状的同时，把不起作用的设置和危险的设置逐个修正。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Mesh Wi-Fi的设置重新审视按记录、摆放与连接、SSID与频段、漫游、更新与保护的顺序推进">
<defs><marker id="arr-mesh-device-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 记录</text>
<path d="M152 75H168" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="168" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="240" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. 摆放・连接</text>
<path d="M312 75H328" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="328" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="400" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. SSID・频段</text>
<path d="M472 75H488" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="488" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="560" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 漫游</text>
<path d="M632 75H648" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="648" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="720" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 更新・保护</text>
</svg>
<figcaption>变更不要一次汇总，先记录再按项目推进，出问题时就能切分。</figcaption>
</figure>

## 决定重新审视的顺序，记录现状

进入管理画面之前，写出哪个节点是主机哪个是子机、各节点是有线还是无线连接、固件版本是否一致。SSID、密码、DHCP的范围、固定设备的列表也记下来。变更前把设置写出来，就能进行切分。路由器单体的设置整理可参考[重新审视路由器的设置](/sns-affiliate-loop/zh-cn/2026/12/15/router-settings-review/)，导入前的确认项目也可参考Mesh Wi-Fi的导入前确认。

## 确认节点的摆放与回程链路

Mesh中节点互相连接中继电波。子机离主机太远，即使电波能到达终端，连接节点间的线路（回程链路）也会变细，速度上不去。以1个楼层1台为大致标准，减少跨越地板或墙壁的次数，避开微波炉、金属架子、水槽旁边。宅内有LAN布线的话，改为有线回程链路就能减少节点间的无线。到不了房间的切分汇总在[Wi-Fi出现到不了场所时的对策](/sns-affiliate-loop/zh-cn/2026/12/15/wifi-dead-zone/)一文中。

## 整理SSID与频段的设计

Wi-Fi Alliance说明，Wi-Fi EasyMesh让多个接入点联动构成一个网络，并随状况的变化把终端引导到更好的接入点。为了终端不残留在旧的SSID上，删掉不用的SSID，平时用的网络与访客用分开。像2.4GHz给家电和IoT设备、5GHz・6GHz给工作的PC和Web会议用这样定好分工，就容易判断连接处。频段引导（band steering）的效果因终端而异，切分中也有临时准备按频段分开的SSID的方法。

## 确认漫游与连接处

即使在同一个家里，终端有时不切换到近处的节点，一直连着远的节点。在终端的管理画面看着连接处的节点与电波强度，移动房间确认。EasyMesh被认为具有把终端引导到最优连接、避开干扰的功能，但支持取决于设备与终端的组合。不切换时，按节点的位置、固件、终端一侧的省电设置的顺序怀疑。

## 整理IP地址与DHCP

家庭内的IP地址，一般使用RFC 1918中定义的私有地址（10.x、172.16〜31.x、192.168.x）。DHCP在RFC 2131中定义了自动・动态・手动的分配。Mesh中变成双重路由器时，每台设备运行不同的DHCP服务器，成为打印机或NAS找不到的原因。把分发DHCP的设备限定为1台，打印机等用固定分配或保留管理。本地名称解析保留了 home.arpa，设备名的设置也能按这个思路整理（RFC 8375）。

## 收紧更新与管理者设置

最后，把全部节点的固件更新到同一系流，把管理画面的密码逐台设备改成强的。加密选择所支持的最新的方式（WPA3，困难的话WPA2），不用的功能（来自外部的管理、WPS的常时启用、旧的兼容模式）只在需要的时候启用。变更后备份设置，在一览表中附上日期保存。

## 总结

- 变更前记录连接中的节点、连接方式、SSID、DHCP范围
- 节点间减少距离与障碍物，可能的话改为有线回程链路
- 定好SSID与频段的分工，漫游用连接处与电波强度确认
- 把分发DHCP的设备限定为1台，把固定分配列成一览
- 更新全部节点，统一管理者密码与加密方式

## 参考资料

- Wi-Fi Alliance"Alternative Topologies"（Wi-Fi EasyMesh的说明）: [页面](https://www.wi-fi.org/alternative-topologies) (确认日期: 2026-12-15)
- IETF RFC 1918"Address Allocation for Private Internets": [文档](https://www.rfc-editor.org/rfc/rfc1918.html) (确认日期: 2026-12-15)
- IETF RFC 2131"Dynamic Host Configuration Protocol": [文档](https://www.rfc-editor.org/rfc/rfc2131.html) (确认日期: 2026-12-15)
- IETF RFC 8375"Special-Use Domain 'home.arpa.'": [文档](https://www.rfc-editor.org/rfc/rfc8375.html) (确认日期: 2026-12-15)

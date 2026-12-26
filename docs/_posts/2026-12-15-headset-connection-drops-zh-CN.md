---
layout: post
title: "耳麦连接断开时的排查方法"
description: "整理耳麦连接断开时，按断开方式的记录、各连接方式的确认、蓝牙省电与干扰、会议应用设置的顺序缩小原因的步骤。"
category: device
translation_key: headset-connection-drops
lang: zh-CN
permalink: /zh-cn/2026/12/15/headset-connection-drops/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52009.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

会议中途声音消失。只有麦克风断开。从睡眠恢复后每次都断。同样是“连接断开”，有线还是蓝牙、音频还是麦克风，看的地方就不同。在换新之前，把断开方式与连接方式当线索缩小原因的手法整理出来。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="记下断开方式，确认连接方式，再按省电与驱动程序、干扰与距离、用其他设备确认的顺序排查">
<defs><marker id="arr-headset-connection-drops" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 记录断开方式</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-headset-connection-drops)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 连接方式</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-headset-connection-drops)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 省电・干扰</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-headset-connection-drops)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 用其他设备确认</text>
</svg>
<figcaption>先记录，再按连接方式逐项确认，最后分辨是耳麦还是PC。</figcaption>
</figure>

## 先记录断开的方式

要记录的是：断开的时刻与到恢复的时间、回不回得来、是不是只在睡眠恢复后、是不是只在用会议应用时、只有音频还是只有麦克风。蓝牙耳麦在无操作时会休眠，到重新开始有时要几秒，所以先看这种程度的断开是否在规格范围内，就能避免不必要的设置更改。

## 按连接方式分开看的地方

| 连接方式 | 常见的断开方式 | 最先看的地方 |
| --- | --- | --- |
| USB・USB-C | 线缆一动就断 | 线缆、端口、集线器 |
| 3.5mm | 插头角度变化时一边断 | 插入、延长线 |
| Bluetooth | 离远了就断、睡眠后断 | 省电、驱动程序、干扰 |

USB连接拔下集线器，直接连到PC本体的别的端口。Microsoft的声音故障说明里，也把用别的USB端口试耳机列入步骤。3.5mm要插到底，在拔掉延长线和转接器的状态下也比较。蓝牙的基本做法是先把设备删除再重新添加。

## 确认蓝牙的断开

Microsoft把省电设置、旧的驱动程序、暂时性的故障列为蓝牙断开的原因。

1. 确认耳麦的剩余电量与PC的蓝牙是否开启
2. 把节电功能（Energy Saver）暂时关掉
3. 右键点击设备管理器里的蓝牙设备，在“电源管理”选项卡去掉“允许计算机关闭此设备以节约电源”的勾选
4. 打开 `services.msc`，重启“Bluetooth 支持服务”
5. 更新蓝牙驱动程序

耳麦保持与别的PC或智能手机处于已连接状态的话，连接有时会移到那边。先解除不使用的设备一侧的登记再试。

## 重新审视USB端口与干扰

Microsoft说明，插在USB 3.0端口的未屏蔽USB设备，有时会与蓝牙的电波干扰。USB蓝牙适配器改变端口位置，不要在它与耳麦之间隔着桌子或金属。

## 只在会议中断开时也看应用一侧

OS上连接还持续、只有会议中掉线的话，怀疑应用一侧。在会议应用的设置里，确认扬声器和麦克风是否为同一耳麦、是否选中了别的输出目标。蓝牙耳麦中，有的机型用麦克风时会切到通话用的模式，音质与延迟改变。列表里同时出现“耳麦”与“头戴式耳机”两个名称时就是这个差别。会前用测试功能确认也有效。

## 修不好时进行排查

- 在同一台PC试别的耳麦 → 不断就是耳麦一侧
- 把同一耳麦试别的PC → 不断就是PC一侧
- 比较经集线器与直连 → 有差别就是集线器

哪台PC都断的话怀疑耳麦本体，向厂家咨询。同一台PC其他蓝牙设备也断的话，就是适配器或驱动程序一侧。不被识别时可参考[耳麦不被识别时的确认顺序](/sns-affiliate-loop/zh-cn/2026/12/15/headset-not-detected/)，声音延迟时可参考《[蓝牙耳机声音延迟时](/sns-affiliate-loop/zh-cn/2026/12/15/bluetooth-audio-delay/)》，设备的选择可参考《居家办公的耳麦选择》。

## 总结

- 记录断开方式之后再确认
- 按连接方式分开看的地方
- 按省电、驱动程序、干扰、应用设置的顺序确认
- 用别的耳麦・别的PC・有无集线器排查

延伸阅读：《麦克风连接断开时的排查》《鼠标连接断开时的排查 — 从断开方式与连接方式缩小原因》《键盘连接断开时的排查 — 按有线・无线・省电的顺序确认》。

## 参考资料

- Microsoft 支持“Bluetooth keeps disconnecting in Windows”: [页面](https://support.microsoft.com/en-us/windows/hardware/bluetooth/bluetooth-keeps-disconnecting-in-windows) (确认日期: 2026-12-15)
- Microsoft 支持“Fix Bluetooth problems in Windows”: [页面](https://support.microsoft.com/en-us/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows) (确认日期: 2026-12-15)
- Microsoft 支持“Fix sound or audio problems in Windows”: [页面](https://support.microsoft.com/en-us/windows/hardware/audio/fix-sound-or-audio-problems-in-windows) (确认日期: 2026-12-15)

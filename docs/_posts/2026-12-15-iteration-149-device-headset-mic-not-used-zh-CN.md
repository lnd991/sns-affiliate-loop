---
layout: post
title: "耳麦的麦克风不被使用时 — 从输入设备开始顺次确认"
description: "整理耳麦的麦克风不被使用时，按OS的输入设备、麦克风的隐私设置、应用或浏览器的权限、静音开关与连接的顺序排查的步骤。"
category: device
translation_key: iteration-149-device-headset-mic-not-used
lang: zh-CN
permalink: /zh-cn/2026/12/15/iteration-149-device-headset-mic-not-used/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51005.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

明明戴着耳麦，声音却传不过去时，原因未必是设备故障。多数情况是选中了别的麦克风、权限没有被允许、静音还留着其中的一个。按负担小的顺序确认。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="麦克风不被使用时按输入设备、OS的许可、应用的许可、静音与连接的顺序确认">
<defs><marker id="arr149" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 输入设备</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. OS的许可</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 应用的许可</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 静音・连接</text>
</svg>
<figcaption>从上游顺次确认，就容易找到该修的地方。</figcaption>
</figure>

## 看输入设备的选择

首先看麦克风选的是什么。Windows的话是“设置”→“系统”→“声音”→“输入”。有时被选中的是显示器或Web摄像头内置的麦克风。会议应用也有自己的麦克风设置，所以OS与应用两边都对准耳麦。Google Meet的帮助也把选择正确的麦克风列为最初确认的事。

## 确认OS的麦克风许可

在Windows打开“设置”→“隐私和安全性”→“麦克风”，确认“麦克风访问”、“允许应用访问你的麦克风”、要用的应用的单独开关。列表里没有的桌面应用由“允许桌面应用访问你的麦克风”控制。使用中任务栏会出麦克风的图标。Edge里还需要按网站的许可。

## 确认浏览器与网站的权限

Chrome在“设置”→“隐私和安全性”→“网站设置”→“麦克风”里确认许可状态与默认麦克风。Meet说明，在Meet自身、浏览器、OS三段全部都需要许可。没有反映时，用 `chrome://restart` 重启Chrome再重新参加。

## 确认静音与连接

解除线缆上的静音开关与会议服务一侧的静音。蓝牙的话，看是否开启、是否连接到正确的音频设备。有线的麦克风输入通常是粉色插孔。换成别的USB端口、拔下集线器之类的排查也有效。

## 从症状排查

| 症状 | 怀疑的地方 | 确认的事 |
| --- | --- | --- |
| 电平表不动 | 输入设备 | OS与应用选同一设备 |
| 别的应用能用 | 网站的权限 | 浏览器与Meet的许可 |
| 突然不能用了 | 静音・连接 | 开关、蓝牙、重启 |
| 哪个应用都不行 | 驱动程序・设备 | 别的端口、别的PC、厂家 |

到这里还修不好的话，确认录音设备是否被停用、驱动程序是否最新，最后向厂家的支持咨询。

## 总结

- 在OS与会议应用两边确认输入设备
- 确认麦克风的许可与浏览器按网站的许可
- 解除静音开关、蓝牙连接、应用的静音
- 修不好时从症状收窄怀疑的地方，最后向厂家询问

麦克风的选择可参考《居家办公的耳麦选择》，听不清的排查可参考《Web会议的声音检查》，PC一侧的确认可参考《PC麦克风的引入前确认》。

延伸阅读：《[扫描仪读不出来时 — 按电源・连接・应用的顺序确认](/sns-affiliate-loop/zh-cn/2026/12/15/scanner-wont-scan/)》《[鼠标断续・光标乱跳时 — 从连接与设置开始顺次确认](/sns-affiliate-loop/zh-cn/2026/12/15/mouse-disconnects/)》《[头戴式耳机只有一边听得到时 — 从插头插入和左右平衡开始确认](/sns-affiliate-loop/zh-cn/2026/12/15/headset-one-ear/)》《触摸板手势不灵时 — 从设置的开关到驱动程序顺次确认》《[声音的输出目标擅自切换时 — 从默认设备与应用一侧的选择确认](/sns-affiliate-loop/zh-cn/2026/12/15/audio-output-device-switch/)》《PC启动慢时 — 从启动应用到干净启动顺次确认》。

## 参考资料

- Google Meet 帮助“Fix audio issues in Google Meet”: [页面](https://support.google.com/meet/answer/10620276) (确认日期: 2026-12-15)
- Google Chrome 帮助“Use your camera and microphone in Chrome”: [页面](https://support.google.com/chrome/answer/2693767) (确认日期: 2026-12-15)
- Microsoft 支持“Windows camera, microphone, and privacy”: [页面](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (确认日期: 2026-12-15)
- Microsoft 支持“Fix sound or audio problems in Windows”: [页面](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (确认日期: 2026-12-15)

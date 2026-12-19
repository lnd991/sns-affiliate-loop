---
layout: post
title: "声音输出目标自动切换时 — 从默认设备与应用程序的选择开始确认"
description: "声音输出目标自动切换时，按Windows的默认输出设备、各应用程序的扬声器设置、连接的时机、蓝牙重新连接的顺序确认的步骤。"
category: device
translation_key: audio-output-device-switch
lang: zh-CN
permalink: /zh-cn/2026/12/15/audio-output-device-switch/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54006.svgaffiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BITNH+2LH2R6+5XO8+5ZEMQ"
affiliate_advertiser: "即モバ"

---

明明想用耳麦听，声音却从显示器的扬声器里出来，或者开会中途被切换——这种情况时有发生。多数情况下并不是故障，而是默认输出设备变了，或者应用程序一侧选择了别的设备。按顺序确认。本简体中文版不包含日文版的联盟营销链接。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="声音输出目标自动切换时，按默认输出设备、应用的扬声器设置、连接时机、蓝牙重新连接的顺序确认">
<defs><marker id="arr54006" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 默认输出</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54006)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 应用设置</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54006)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 连接时机</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54006)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 蓝牙重连</text>
</svg>
<figcaption>当OS的默认与应用的选择不一致时，看起来就像被切换了。</figcaption>
</figure>

## 查看默认的输出设备

首先确认Windows当前选择了什么作为输出设备。在“设置”→“系统”→“声音”→“输出”中，可以选择想使用的扬声器或耳麦。Microsoft的“修复Windows的声音问题”也首先引导确认输出设备。HDMI显示器有内置扬声器的机型，显示器名可能被选为输出目标。也可以从任务栏的音量图标切换。

## 查看各应用的扬声器设置

Windows上没问题、只有会议应用不出声时，查看应用侧的扬声器设置。Teams、Meet、Zoom等都各有自己的扬声器选择。有时改了OS的设置，应用仍保留旧的选择，所以应用侧也要对准同一设备。Windows还有按应用指定音量和输出目标的功能，因此也要确认是否只有特定应用指向了别的设备。

## 查看连接的时机

在打开显示器电源之后、或重新插拔USB耳麦之后被切换时，是连接的顺序在起影响。Microsoft的“修复找不到音频输出设备的问题”的步骤里，也列出了连接与默认设备的确认。作为对策，开会之前先连接设备再打开应用、在声音设置中停用不使用的输出设备等整理是有效的。经由扩展坞或集线器连接时，也拔下集线器改为直连来确认。

## 确认蓝牙的重新连接

蓝牙耳麦在重新通电或从睡眠恢复时会重新连接，此时输出目标可能改变。用任务栏的音量图标确认当前的输出目标，不对就重新选择。仍然切换的话，先断开再重新连接，并把PC侧的默认设备固定为耳麦。其他应用正常、只有特定场景切换时，优先复查应用的设备设置。

## 按症状区分

| 症状 | 可疑之处 | 确认的内容 |
| --- | --- | --- |
| 声音从显示器出来 | 默认输出 | 在声音设置中选择耳麦 |
| 只有会议不出声 | 应用的选择 | 应用内的扬声器设置 |
| 睡眠恢复后被切换 | 连接时机 | 恢复后在任务栏重新选择 |
| 哪个应用都不稳定 | 设备・驱动 | 重新连接与厂商支持 |

## 总结

- 确认Windows默认的输出设备
- 会议应用侧的扬声器选择也对准同一设备
- 整理连接顺序，停用不使用的输出
- 蓝牙用断开与重新连接重新固定默认设备

耳麦的选择可参考《居家办公的耳麦选择》，麦克风一侧可参考《PC麦克风的引入前确认》，整体检查可参考《Web会议的语音检查》。

## 参考资料

- Microsoft 支持“Fix sound or audio problems in Windows”: [页面](https://support.microsoft.com/en-us/windows/hardware/audio/fix-sound-or-audio-problems-in-windows) (确认日期: 2026-12-15)
- Microsoft 支持“Fix missing or undetected audio output device in Windows”: [页面](https://support.microsoft.com/en-us/windows/hardware/audio/fix-missing-or-undetected-audio-output-device-in-windows) (确认日期: 2026-12-15)

---
layout: post
title: "初始化麦克风设置前确认的事项"
description: "麦克风状态不好时，在初始化设置之前，以Microsoft和Google的官方支持为基础，汇总消失设置的整理、症状的备忘、静音与许可的确认、要记录的项目、初始化后的恢复方法。"
category: device
translation_key: microphone-before-reset
lang: zh-CN
permalink: /zh-cn/2026/12/15/microphone-before-reset/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52018.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

麦克风状态不好时，"初始化设置"看起来是手快的解决办法。但初始化不是恢复原样的操作，而是替换为默认值的操作。输入设备、音量、每个应用的许可、声音增强都会变，也有没修好却只失去设置的情况。从Microsoft和Google的官方支持整理初始化之前想完成的确认。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="麦克风的初始化在经过症状备忘、设置记录、切分之后进行，最后恢复设置">
<defs><marker id="arr-microphone-before-reset" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 备忘症状</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-before-reset)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 记录设置</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-before-reset)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 切分</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-before-reset)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 初始化与恢复</text>
</svg>
<figcaption>初始化放到最后，在那之前留下症状与设置。</figcaption>
</figure>

## 先知道初始化会消失的东西

"麦克风的初始化"不止一个。有Windows的声音设置、隐私许可、会议应用、浏览器的站点许可、驱动程序、头戴式耳机等设备本体的设置。层不同，要修的地方也不同。Microsoft的故障排除也分成声音增强、默认设备、音频服务、驱动程序等阶段。设备本体的初始化整理在[初始化头戴式耳机设置前确认的事项](/sns-affiliate-loop/zh-cn/2026/12/15/headset-before-reset/)一文中。

## 备忘症状与正在用的应用

初始化之前，用一行留下从何时开始・在哪个应用・发生什么。录不了音、对方听不见、音量小、中断，看哪里因其中哪个而不同。只在Web会议发生的话怀疑应用或浏览器，到处都发生的话怀疑Windows或设备。有备忘，之后就能在相同条件下比较。

## 初始化之前先切分

首先，确认麦克风是否处于静音。Microsoft也把静音列在最前。接着在"设置"→"系统"→"声音"中选择输入设备，用属性的"麦克风测试"确认录音与播放。输入音量小时用滑块调整。即使这样也不行，把声音增强关掉，也看"设备使用情况"是否有效。

许可也看。在"设置"→"隐私和安全性"→"麦克风"中，确认"麦克风访问""允许应用访问麦克风"、所使用的应用的开关是否打开。桌面应用不出现在一览表中，用"允许桌面应用访问麦克风"控制。在浏览器中使用会议时，在Chrome的"设置"→"隐私和安全性"→"网站设置"→"麦克风"中，确认目标站点的许可与默认麦克风。

## 想记录下来的设置

只把想恢复的项目用备忘或照片留下。

| 层 | 初始化时容易变化的东西 | 记录的场所 |
| --- | --- | --- |
| Windows的声音 | 默认的输入设备、输入音量、声音增强 | "设置"→"系统"→"声音" |
| Windows的隐私 | 麦克风访问、每个应用的许可 | "设置"→"隐私和安全性"→"麦克风" |
| 会议应用 | 输入设备、静音、噪声抑制 | 各应用的声音设置 |
| 浏览器 | 每个站点的许可、默认麦克风 | Chrome的"网站设置"→"麦克风" |
| 设备本体 | 配对、本体的声音设置 | 厂商的说明书 |

本体的项目因机型而异，用说明书确认。

## 初始化时的顺序与恢复方法

首先，恢复不初始化就能恢复的东西。增强关掉的话恢复原值，关掉的许可恢复原来的开，删掉的浏览器例外重新许可。重装驱动程序时，在设备管理器中打开"声音、视频和游戏控制器"，对目标执行"卸载设备"。勾选"删除此设备的驱动程序"后重启，Windows会尝试重新安装。回不来时执行"扫描检测硬件改动"。

状态不好持续时，重启"Windows Audio"和"Windows Audio Endpoint Builder"等服务。更新后变差的话，也可以选择回滚驱动程序。

初始化后，按顺序重新设置输入设备、音量、声音增强、应用的麦克风、站点的许可，用测试录音确认。修不好的话，用[麦克风不被识别时的确认顺序](/sns-affiliate-loop/zh-cn/2026/12/15/microphone-not-detected/)或Web会议的声音检查来切分。

## 总结

- "初始化"按层各别。把Windows、应用、浏览器、驱动程序、设备本体分开来考虑
- 初始化之前备忘症状，确认静音、默认输入设备、许可、声音增强
- 记录想恢复的设置后初始化，把设置的重新输入与测试录音作为1组进行

相关阅读: [初始化显示器设置前确认的事项](/sns-affiliate-loop/zh-cn/2026/12/15/monitor-before-reset/)。

## 参考资料

- Microsoft 支持"Fix microphone problems": [页面](https://support.microsoft.com/en-us/windows/hardware/drivers/fix-microphone-problems) (确认日期: 2026-12-15)
- Microsoft 支持"Windows camera, microphone, and privacy": [页面](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (确认日期: 2026-12-15)
- Microsoft 支持"Fix sound or audio problems in Windows": [页面](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (确认日期: 2026-12-15)
- Google Chrome 帮助"Use your camera and microphone in Chrome": [页面](https://support.google.com/chrome/answer/2693767) (确认日期: 2026-12-15)

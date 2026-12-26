---
layout: post
title: "音箱有噪音・嗡声时 — 从线缆与电源按顺序确认"
description: "音箱发出噪音或嗡声时，整理按与音量的关系、线缆与连接、电源周围的布置、音频设置与驱动的顺序排查的步骤。"
category: device
translation_key: speaker-hum-noise
lang: zh-CN
permalink: /zh-cn/2026/12/15/speaker-hum-noise/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53003.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

明明没有播放音乐却能听到“嗡”的声音，或者只在调大音量时声音发毛，这时未必是音箱本体故障，也可能是线缆的走向或连接方式造成的。先观察声音出现的方式，再按顺序确认。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="音箱的噪音・嗡声按与音量的关系、线缆、电源周围、设置的顺序确认">
<defs><marker id="arr53003" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 与音量的关系</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53003)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 线缆・连接</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53003)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 电源周围</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53003)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 设置・设备</text>
</svg>
<figcaption>看声音是否随音量变化，就能判断问题在线缆一侧还是音箱一侧。</figcaption>
</figure>

## 看与音量的关系

在无声状态下调大调小音箱侧的音量，看嗡声是否跟着变大。只改PC侧的音量却没有变化时，怀疑音箱之后的路径。也比较耳机是否出噪音。戴耳机也有同样的声音，就增加了怀疑PC侧输出设置或驱动的依据。

仅为确认不要把音量调得太大，避免损伤耳朵的音量。

## 确认线缆与连接

看音频线缆是否插到了深处、有没有松动。线缆快要断线时，触碰的角度不同噪音会变化。用别的线缆或别的输出端口比较。蓝牙音箱把连接中的设备只留PC，确认换成别的设备时是否也一样。

## 重新审视电源周围的布置

音箱的线缆与电源线或AC适配器长距离并排走线时，可能拾取噪音。分开重新布线后比较。USB音箱拔掉集线器，直接连到PC本体。换电源插排、试别的插座，可以区分是否是电源一侧的影响。

## 从症状排查

| 症状 | 可疑的地方 | 要确认的 |
| --- | --- | --- |
| 随音量一起变大 | 音箱之后 | 线缆、电源、别的路径 |
| 碰线缆就变化 | 线缆 | 插入状态、别的线缆 |
| 戴耳机也听得到 | PC侧输出 | 输出设备、驱动 |
| 只有特定设备听得到 | 那台设备 | 重新连接、别的设备 |

## 确认音频设置与驱动

在Windows的“设置”→“系统”→“声音”里，确认输出设备是否为目标音箱。Microsoft的“Fix sound or audio problems in Windows”中介绍了输出设备的选择和驱动的更新。用Windows Update确认推荐的驱动，也看应用侧的设置，确认音效是否在放大噪音。

到这一步还修不好的话，用别的音箱或别的PC排查之后，向厂商咨询。

## 总结

- 看嗡声是否随音量变化，与耳机比较来区分发生位置
- 试线缆的插入状态、别的线缆、别的端口
- 解除与电源线的并排走线，不经集线器比较
- 确认输出设备和驱动，用别的设备排查后再咨询

收听环境可参考《在宅工作的耳麦选择》，声音的排查可参考《Web会议的音频检查》。

延伸阅读：[《蓝牙耳机声音延迟时 — 从连接模式与音频设置按顺序确认》](/sns-affiliate-loop/zh-cn/2026/12/15/bluetooth-audio-delay/)《Web会议里自己的画面看起来是反的 — 从预览的规格到摄像头设置按顺序确认》《PC自己关机时 — 从异常发热和异味时的处理按顺序确认》。

## 参考资料

- Microsoft 支持“Fix sound or audio problems in Windows”: [页面](https://support.microsoft.com/en-us/windows/hardware/audio/fix-sound-or-audio-problems-in-windows) (确认日期: 2026-12-15)
- Microsoft 支持“Automatically get recommended and updated hardware drivers”: [页面](https://support.microsoft.com/en-us/windows/hardware/drivers/automatically-get-recommended-and-updated-hardware-drivers) (确认日期: 2026-12-15)
- Microsoft 支持“Fix Bluetooth problems in Windows”: [页面](https://support.microsoft.com/en-us/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows) (确认日期: 2026-12-15)

---
layout: post
title: "麦克风不被识别时的确认顺序 — 按输入处・许可・应用・驱动程序依次切分"
description: "麦克风不被识别时，以Microsoft和Google的官方支持为基础，整理按连接与输入处、Windows的麦克风许可、应用与浏览器的权限、驱动程序与另PC的切分的顺序确认的步骤。"
category: device
translation_key: microphone-not-detected
lang: zh-CN
permalink: /zh-cn/2026/12/15/microphone-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52005.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

虽说"麦克风不被识别"，连一览里都不出现、出一览但电平表不动、只有特定应用不能用，看的地方就不同。在更换之前按连接、Windows的许可、应用、驱动程序的顺序切分，就能找到能修的地方。按照Microsoft和Google的官方支持整理。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="麦克风不被识别时按连接与输入处、Windows的许可、应用与浏览器、驱动程序与另PC的顺序确认">
<defs><marker id="arr-microphone-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 连接・输入处</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Windows的许可</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 应用・浏览器</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 驱动程序・另PC</text>
</svg>
<figcaption>从左依次确认，发现问题的阶段就修那个地方。</figcaption>
</figure>

## 把症状分成4种

用下面的表分清自己的状态。

| 症状 | 该怀疑的地方 | 最初看的东西 |
| --- | --- | --- |
| 不出现在输入设备的一览中 | 连接・驱动程序 | 端口、线缆、设备管理器 |
| 出现一览但电平表不动 | 默认的输入处・静音 | 输入设备的选择与音量 |
| 只在特定应用不能用 | 应用・浏览器的权限 | 应用设置、每个站点的许可 |
| 在别的PC能用 | PC一侧的设置 | Windows的许可与驱动程序 |

## 确认连接与输入处

首先，看麦克风是否连接正确。使用USB集线器的情况下拔下集线器，直接连到PC本体的别的USB端口。3.5mm端子按Microsoft的指引，粉色是麦克风输入，绿色是声音输出。USB-C的转换适配器也确认是否支持声音。蓝牙麦克风重新审视配对与连接。

接着，确认Windows的输入处。在"设置"→"系统"→"声音"→"输入"中选择设备，用麦克风测试看声音是否反映到电平表。也有只是选了别的麦克风就解决的情况。按连接方式的切分也可参考[头戴式耳机不被识别时的确认顺序](/sns-affiliate-loop/zh-cn/2026/12/15/headset-not-detected/)。

## 确认Windows的麦克风许可

不出现在一览中时，也怀疑Windows的许可。Microsoft指引，更新后检测不到麦克风的情况下，需要向应用的许可。在"设置"→"隐私和安全性"→"麦克风"中确认以下项目是否打开。

- "麦克风访问"
- "允许应用访问麦克风"
- 所使用的应用各自的开关

桌面应用不出现在一览表中，用"允许桌面应用访问麦克风"控制。内置在Web摄像头里的麦克风，可能也需要同一场所的"相机"许可。

## 确认应用与浏览器的权限

即使Windows一侧许可了，应用一侧没有权限就不能用。在会议应用的设置中，看输入处是否为目标麦克风、是否处于静音。头戴式耳机的静音开关、服务一侧的静音也解除。

在浏览器中使用会议服务时，每个站点的许可也需要。Chrome的话在"设置"→"隐私和安全性"→"网站设置"→"麦克风"中，确认目标站点的许可与默认麦克风。Microsoft Edge也是，除了Windows的许可之外还需要每个站点的许可。不反映时，重启浏览器或PC。应用一侧输入处的思路在[头戴式耳机的麦克风不被使用时](/sns-affiliate-loop/zh-cn/2026/12/15/iteration-149-device-headset-mic-not-used/)也有触及。

## 用驱动程序与另PC切分

到这里还修不好的话，重装驱动程序。在设备管理器中展开"声音、视频和游戏控制器"，右键点击声音设备选择"卸载设备"。勾选"删除此设备的驱动程序"后执行，重启PC。没有被重新安装时执行"操作"→"扫描检测硬件改动"，用"更新驱动程序"升到最新。

即使这样也不行，把同一个麦克风在别的PC上试。在别的PC上被识别的话是PC一侧，哪台PC都不行的话是麦克风一侧的问题。把试过的步骤和错误显示告知厂商支持进行咨询。更换之前的确认也可参考PC麦克风的导入前确认。

## 总结

- 按是不出现在输入一览、还是出现但电平表不动来分开看的地方
- 拔下集线器直连，确认粉色的麦克风端子与默认的输入处
- Windows的许可与应用・每个站点的许可两边都看
- 重装驱动程序，用另PC・另麦克风切分

## 参考资料

- Microsoft 支持"Fix microphone problems": [页面](https://support.microsoft.com/en-us/windows/hardware/drivers/fix-microphone-problems) (确认日期: 2026-12-15)
- Microsoft 支持"Windows camera, microphone, and privacy": [页面](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (确认日期: 2026-12-15)
- Microsoft 支持"Fix sound or audio problems in Windows": [页面](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (确认日期: 2026-12-15)
- Google Chrome 帮助"Use your camera and microphone in Chrome": [页面](https://support.google.com/chrome/answer/2693767) (确认日期: 2026-12-15)

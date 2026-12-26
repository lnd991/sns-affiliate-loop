---
layout: post
title: "鼠标不被识别时的确认顺序 — 按连接・配对・驱动程序依次切分"
description: "鼠标没反应・不被识别时，以 Microsoft 的支持信息为基础，整理按 USB 端口与线缆、无线的配对、设备管理器、在别的 PC 上切分的顺序确认的步骤。"
category: device
translation_key: mouse-not-detected
lang: zh-CN
permalink: /zh-cn/2026/12/15/mouse-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56021.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

鼠标没反应时，原因不一定是鼠标本体。很多时候是在供电、USB 端口、集线器、电池、配对、驱动程序中的某一处停住了。这里以 Microsoft 的支持信息为基础，整理按负担小的顺序确认的步骤。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="鼠标不被识别时按连接与电源、配对、驱动程序、另PC确认的顺序查看">
<defs><marker id="arr-mouse-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 连接与电源</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 配对</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 驱动程序</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 另PC确认</text>
</svg>
<figcaption>从左依次确认，找到原因的阶段就修那个地方。</figcaption>
</figure>

## 先区分症状

虽说一句"不被识别"，看的地方也因症状而异。

| 症状 | 该怀疑的地方 | 首先做的事 |
| --- | --- | --- |
| 指示灯也不亮 | 供电・线缆・电池 | 直接接到别的端口，换电池 |
| 指示灯亮但光标不出 | 识别・驱动程序 | 查看设备管理器 |
| 只有蓝牙鼠标连不上 | 配对 | 先删除再重新添加 |
| 在别的 PC 上能动 | PC 一侧 | 确认端口与驱动程序 |

## 确认连接与电源

首先看电有没有送达、是否被作为 USB 设备拾取。Microsoft 的支持中也介绍了拔下 USB 线稍等片刻、等驱动程序释放后重新插入的方法。

- 等待 10 秒左右再重新插入
- 试别的 USB 端口（前面・背面、USB 2.0・3.0）
- 拔下集线器直连，要用集线器时确认供电
- 查看线缆的伤痕、电池耗尽、充电不足、底面的电源开关、传感器的污渍

## 确认无线的连接

把接收器拔下 10 秒再插回。底面或接收器上有重置按钮就按一下。蓝牙在"设置 > 蓝牙和其他设备"中确认开启，不出现在列表中时把设备发现设为"高级"。仍然不行时"删除设备"再重新添加。蓝牙本身可疑时，进行疑难解答与适配器驱动程序的更新。

## 用设备管理器查看状态

光标不出时，右键点击开始打开设备管理器，查看"鼠标和其他指针设备""人体学输入设备""通用串行总线控制器"。带警告标记的项目读取"设备状态"的代码。

- 代码 10: 无法启动 → 更新驱动程序
- 代码 28: 未安装驱动程序 → 删除后重新扫描
- 代码 43: 报告问题并停止 → 重新安装
- 代码 22: 已禁用 → 启用

驱动程序用"更新驱动程序"或 Windows Update 更新，没有改善时卸载后执行"扫描检测硬件改动"。USB 设备整体都是同样症状时，请先看《[USB 设备不被识别时的确认](/sns-affiliate-loop/zh-cn/2026/12/15/usb-device-not-recognized/)》。

## 用别的 PC・别的鼠标切分

把同一个鼠标在别的 PC 上试。在那里也不动就是鼠标本体，能动就是 PC 一侧。反过来在现在的 PC 上试别的鼠标，能动就是原来的鼠标，不动就是 PC 一侧。光标出但断连・乱跳时，在"设置 > 蓝牙和其他设备 > 鼠标"中确认指针速度与"提高指针精确度"，详细请看[鼠标断连时的确认](/sns-affiliate-loop/zh-cn/2026/12/15/mouse-disconnects/)。键盘也没反应的话，也请一并参考《键盘不被识别时的确认》。

## 总结

- 先看供电与 USB 连接，按端口・不用集线器・电池的顺序试
- 无线看接收器的重新插拔、重置、重新配对
- 用设备管理器的代码判断是驱动程序还是被禁用
- 用另 PC・另鼠标比较，区分本体还是 PC 一侧
- 咨询之前记下症状、试过的事、错误代码

相关阅读: [麦克风不被识别时的确认顺序 — 按输入处・许可・应用・驱动程序依次切分](/sns-affiliate-loop/zh-cn/2026/12/15/microphone-not-detected/)。

## 参考资料

- Microsoft 支持"Mouse and keyboard problems in Windows": [页面](https://support.microsoft.com/en-us/windows/hardware/input-devices/mouse-and-keyboard-problems-in-windows) (确认日期: 2026-12-15)
- Microsoft 支持"Change mouse settings": [页面](https://support.microsoft.com/en-us/windows/hardware/input-devices/change-mouse-settings) (确认日期: 2026-12-15)
- Microsoft 支持"Error codes in Device Manager in Windows": [页面](https://support.microsoft.com/en-us/windows/hardware/drivers/error-codes-in-device-manager-in-windows) (确认日期: 2026-12-15)
- Microsoft 支持"Fix Bluetooth problems in Windows": [页面](https://support.microsoft.com/en-us/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows) (确认日期: 2026-12-15)

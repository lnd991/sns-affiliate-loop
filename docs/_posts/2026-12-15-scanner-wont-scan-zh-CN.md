---
layout: post
title: "扫描仪读不出来时 — 按电源・连接・应用的顺序确认"
description: "扫描仪读不出来时，整理按电源与连接、向Windows追加扫描仪、读取应用的选择、原稿与上盖的状态的顺序排查的步骤。"
category: device
translation_key: scanner-wont-scan
lang: zh-CN
permalink: /zh-cn/2026/12/15/scanner-wont-scan/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56033.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

扫描仪不开始读取时，原因未必在扫描仪本体。电源没开、没作为设备追加到PC、读取应用没有被选择，多数是其中之一。按负担小的顺序确认。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="扫描仪读不出来时，按电源与连接、扫描仪的追加、应用的选择、原稿与上盖的顺序确认">
<defs><marker id="arr52005" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 电源・连接</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52005)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 追加扫描仪</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52005)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 应用的选择</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52005)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 原稿・上盖</text>
</svg>
<figcaption>先确认设备能否从PC看见，再看应用一侧。</figcaption>
</figure>

## 确认电源与连接

看扫描仪的电源是否开着，USB线缆或LAN线缆有没有脱落。无线连接时，确认扫描仪和PC是否在同一个网络。复合机上，有时作为打印机被识别却没有作为扫描仪追加。Microsoft的支持里也介绍追加扫描仪之前确认电源与连接。经USB集线器的话，先直接连一次试试。

## 向Windows追加扫描仪

在“设置”→“蓝牙和设备”→“打印机和扫描仪”里，看目标扫描仪是否在列表中。不在列表时选添加，装上厂商的驱动或应用之后再试。Microsoft的“Install and use a scanner in Windows”里也介绍了向Windows追加扫描仪的步骤。网络上的扫描仪，IP地址一变有时就找不到。

## 确认读取应用

用Windows的“Windows Fax and Scan”或厂商应用试着读取。应用不同，有单独选择要用的扫描仪的设置。读取分辨率太高，看起来会像中途停下。先把分辨率调回标准设置试，顺利之后再一点点提高。也重看对保存目标文件夹的写入权限。

## 看原稿与上盖的状态

原稿把读取面朝下放到正确的位置。使用ADF（自动送稿）时，把原稿对齐靠到导板，页数放在规格之内。上盖浮着，亮度传感器有时会误动作。玻璃面的污垢和指纹，用柔软的布轻轻擦掉。读取厚书时，不要用力按压上盖。

## 从症状排查

| 症状 | 可疑的地方 | 要确认的 |
| --- | --- | --- |
| 不出现在列表 | 连接・追加 | 电源、线缆、设备的追加 |
| 不开始读取 | 应用・选择 | 应用内的扫描仪选择、分辨率 |
| 中途停下 | 原稿・ADF | 原稿的对齐方法、玻璃的污垢 |
| 打印机能用 | 扫描仪功能 | 是否作为扫描仪追加好了 |

## 修不好时的确认

到这里还修不好的话，用别的USB端口或别的PC试，确认驱动是否最新。Microsoft的打印机支持里也介绍了找不到设备时的排查。哪台PC都读不出来时，也考虑扫描仪本体或ADF的故障，向厂商的支持咨询。

## 总结

- 电源、线缆、网络连接最先确认
- 看是否追加到了Windows的打印机和扫描仪列表
- 确认应用内的扫描仪选择和分辨率设置
- 重看原稿的放法和ADF、玻璃的污垢，修不好就问厂商

PC周围的手维护可参考《在宅工作PC的维护》，周边设备的选择可参考《在宅工作的周边设备选择》。

延伸阅读：《扫描太暗读不出来时的确认 — 从设置与原稿的放法改起》《打印机打印慢时 — 按队列・连接・设置的顺序确认》《[显示器画面暗着不回来时 — 从亮度设置与连接按顺序确认](/sns-affiliate-loop/zh-cn/2026/12/15/monitor-too-dark/)》。

## 参考资料

- Microsoft 支持“Install and use a scanner in Windows”: [页面](https://support.microsoft.com/en-us/windows/hardware/printer/install-and-use-a-scanner-in-windows) (确认日期: 2026-12-15)
- Microsoft 支持“Fix printer connection and printing problems in Windows”: [页面](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-connection-and-printing-problems-in-windows) (确认日期: 2026-12-15)
- Microsoft 支持“Fix printer not found and printer not recognized errors in Windows”: [页面](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-not-found-and-printer-not-recognized-errors-in-windows) (确认日期: 2026-12-15)

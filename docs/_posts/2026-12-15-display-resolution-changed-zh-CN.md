---
layout: post
title: "屏幕分辨率自行变化时 — 从设置与连接顺次确认"
description: "屏幕分辨率自行变化时，整理按显示器设置的推荐分辨率、缩放比例、显示器的连接与输入切换、驱动的更新的顺序排查的步骤。"
category: device
translation_key: display-resolution-changed
lang: zh-CN
permalink: /zh-cn/2026/12/15/display-resolution-changed/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-55001.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

画面突然显得小、文字显得粗糙时，会担心是不是显示器坏了。实际上，分辨率设置变了、只有缩放比例变了、连接或输入切换了之类的理由居多。按容易修复的顺序确认。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="画面分辨率变化时按分辨率的设置、缩放比例、连接与输入、驱动的顺序确认">
<defs><marker id="arr55001" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 分辨率</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55001)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 缩放比例</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55001)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 连接・输入</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55001)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 驱动</text>
</svg>
<figcaption>分辨率与缩放比例是两回事。从“设置”→“系统”→“屏幕”顺次查看。</figcaption>
</figure>

## 在显示设置中看分辨率

首先，在Windows的“设置”→“系统”→“屏幕”中确认“显示器分辨率”。Microsoft的支持指导在该项目中选择显示“推荐”的值。分辨率低于推荐时，整个画面显得粗糙而大。改回推荐，比较显示是否恢复原状。使用多画面时，分辨率按画面分别设置，因此先选择目标显示器再确认。

## 区分分辨率与缩放比例

只有文字和图标变大时，有时不是分辨率而是缩放比例（scale）变了。在同样的“屏幕”设置的“缩放与布局”中，看是否显示为推荐。Microsoft的支持也指导缩放比例选择推荐值。不改分辨率只改回缩放比例，有时能只修正文字的大小而保持作业区域的大小。重启应用后对比，就容易看出是否已生效。

## 确认显示器的连接与输入

重新插接线缆，确认显示器侧的输入切换与所连接的端子一致。中途拔插之后或从睡眠恢复之后分辨率变了，可能是连接的检测重新进行过。Microsoft的外接显示器连接故障排查中，连接与检测的确认也是基本步骤。用别的端口或别的线缆连到同一台显示器，也能排查是不是线缆一侧的问题。

## 回顾驱动的更新时机

从Windows Update或显卡驱动的更新之后立刻变化的，怀疑驱动一侧的影响。Microsoft的支持介绍了自动获取推荐驱动和更新的硬件驱动的方法。经过扩展坞或转换适配器时，把它们取下直接连到PC本体的端子，看分辨率是否恢复。更改设置之前，记下当前的分辨率与缩放比例，就会成为恢复时的基准。设置按所连接的画面分别保存这一点，也一并确认就放心。修不好时，记录型号与症状向厂商咨询。

## 按症状排查

| 症状 | 怀疑之处 | 确认的事 |
| --- | --- | --- |
| 整体粗糙而大 | 分辨率 | 改回推荐的分辨率 |
| 只有文字大 | 缩放比例 | 改回推荐的缩放 |
| 拔插之后变化 | 连接・输入 | 重新插接与输入切换 |
| 更新之后变化 | 驱动 | 有无更新、直接连接 |

## 总结

- 在“显示器分辨率”改回推荐值再比较
- 只有文字的变化看缩放比例（scale）
- 确认线缆的重插与显示器的输入切换
- 更新后立刻变化就怀疑驱动，最后向厂商咨询

显示器选择的整体面貌可参考《显示器购买前检查清单》，画面一直很暗时的确认也可参考《[显示器画面暗着不恢复时的确认](/sns-affiliate-loop/zh-cn/2026/12/15/monitor-too-dark/)》。

## 参考资料

- Microsoft支持“Change your screen resolution and layout in Windows”: [页面](https://support.microsoft.com/en-us/windows/hardware/display-graphics/change-your-screen-resolution-and-layout-in-windows) (确认日期: 2026-12-15)
- Microsoft支持“Troubleshoot external monitor connections in Windows”: [页面](https://support.microsoft.com/en-us/windows/hardware/display-graphics/troubleshoot-external-monitor-connections-in-windows) (确认日期: 2026-12-15)
- Microsoft支持“Automatically get recommended and updated hardware drivers”: [页面](https://support.microsoft.com/en-us/windows/hardware/drivers/automatically-get-recommended-and-updated-hardware-drivers) (确认日期: 2026-12-15)

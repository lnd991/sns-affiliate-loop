---
layout: post
title: "初始化显示器设置前确认的事"
description: "记录初始化后会丢失的设置，切分症状之后再重置，整理包含显示器一侧与 OS 一侧差异在内的步骤。"
category: device
translation_key: monitor-before-reset
lang: zh-CN
permalink: /zh-cn/2026/12/15/monitor-before-reset/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56014.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

显示器状态不好时，可能会想"初始化设置就能修好"。不过，初始化不是撤销操作，而是替换成出厂值的操作。亮度、颜色、输入切换、游戏向的设置会一起改变。如果症状的原因在别处，就只会增加重新设置的手续。这里整理重置之前想先完成的确认。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="初始化之前，做症状的备忘、设置的记录、切分，初始化之后把设置还原">
<defs><marker id="arr-monitor-before-reset" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">症状备忘</text>
<path d="M155 75H185" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-before-reset)"/>
<rect x="195" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="265" y="82" text-anchor="middle" fill="#ffffff" font-size="15">记录设置</text>
<path d="M340 75H370" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-before-reset)"/>
<rect x="380" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="450" y="82" text-anchor="middle" fill="#ffffff" font-size="15">切分</text>
<path d="M525 75H555" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-before-reset)"/>
<rect x="565" y="45" width="100" height="60" rx="10" fill="#312e81"/>
<text x="615" y="82" text-anchor="middle" fill="#ffffff" font-size="15">初始化</text>
<path d="M670 75H690" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-before-reset)"/>
<rect x="695" y="45" width="95" height="60" rx="10" fill="#312e81"/>
<text x="742" y="82" text-anchor="middle" fill="#ffffff" font-size="15">还原</text>
</svg>
<figcaption>初始化是最后的手段。留下症状与设置再执行，即使无法恢复也容易重整。</figcaption>
</figure>

## 知道初始化会改变什么

显示器的"重置""初始化"中，有只还原画质的，也有连输入设置、省电、OSD 的语言都还原的。还原的范围因机型而异，因此先确认使用说明书的"初始化""出厂设置"。特别难注意到的是输入的自动切换、HDR、响应速度、画面旋转、USB 集线器与键盘・鼠标的共享功能。这些大多已按使用方式调整过，初始化后会回到原状。

## 先记录现在的设置

初始化之前，把现在的值留在照片或备忘中。不必全部照抄，只留之后想还原的项目就够了。

| 要记录的项目 | 例子 | 确认的地方 |
| --- | --- | --- |
| 画质 | 亮度、对比度、色温、伽马、色彩模式 | 显示器的 OSD 菜单 |
| 输入 | 正在使用的端子、自动切换、画面分割 | OSD 的输入菜单 |
| 显示 | 分辨率、缩放比例、方向、刷新率 | OS 的显示设置 |
| 色彩管理 | ICC 配置文件、夜间模式的设置 | OS 的色彩管理・显示器设置 |

各画面用手机拍照留存，就省得重新找项目名。值的名称因机型而异，因此不只留数字，项目名也留下来。

## 切分症状之后再重置

初始化之前，先确认症状是否由设置引起。画面不显示时，确认信号线缆的连接与"输入选择"。BenQ 的支持 FAQ 里也介绍了同样的步骤（对象产品在页面上有记载）。如果只是输入切换到了别的端子，就不需要初始化。

偏暗、颜色不对时，看更换线缆或换别的输入端子后症状是否变化。类似烧屏的残影也不一定只是设置的问题。BenQ 的 FAQ 说明，LCD 的残影一般不是永久性的，部分机型带残影清洁功能。画面的详细确认汇总在[显示器画面一直偏暗回不来时的确认](/sns-affiliate-loop/zh-cn/2026/12/15/monitor-too-dark/)一文中，连接可疑时可参考《显示器不被识别时的确认》。

## 把 OS 一侧的设置与显示器一侧分开考虑

显示器的 OSD 与 Windows 等 OS 的显示设置是分别运作的。Microsoft 的支持页面介绍，在 Windows 的"显示"设置中可以按每台显示器更改分辨率、缩放比例、方向。分辨率自行变化时，确认显卡驱动程序的更新。文字模糊、摆放错位这类症状，比起初始化，先确认 OS 一侧的分辨率与缩放比例更快捷。即使初始化显示器，OS 的设置也不会还原，反过来也一样。

## 初始化之后的还原方法

初始化之后画面一片漆黑也不一定是故障。有时输入回到了别的端子，所以重新选择线缆所插的端子。画面出来后，还原记录下来的画质与输入设置。颜色与亮度的调整也可参考《调整显示器颜色之前确认的事》的步骤。

初始化后症状仍不变化，或同样的症状在别的 PC 上也出现时，也要考虑不是设置问题而是本体的故障。保修期与修理窗口请确认厂商的指引，不要勉强自行解决，进行咨询。

## 总结

- 初始化不是撤销操作，而是替换成出厂值的操作。先记录现在的设置
- 画面不出、偏暗、有残影这类症状，先切分输入・线缆・OS 设置等其他原因
- 初始化之后还原输入端子与画质设置，没有变化时确认厂商的修理指引

相关阅读: 初始化键盘设置前确认的事、[初始化麦克风设置前确认的事](/sns-affiliate-loop/zh-cn/2026/12/15/microphone-before-reset/)、初始化鼠标设置前确认的事。

## 参考资料

- Microsoft"Change your screen resolution and layout in Windows": [页面](https://support.microsoft.com/en-us/windows/change-screen-resolution-in-windows-5effefe3-2eac-e306-0b5d-2073b765876b) (确认日期: 2026-12-15)
- BenQ"画面不显示？": [页面](https://www.benq.com/ja-jp/support/faq/0117012r.html) (确认日期: 2026-12-15)
- BenQ"什么是烧屏？请告知避免或解决的方法。": [页面](https://www.benq.com/ja-jp/support/faq/0122011.html) (确认日期: 2026-12-15)

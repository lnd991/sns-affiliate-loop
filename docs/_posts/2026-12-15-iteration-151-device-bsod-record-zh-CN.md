---
layout: post
title: "出现蓝屏时的记录留法"
description: "整理出现蓝屏（停止代码错误）时，留下屏幕信息・事件日志・转储文件用于原因排查的步骤。"
category: device
translation_key: iteration-151-device-bsod-record
lang: zh-CN
permalink: /zh-cn/2026/12/15/iteration-151-device-bsod-record/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51007.svgaffiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BITNH+2LH2R6+5XO8+5ZEMQ"
affiliate_advertiser: "即モバ"

---

蓝屏是Windows判断无法继续安全运行时而停止处理的“Bug检查（停止代码错误）”画面。多数情况重启后就能回到平时的操作，但如果以同一个停止代码反复出现，用于缩小原因范围的记录就有用。这里整理画面出现后想留下的信息，以及其保管处・用法。本简体中文版不包含日文版的联盟营销链接。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="出现蓝屏时，拍摄屏幕，记下停止代码，保存转储与日志，然后进行检索或咨询">
<defs><marker id="arr151" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 拍摄屏幕</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 停止代码</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 转储与日志</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 检索・咨询</text>
</svg>
<figcaption>重启之前拍摄屏幕，记下停止代码，保存转储与日志，然后进行检索或咨询。</figcaption>
</figure>

## 先记下屏幕的信息

停止代码的画面，下部有时会显示 `PAGE_FAULT_IN_NONPAGED_AREA` 或 `MEMORY_MANAGEMENT` 这样的停止代码与运行中的模块名。画面用手机拍下来就足够。同时把发生的日期时间与之前的操作记下来，能用于之后的排查。

- 停止代码（英文字母的代码名与 `0x...` 形式的编号）
- 如果有显示，模块名（`〜.sys` 等）
- 发生的日期时间与其之前刚做的操作（更新、设备的插拔、软件的安装）
- 重启后同样的症状是否继续，还是一次就恢复了

另外，Microsoft说明，Windows 11 的 24H2 之后停止时的画面会变黑等，颜色与显示因版本而异。即使外观不同，作为停止代码的处理是一样的。

## 停止自动重启，留下转储

停止后PC马上重启的话，就没有确认画面的时间。先打开“高级系统设置”，依次进入 **系统属性 → 高级 → 启动和故障恢复 → 设置**，把 **写入调试信息** 设为 **自动内存转储**。按Microsoft的步骤，设置后重启使之反映。

转储文件的保存处按种类而定。

| 转储的种类 | 保存处 |
| --- | --- |
| 小内存转储（256KB） | `%SystemRoot%\Minidump` |
| 内核内存转储 | `%SystemRoot%\MEMORY.DMP` |
| 完全内存转储 | `%SystemRoot%\MEMORY.DMP` |
| 自动内存转储 | `%SystemRoot%\MEMORY.DMP` |

转储是原因调查的材料，但占用容量。磁盘剩余空间少的话，先完成《PC的剩余空间》那样的整理就安心。

## 用事件日志确认发生的日期时间

重启后，打开事件查看器的“Windows 日志 → 系统”，确认停止发生的日期时间前后出现的重大错误。Microsoft也把在事件日志上确认停止代码列为故障排除的最初步骤。即使没拍到画面，有时也能从这里得到停止代码的线索。

## 复发时的排查顺序

记录备齐后，按Microsoft列举的基本步骤排查。

1. 有之前刚添加的硬件就拔下再重启
2. 无法启动时用安全模式开机
3. 在设备管理器确认带“!”的设备，更新驱动程序
4. 确保磁盘的剩余空间（Microsoft举出10〜15%为大致标准）
5. 应用Windows Update
6. 没有改善的话，使用系统还原等恢复选项

按Microsoft的分析，停止错误的原因中第三方驱动程序约占70%，硬件约占10%，Microsoft的代码约占5%，其余约15%是内存损坏而无法解析的部分。也就是说，不一定能从记录确定原因。更新的确认也可参考《居家办公的PC维护》。

## 记录备忘的模板

把下面的项目整理进备忘，检索和向支持咨询就顺利。

- 发生的日期时间与当时正在用的软件
- 停止代码与模块名（有屏幕照片就附上）
- 之前的操作（更新、外接设备的连接、设置更改）
- 转储文件的名称与保存处
- 试过的应对与其后的症状

关机的方式或重启的方式不自然时，同时进行电源与布线的确认。《居家办公的电源与布线》里汇总了确认项目。另外，为了守住工作数据，在症状平静下来的阶段，按《备份》的步骤把数据退避就安全。

## 总结

- 停止代码的画面，连同日期时间・之前的操作一起拍摄记下
- 停止自动重启，留下 `MEMORY.DMP` 或 `Minidump` 的转储
- 备齐事件日志与记录备忘后，按驱动程序・硬件・剩余空间的顺序排查

## 参考资料

- Microsoft 支持“Troubleshooting Windows unexpected restarts and stop code errors”: [页面](https://support.microsoft.com/windows/resolving-blue-screen-errors-in-windows-60b01860-58f2-be66-7516-5c45a66ae3c6) (确认日期: 2026-12-15)
- Microsoft Learn“Stop code error or bug check troubleshooting - Windows Client”: [页面](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/stop-code-error-troubleshooting) (确认日期: 2026-12-15)
- Microsoft Learn“Bug Check Code Reference - Windows drivers”: [页面](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/bug-check-code-reference2) (确认日期: 2026-12-15)

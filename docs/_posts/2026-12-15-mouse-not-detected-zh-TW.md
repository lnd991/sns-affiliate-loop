---
layout: post
title: "滑鼠無法辨識時的確認順序 — 依連接・配對・驅動程式切分"
description: "滑鼠沒有反應或無法辨識時，整理以 USB 埠與纜線、無線配對、裝置管理員、在別的 PC 切分的順序確認的步驟，以 Microsoft 的支援資訊為基礎。"
category: device
translation_key: mouse-not-detected
lang: zh-TW
permalink: /zh-tw/2026/12/15/mouse-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56021.svg
sponsor_unit: "dxaffiliate: true"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

滑鼠沒有反應時，原因不一定是滑鼠本體。常常是在供電、USB 埠、集線器、電池、配對、驅動程式的某一處卡住了。這裡以 Microsoft 的支援資訊為基礎，整理從負擔少的順序確認的手續。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="滑鼠無法辨識時，依連接與電源、配對、驅動程式、在別的 PC 確認的順序查看">
<defs><marker id="arr-mouse-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 連接與電源</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 配對</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 驅動程式</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 在別的PC確認</text>
</svg>
<figcaption>從左依序確認，找到原因的階段就修正那裡。</figcaption>
</figure>

## 首先依症狀切分

即使一句「無法辨識」，要看的地方也會依症狀而不同。

| 症狀 | 懷疑的地方 | 首先要做的事 |
| --- | --- | --- |
| 連燈都不亮 | 供電・纜線・電池 | 直接接到別的埠，更換電池 |
| 燈亮但游標沒有出現 | 辨識・驅動程式 | 看裝置管理員 |
| 只有藍牙滑鼠連不上 | 配對 | 先移除再重新加入 |
| 在別的 PC 會動 | PC 端 | 確認埠與驅動程式 |

## 確認連接與電源

首先，看電是否有送達、是否能被當成 USB 裝置拾取。Microsoft 的支援也指引，拔下 USB 纜線稍等片刻，等驅動程式釋放後再插回的方法。

- 約等待 10 秒後再插回
- 試別的 USB 埠（前面・背面、USB 2.0・3.0）
- 拔掉集線器直接連接；要使用集線器時確認供電
- 看纜線的傷、電池沒電、充電不足、底面的電源開關、感應器的污垢

## 確認無線的連接

把接收器拔下 10 秒再插回。底面或接收器上有重設按鈕就按下。藍牙在「設定 > 藍牙與裝置」確認開啟，沒有出現清單時，把裝置偵測設為「詳細」。這樣仍不行時，「移除裝置」再重新加入。藍牙本身可疑時，執行疑難排解與配接卡的驅動程式更新。

## 用裝置管理員看狀態

游標沒有出現時，右鍵點「開始」開啟裝置管理員，看「滑鼠與其他指標裝置」「人性化介面裝置」「通用序列匯流排控制器」。有警告標示的項目，讀「裝置狀態」的程式碼。

- 程式碼 10: 無法啟動 → 更新驅動程式
- 程式碼 28: 未安裝驅動程式 → 移除後重新掃描
- 程式碼 43: 回報問題而停止 → 重新安裝
- 程式碼 22: 已停用 → 啟用

驅動程式用「更新驅動程式」或 Windows Update 更新，沒有改善時解除安裝後執行「掃描硬體變更」。USB 裝置整體都是同樣症狀時，請先確認「[USB 裝置未被辨識時](/sns-affiliate-loop/zh-tw/2026/12/15/usb-device-not-recognized/)」的文章。

## 用別的 PC・別的滑鼠切分

把同一個滑鼠接到別的 PC 試。在那裡也不動就是滑鼠本體，會動就是 PC 端。反過來，把別的滑鼠接到現在的 PC 試，會動就是原本的滑鼠，不動就是 PC 端，可以這樣判斷。游標有出現但會中斷・跳動時，在「設定 > 藍牙與裝置 > 滑鼠」確認游標速度與「提高游標精確度」，詳細請看「[滑鼠中斷時](/sns-affiliate-loop/zh-tw/2026/12/15/mouse-disconnects/)」的文章。鍵盤也沒有反應時，也請一併參考「鍵盤無法辨識時」的文章。

## 總結

- 先看供電與 USB 連接，依埠・不用集線器・電池的順序嘗試
- 無線看接收器的重新插拔、重設、重新配對
- 用裝置管理員的程式碼判斷是驅動程式還是停用
- 用別的 PC・別的滑鼠比較，分開本體與 PC 端
- 詢問前記下症狀、試過的事、錯誤碼

延伸閱讀：「[麥克風無法辨識時的確認順序 — 依輸入對象・權限・應用程式・驅動程式切分](/sns-affiliate-loop/zh-tw/2026/12/15/microphone-not-detected/)」

## 參考資料

- Microsoft 支援「Mouse and keyboard problems in Windows」: [頁面](https://support.microsoft.com/en-us/windows/hardware/input-devices/mouse-and-keyboard-problems-in-windows) (確認日期: 2026-12-15)
- Microsoft 支援「Change mouse settings」: [頁面](https://support.microsoft.com/en-us/windows/hardware/input-devices/change-mouse-settings) (確認日期: 2026-12-15)
- Microsoft 支援「Error codes in Device Manager in Windows」: [頁面](https://support.microsoft.com/en-us/windows/hardware/drivers/error-codes-in-device-manager-in-windows) (確認日期: 2026-12-15)
- Microsoft 支援「Fix Bluetooth problems in Windows」: [頁面](https://support.microsoft.com/en-us/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows) (確認日期: 2026-12-15)

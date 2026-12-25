---
layout: post
title: "螢幕初始化設定前要確認的事"
description: "為了在記錄初始化會失去的設定、切分症狀之後再重設，整理包含螢幕端與 OS 端差異的手續。"
category: device
translation_key: monitor-before-reset
lang: zh-TW
permalink: /zh-tw/2026/12/15/monitor-before-reset/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56014.svg
sponsor_unit: "dxaffiliate: true"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

螢幕狀況不佳時，可能會想「初始化設定就會修好」。但初始化不是復原的操作，而是換成出廠值的操作。亮度、顏色、輸入的切換、遊戲用的設定會一次全部改變。症狀的原因在別處時，只會增加重新設定的功夫。這裡整理重設之前想先完成的確認。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="初始化之前，進行症狀的備忘、設定的記錄、切分原因，初始化之後還原設定">
<defs><marker id="arr-monitor-before-reset" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">備忘症狀</text>
<path d="M155 75H185" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-before-reset)"/>
<rect x="195" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="265" y="82" text-anchor="middle" fill="#ffffff" font-size="15">記錄設定</text>
<path d="M340 75H370" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-before-reset)"/>
<rect x="380" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="450" y="82" text-anchor="middle" fill="#ffffff" font-size="15">切分原因</text>
<path d="M525 75H555" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-before-reset)"/>
<rect x="565" y="45" width="100" height="60" rx="10" fill="#312e81"/>
<text x="615" y="82" text-anchor="middle" fill="#ffffff" font-size="15">初始化</text>
<path d="M670 75H690" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-before-reset)"/>
<rect x="695" y="45" width="95" height="60" rx="10" fill="#312e81"/>
<text x="742" y="82" text-anchor="middle" fill="#ffffff" font-size="15">還原</text>
</svg>
<figcaption>初始化是最後的手段。先留下症狀與設定再執行，無法復原時也容易重建。</figcaption>
</figure>

## 知道初始化會改變什麼

螢幕的「重設」「初始化」，有只還原畫質的，也有連輸入的設定、省電、OSD 的語言都還原的。還原的範圍因機型而異，先確認使用說明書的「初始化」「出廠時的設定」。特別難注意到的是輸入的自動切換、HDR、反應速度、畫面的旋轉、USB 集線器與鍵盤・滑鼠的共用功能。這些多半依使用方式調整過，初始化會回到原樣。

## 先記錄現在的設定

初始化之前，把現在的值留成照片或備忘。不需要全部抄，只要想之後還原的項目就夠。

| 記錄的項目 | 例子 | 確認的地方 |
| --- | --- | --- |
| 畫質 | 亮度、對比、色溫、伽瑪、色彩模式 | 螢幕的 OSD 選單 |
| 輸入 | 使用的端子、自動切換、畫面分割 | OSD 的輸入選單 |
| 顯示 | 解析度、縮放、方向、更新率 | OS 的顯示器設定 |
| 色彩的管理 | ICC 設定檔、夜間模式的設定 | OS 的色彩管理・顯示器設定 |

各畫面用智慧型手機拍下來，就不用重新找項目名。值的名稱因機型而異，不只數字，項目名也要留下。

## 切分症狀之後再重設

初始化之前，確認症狀是否由設定引起。畫面沒有顯示時，確認訊號纜線的連接與「輸入選擇」。BenQ 的支援 FAQ 也指引同樣的手續（對象產品記載在頁面上）。輸入只是切換到別的端子的話，不需要初始化。

暗、顏色奇怪時，換纜線或用別的輸入端子，看症狀是否改變。烙印般的殘影，也不一定只是設定的問題。BenQ 的 FAQ 說明，LCD 的殘影一般不是永久的，部分機型有殘影清潔功能。畫面的詳細整理在「[螢幕畫面暗著回不來時的確認](/sns-affiliate-loop/zh-tw/2026/12/15/monitor-too-dark/)」，連接可疑時整理在「螢幕無法辨識時的確認」。

## 分開思考 OS 端的設定與螢幕端

螢幕的 OSD 與 Windows 等 OS 的顯示設定是分別運作的。Microsoft 的支援頁面說明，Windows 的「顯示器」設定可以對每台螢幕變更解析度、縮放、方向。解析度自己變化時，確認顯示卡驅動程式的更新。文字模糊、配置錯位等症狀，比起初始化，確認 OS 端的解析度與縮放是捷徑。初始化螢幕，OS 的設定不會還原，反之亦然。

## 初始化之後的還原方式

初始化的直後畫面變全黑，不一定是故障。輸入可能回到別的端子，重新選擇纜線插著的端子。畫面出來之後，還原記錄的畫質與輸入的設定。顏色或亮度的調整，也可參考「螢幕色彩調整前要確認的事」的手續。

初始化之後症狀不變時，或同樣的症狀在別的 PC 也出現時，可能是機身的問題而非設定的問題。保固期間與修理窗口確認製造商的說明，不要勉強自行解決，先諮詢。

## 總結

- 初始化不是復原的操作，而是換成出廠值的操作。先記錄現在的設定
- 畫面不出來、暗、有殘影等症狀，先切分輸入・纜線・OS 設定等別的原因
- 初始化之後還原輸入端子與畫質設定，沒有變化時確認製造商的修理說明

延伸閱讀：「鍵盤初始化設定前要確認的事」、「[麥克風初始化設定前要確認的事](/sns-affiliate-loop/zh-tw/2026/12/15/microphone-before-reset/)」、「滑鼠初始化設定前要確認的事」

## 參考資料

- Microsoft「Change your screen resolution and layout in Windows」: [頁面](https://support.microsoft.com/en-us/windows/change-screen-resolution-in-windows-5effefe3-2eac-e306-0b5d-2073b765876b) (確認日期: 2026-12-15)
- BenQ「畫面沒有顯示？」: [頁面](https://www.benq.com/ja-jp/support/faq/0117012r.html) (確認日期: 2026-12-15)
- BenQ「什麼是烙印？請告訴我避免或解決的方法。」: [頁面](https://www.benq.com/ja-jp/support/faq/0122011.html) (確認日期: 2026-12-15)

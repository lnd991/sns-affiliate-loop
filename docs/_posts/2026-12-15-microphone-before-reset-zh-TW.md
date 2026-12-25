---
layout: post
title: "麥克風初始化設定前要確認的事"
description: "麥克風狀況不佳時，在初始化設定之前，整理會消失的設定、症狀的備忘、靜音與權限的確認、要記錄的項目、初始化後的還原方式，以 Microsoft 與 Google 的官方支援為基礎彙整。"
category: device
translation_key: microphone-before-reset
lang: zh-TW
permalink: /zh-tw/2026/12/15/microphone-before-reset/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52018.svg
sponsor_unit: "dxaffiliate: true"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

麥克風狀況不佳時，「初始化設定」看起來是快速的解決方法。但初始化不是把東西變回原樣的操作，而是換成預設值的操作。輸入設備、音量、每個應用程式的權限、音效強化都會改變，也可能沒修好卻先失去了設定。整理初始化之前想先完成的確認，以 Microsoft 與 Google 的官方支援為依據。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="麥克風的初始化在備忘症狀、記錄設定、切分原因之後進行，最後還原設定">
<defs><marker id="arr-microphone-before-reset" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 備忘症狀</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-before-reset)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 記錄設定</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-before-reset)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 切分原因</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-before-reset)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 初始化與還原</text>
</svg>
<figcaption>初始化放到最後，之前先留下症狀與設定。</figcaption>
</figure>

## 先知道初始化會消失什麼

「麥克風的初始化」不只一種。有 Windows 的音效設定、隱私權限、會議應用程式、瀏覽器的網站權限、驅動程式、耳機麥克風等設備本體的設定。層不同，要修的地方也不同。Microsoft 的疑難排解也分成音效強化、預設設備、音訊服務、驅動程式等階段。設備本體的初始化整理在「[耳機麥克風初始化設定前要確認的事](/sns-affiliate-loop/zh-tw/2026/12/15/headset-before-reset/)」。

## 備忘症狀與使用的應用程式

初始化之前，用一行留下從什麼時候開始・在哪個應用程式・發生什麼。錄不到音、對方聽不到、音量小、會中斷，看的場所會因症狀而不同。只有 Web 會議就是應用程式或瀏覽器，到處都發生就懷疑 Windows 或設備。有備忘，之後就能在相同條件下比較。

## 初始化之前先切分原因

首先，確認麥克風是否被靜音。Microsoft 也把靜音列在最前面。接著在「設定」→「系統」→「音效」選擇輸入設備，用內容的「麥克風測試」確認錄音與播放。輸入音量小時用滑桿調整。這樣還不行的話，把音效強化關閉，也檢查「裝置用途」是否啟用。

權限也要看。在「設定」→「隱私權與安全性」→「麥克風」確認「麥克風存取」「允許應用程式存取您的麥克風」、要用的應用程式的開關是否開啟。桌面應用程式不會出現在清單，用「允許桌面應用程式存取您的麥克風」控制。在瀏覽器開會議時，在 Chrome 的「設定」→「隱私權與安全性」→「網站設定」→「麥克風」確認對象網站的權限與預設的麥克風。

## 想先記錄下來的設定

用備忘或照片只留下想還原的項目。

| 層 | 初始化時容易改變的內容 | 記錄的地方 |
| --- | --- | --- |
| Windows 的音效 | 預設的輸入設備、輸入音量、音效強化 | 「設定」→「系統」→「音效」 |
| Windows 的隱私權 | 麥克風存取、每個應用程式的權限 | 「設定」→「隱私權與安全性」→「麥克風」 |
| 會議應用程式 | 輸入設備、靜音、噪音抑制 | 各應用程式的語音設定 |
| 瀏覽器 | 每個網站的權限、預設的麥克風 | Chrome 的「網站設定」→「麥克風」 |
| 設備本體 | 配對、機身的音效設定 | 製造商的說明書 |

機身的項目因機型而異，用說明書確認。

## 初始化時的順序與還原方式

首先，把不初始化就能還原的東西先還原。關掉強化的話改回原值，關掉的權限改回原本的開啟，刪掉的瀏覽器例外重新允許。重新安裝驅動程式時，在裝置管理員開啟「音效、視訊及遊戲控制器」，對對象的裝置執行「解除安裝裝置」。勾選「刪除此裝置的驅動程式軟體」後重新開機，Windows 會嘗試重新安裝。沒有恢復時執行「掃描硬體變更」。

不佳的狀況持續時，重新啟動「Windows Audio」與「Windows Audio Endpoint Builder」等服務。更新之後變差時，也可以選擇驅動程式的回復。

初始化之後，依序重新設定輸入設備、音量、音效強化、應用程式的麥克風、網站的權限，用測試錄音確認。修不好時，用「[麥克風無法辨識時的確認順序](/sns-affiliate-loop/zh-tw/2026/12/15/microphone-not-detected/)」或「[視訊會議的音訊檢查](/sns-affiliate-loop/zh-tw/2026/12/11/iteration-144-web-meeting-audio-check/)」切分原因。

## 總結

- 「初始化」因層而異。分開思考 Windows、應用程式、瀏覽器、驅動程式、設備本體
- 初始化之前備忘症狀，確認靜音、預設的輸入設備、權限、音效強化
- 記錄想還原的設定之後再初始化，把設定的重新輸入與測試錄音當成一組進行

延伸閱讀：「[螢幕初始化設定前要確認的事](/sns-affiliate-loop/zh-tw/2026/12/15/monitor-before-reset/)」

## 參考資料

- Microsoft 支援「Fix microphone problems」: [頁面](https://support.microsoft.com/en-us/windows/hardware/drivers/fix-microphone-problems) (確認日期: 2026-12-15)
- Microsoft 支援「Windows camera, microphone, and privacy」: [頁面](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (確認日期: 2026-12-15)
- Microsoft 支援「Fix sound or audio problems in Windows」: [頁面](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (確認日期: 2026-12-15)
- Google Chrome 說明「Use your camera and microphone in Chrome」: [頁面](https://support.google.com/chrome/answer/2693767) (確認日期: 2026-12-15)

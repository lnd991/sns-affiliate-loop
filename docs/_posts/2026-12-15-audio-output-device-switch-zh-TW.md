---
layout: post
title: "聲音輸出裝置自行切換時 — 從預設裝置與應用程式端的選擇開始確認"
description: "整理聲音輸出裝置自行切換時，依 Windows 的預設輸出裝置、各應用程式的喇叭設定、連線的時機、藍牙重新連線的順序確認的步驟。"
category: device
translation_key: audio-output-device-switch
lang: zh-TW
permalink: /zh-tw/2026/12/15/audio-output-device-switch/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54006.svg
sponsor_unit: "dxaffiliate: true"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

明明想用耳麥聽，聲音卻從螢幕的喇叭出來，或在會議中切換，這種情況時有所聞。多半不是故障，而是預設的輸出裝置變了，或應用程式端選了別的裝置。依序確認。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="聲音輸出裝置自行切換時，依預設輸出裝置、應用程式的喇叭設定、連線的時機、藍牙重新連線的順序確認">
<defs><marker id="arr54006" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 預設輸出</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54006)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 應用程式設定</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54006)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 連線時機</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54006)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 藍牙重新連線</text>
</svg>
<figcaption>OS 的預設與應用程式的選擇不一致時，看起來就像被切換了。</figcaption>
</figure>

## 檢視預設的輸出裝置

首先，看 Windows 選了什麼作為輸出裝置。在「設定」→「系統」→「音效」→「輸出」可以選擇想使用的喇叭或耳麥。Microsoft 的「修正 Windows 的聲音問題」也首先指引確認輸出裝置。HDMI 螢幕有的內建喇叭，螢幕名稱可能被選為輸出目的地。也可以從工作列的音量圖示切換。

## 檢視各應用程式的喇叭設定

在 Windows 修正了，卻只有會議應用程式沒有聲音時，看應用程式端的喇叭設定。Teams、Meet、Zoom 等各自有獨立的喇叭選擇。有時 OS 的設定改了，應用程式卻保留舊的選擇，因此應用程式端也對準同一個裝置。Windows 也有按應用程式指定音量與輸出目的地的功能，特定應用程式變成別的裝置時也要確認。

## 檢視連線的時機

在打開螢幕電源之後，或重新插入 USB 耳麥之後切換的情況，是連線的順序在影響。Microsoft 的「修正找不到音訊輸出裝置的問題」的步驟中，也列出了確認連線與預設裝置。對策上，「會議前先接好裝置再打開應用程式」「在音效設定中停用不用的輸出裝置」這樣的整理有效。透過擴充底座（dock）或集線器（hub）連線時，也把集線器拔掉，以直接連線確認。

## 確認藍牙的重新連線

藍牙耳麥在電源重新開啟或從睡眠恢復時會重新連線，那個時機輸出目的地可能改變。用工作列的音量圖示確認目前的輸出目的地，不同就重新選擇。仍然切換時，先中斷連線再重連，把 PC 端的預設裝置固定為耳麥。別的應用程式正常，只有特定場景切換時，優先重新檢視應用程式的裝置設定。

## 從症狀切分

| 症狀 | 該懷疑的位置 | 確認內容 |
| --- | --- | --- |
| 聲音從螢幕出來 | 預設輸出 | 在音效設定選耳麥 |
| 只有會議沒有聲音 | 應用程式的選擇 | 應用程式內的喇叭設定 |
| 從睡眠恢復就切換 | 連線的時機 | 恢復後在工作列重新選擇 |
| 哪個應用程式都不穩定 | 裝置與驅動程式 | 重新連線與製造商支援 |

## 總結

- 確認 Windows 預設的輸出裝置
- 會議應用程式端的喇叭選擇也對準同一個裝置
- 整理連線的順序，停用不用的輸出
- 藍牙用中斷與重連重新固定預設

耳麥的選擇可參考「[在家工作的耳麥選擇](/sns-affiliate-loop/zh-tw/2026/12/09/iteration-098-home-office-headset/)」，麥克風端可參考「[PC 麥克風的導入前確認](/sns-affiliate-loop/zh-tw/2026/12/11/pc-microphone-checklist/)」，整體的點檢可參考「[Web 會議的聲音檢查](/sns-affiliate-loop/zh-tw/2026/12/11/iteration-144-web-meeting-audio-check/)」。

## 參考資料

- Microsoft 支援「Fix sound or audio problems in Windows」: [頁面](https://support.microsoft.com/en-us/windows/hardware/audio/fix-sound-or-audio-problems-in-windows) (確認日期: 2026-12-15)
- Microsoft 支援「Fix missing or undetected audio output device in Windows」: [頁面](https://support.microsoft.com/en-us/windows/hardware/audio/fix-missing-or-undetected-audio-output-device-in-windows) (確認日期: 2026-12-15)

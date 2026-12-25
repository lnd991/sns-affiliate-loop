---
layout: post
title: "麥克風無法辨識時的確認順序 — 依輸入對象・權限・應用程式・驅動程式切分"
description: "麥克風無法辨識時，整理依連接與輸入對象、Windows 的麥克風權限、應用程式與瀏覽器的權限、驅動程式與其他 PC 的切分順序確認的手續，以 Microsoft 與 Google 的官方支援為基礎。"
category: device
translation_key: microphone-not-detected
lang: zh-TW
permalink: /zh-tw/2026/12/15/microphone-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52005.svg
sponsor_unit: "dxaffiliate: true"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

即使說「麥克風無法辨識」，連清單裡都沒有、清單裡有但電表不動、只有特定應用程式不能用，看的地方都不同。在換新之前，依連接、Windows 的權限、應用程式、驅動程式的順序切分，就能找到可以修的地方。依 Microsoft 與 Google 的官方支援整理。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="麥克風無法辨識時，依連接與輸入對象、Windows 的權限、應用程式與瀏覽器、驅動程式與其他 PC 的順序確認">
<defs><marker id="arr-microphone-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 連接・輸入對象</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Windows 的權限</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 應用程式・瀏覽器</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 驅動程式・其他PC</text>
</svg>
<figcaption>從左邊依序確認，發現問題的階段就修正該處。</figcaption>
</figure>

## 把症狀分成4種

用下面的表分出自己的狀態。

| 症狀 | 懷疑的地方 | 最初要看的事 |
| --- | --- | --- |
| 輸入裝置的清單裡沒有 | 連接・驅動程式 | 埠、纜線、裝置管理員 |
| 清單裡有但電表不動 | 預設的輸入對象・靜音 | 輸入裝置的選擇與音量 |
| 只有特定應用程式不能用 | 應用程式・瀏覽器的權限 | 應用程式設定、每個網站的權限 |
| 在別的 PC 可以用 | PC 端的設定 | Windows 的權限與驅動程式 |

## 確認連接與輸入對象

首先，看麥克風是否正確連接。使用 USB 集線器時拔掉集線器，直接接到 PC 本體的其他 USB 埠。3.5mm 端子依照 Microsoft 的說明，粉紅色是麥克風輸入，綠色是聲音輸出。USB-C 的轉接器也要確認是否支援音訊。藍牙的麥克風，重新檢視配對與連接。

接著確認 Windows 的輸入對象。在「設定」→「系統」→「音效」→「輸入」選擇裝置，用麥克風測試看聲音是否反映到電表。有時只是選到別的麥克風就解決了。依連接方式的切分也可參考「[耳機麥克風無法辨識時的確認順序](/sns-affiliate-loop/zh-tw/2026/12/15/headset-not-detected/)」。

## 確認 Windows 的麥克風權限

清單裡沒有時，也懷疑 Windows 的權限。Microsoft 指引，更新之後偵測不到麥克風時，需要對應用程式的許可。在「設定」→「隱私權與安全性」→「麥克風」確認下列項目是否開啟。

- 「麥克風存取」
- 「允許應用程式存取您的麥克風」
- 要用的應用程式各自的開關

桌面應用程式不會出現在清單，用「允許桌面應用程式存取您的麥克風」控制。內建於網路攝影機的麥克風，可能也需要同一處「相機」的權限。

## 確認應用程式與瀏覽器的權限

即使 Windows 端允許，應用程式端沒有權限就不能用。在會議應用程式的設定，看輸入對象是否為目的的麥克風、是否被靜音。耳機麥克風的靜音開關、服務端的靜音也要解除。

在瀏覽器使用會議服務時，也需要每個網站的權限。Chrome 的話在「設定」→「隱私權與安全性」→「網站設定」→「麥克風」確認對象網站的權限與預設的麥克風。Microsoft Edge 也一樣，除了 Windows 的權限，還需要每個網站的權限。沒有反映時，重新啟動瀏覽器或 PC。應用程式端輸入對象的想法，在「[耳機麥克風的麥克風沒被使用時](/sns-affiliate-loop/zh-tw/2026/12/15/iteration-149-device-headset-mic-not-used/)」也有提到。

## 用驅動程式與其他 PC 切分

到這裡都修不好時，重新安裝驅動程式。在裝置管理員展開「音效、視訊及遊戲控制器」，對音訊裝置按右鍵選「解除安裝裝置」。勾選「刪除此裝置的驅動程式軟體」執行，重新開機 PC。沒有重新安裝時，執行「動作」→「掃描硬體變更」，用「更新驅動程式」更新到最新。

這樣還不行的話，把同一個麥克風接到別的 PC 試試。在別的 PC 能辨識就是 PC 端，哪台 PC 都不行就是麥克風端的問題。把試過的步驟與錯誤訊息告訴製造商的支援諮詢。換新前的確認也可參考「[PC 麥克風的選購前確認](/sns-affiliate-loop/zh-tw/2026/12/11/pc-microphone-checklist/)」。

## 總結

- 依輸入清單裡沒有、還是有但電表不動，分開看的地方
- 拔掉集線器改直連，確認粉紅色的麥克風端子與預設的輸入對象
- Windows 的權限與應用程式・每個網站的權限兩邊都要看
- 重新安裝驅動程式，用別的 PC・別的麥克風切分

## 參考資料

- Microsoft 支援「Fix microphone problems」: [頁面](https://support.microsoft.com/en-us/windows/hardware/drivers/fix-microphone-problems) (確認日期: 2026-12-15)
- Microsoft 支援「Windows camera, microphone, and privacy」: [頁面](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (確認日期: 2026-12-15)
- Microsoft 支援「Fix sound or audio problems in Windows」: [頁面](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (確認日期: 2026-12-15)
- Google Chrome 說明「Use your camera and microphone in Chrome」: [頁面](https://support.google.com/chrome/answer/2693767) (確認日期: 2026-12-15)

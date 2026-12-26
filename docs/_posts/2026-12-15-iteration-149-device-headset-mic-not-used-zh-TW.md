---
layout: post
title: "耳機麥克風的麥克風沒被使用時 — 從輸入裝置依序確認"
description: "耳機麥克風的麥克風沒被使用時，依 OS 的輸入裝置、麥克風的隱私設定、應用程式與瀏覽器的權限、靜音開關與連接，依序切分問題的步驟整理。"
category: device
translation_key: iteration-149-device-headset-mic-not-used
lang: zh-TW
permalink: /zh-tw/2026/12/15/iteration-149-device-headset-mic-not-used/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51005.svg
sponsor_unit: "dxaffiliate: true"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

戴著耳機麥克風卻傳不出聲音時，原因不一定是裝置的故障。多半是選了別的麥克風、權限沒有允許、靜音還留著的其中之一。從負擔少的順序確認。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="麥克風沒被使用時，依輸入裝置、OS 的允許、應用程式的允許、靜音與連接的順序確認">
<defs><marker id="arr149" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 輸入裝置</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. OS 的允許</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 應用程式的允許</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 靜音・連接</text>
</svg>
<figcaption>從上游依序確認，容易找到該修的地方。</figcaption>
</figure>

## 看輸入裝置的選擇

最先看選了什麼當麥克風。Windows 在「設定」→「系統」→「音效」→「輸入」。有時選到顯示器或視訊鏡頭內建的麥克風。會議應用程式也有自己的麥克風設定，把 OS 與應用程式兩邊都對準耳機麥克風。Google Meet 的說明也把正確的麥克風選擇列為最初的確認事項。

## 確認 OS 的麥克風允許

Windows 開啟「設定」→「隱私權與安全性」→「麥克風」，確認「麥克風存取」與「允許應用程式存取您的麥克風」，以及要用的應用程式的個別開關。清單中沒有的傳統型應用程式，由「允許傳統型應用程式存取您的麥克風」控制。使用中工作列會出現麥克風圖示。Edge 還需要各網站的允許。

## 確認瀏覽器與網站的權限

Chrome 在「設定」→「隱私權與安全性」→「網站設定」→「麥克風」，確認允許狀態與預設的麥克風。Meet 說明，在 Meet 本身、瀏覽器、OS 三層都需要允許。沒有反映時，用 `chrome://restart` 重新啟動 Chrome 再重新加入。

## 確認靜音與連接

解除線材上的靜音開關與會議服務端的靜音。藍牙則看是否開啟、是否連到正確的音效裝置。有線的麥克風輸入通常是粉紅色的插孔。換到其他 USB 連接埠、拔掉集線器等切分也有效。

## 依症狀切分問題

| 症狀 | 懷疑的地方 | 要確認的事 |
| --- | --- | --- |
| 音量表不動 | 輸入裝置 | OS 與應用程式選同一裝置 |
| 別的應用程式能用 | 網站的權限 | 瀏覽器與 Meet 的允許 |
| 突然不能用 | 靜音・連接 | 開關、藍牙、重新啟動 |
| 哪個應用程式都不行 | 驅動程式・裝置 | 其他連接埠、別台 PC、製造商 |

到這裡仍修不好時，確認錄音裝置是否被停用、驅動程式是否最新，最後向製造商的支援諮詢。

## 總結

- 在 OS 與會議應用程式兩邊確認輸入裝置
- 確認麥克風的允許與瀏覽器各網站的允許
- 解除靜音開關、藍牙連接、應用程式的靜音
- 修不好時從症狀收斂懷疑的地方，最後向製造商詢問

麥克風的選擇可參考「[居家工作的耳機麥克風選擇](/sns-affiliate-loop/zh-tw/2026/12/09/iteration-098-home-office-headset/)」，聽不清楚的切分可參考「[Web 會議的聲音檢查](/sns-affiliate-loop/zh-tw/2026/12/11/iteration-144-web-meeting-audio-check/)」，PC 端的確認可參考「[PC 麥克風的導入前確認](/sns-affiliate-loop/zh-tw/2026/12/11/pc-microphone-checklist/)」。

延伸閱讀：「[掃描器讀不到時 — 依電源・連接・應用程式的順序確認](/sns-affiliate-loop/zh-tw/2026/12/15/scanner-wont-scan/)」、「[滑鼠斷斷續續・游標亂跳時 — 從連接與設定依序確認](/sns-affiliate-loop/zh-tw/2026/12/15/mouse-disconnects/)」、「[耳機只有單邊聽得到時 — 從插頭插入與左右平衡開始確認](/sns-affiliate-loop/zh-tw/2026/12/15/headset-one-ear/)」、「觸控板手勢無效時 — 從設定的開・關到驅動程式依序確認」、「[聲音輸出裝置自行切換時 — 從預設裝置與應用程式端的選擇確認](/sns-affiliate-loop/zh-tw/2026/12/15/audio-output-device-switch/)」、「PC 開機慢時 — 從啟動應用程式到清潔開機依序確認」

## 參考資料

- Google Meet 說明「Fix audio issues in Google Meet」: [頁面](https://support.google.com/meet/answer/10620276) (確認日期: 2026-12-15)
- Google Chrome 說明「Use your camera and microphone in Chrome」: [頁面](https://support.google.com/chrome/answer/2693767) (確認日期: 2026-12-15)
- Microsoft 支援「Windows camera, microphone, and privacy」: [頁面](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (確認日期: 2026-12-15)
- Microsoft 支援「Fix sound or audio problems in Windows」: [頁面](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (確認日期: 2026-12-15)

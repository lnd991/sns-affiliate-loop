---
layout: post
title: "耳機麥克風連線中斷時的切分問題"
description: "耳機麥克風連線中斷時，依記錄中斷方式、各連線方式的確認、藍牙的省電與干擾、會議應用程式端的設定，依序收斂原因的步驟整理。"
category: device
translation_key: headset-connection-drops
lang: zh-TW
permalink: /zh-tw/2026/12/15/headset-connection-drops/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52009.svg
sponsor_unit: "dxaffiliate: true"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

會議進行中聲音消失。只有麥克風斷線。從睡眠恢復後每次都斷線。同樣是「連線中斷」，有線還是藍牙、聲音還是麥克風，要看的地方就不同。換新之前，以中斷的方式與連線方式為線索收斂原因的步驟在此整理。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="記錄中斷方式，確認連線方式，依省電與驅動程式、干擾與距離、其他裝置的確認的順序切分問題">
<defs><marker id="arr-headset-connection-drops" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 記錄中斷方式</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-headset-connection-drops)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 連線方式</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-headset-connection-drops)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 省電・干擾</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-headset-connection-drops)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 用其他裝置確認</text>
</svg>
<figcaption>先記錄，再依連線方式確認，最後分開是耳機麥克風還是 PC。</figcaption>
</figure>

## 先記錄中斷的方式

要記錄的是：斷線的時刻與恢復前的時間、會不會自己恢復、只在睡眠恢復後、還是只在用會議應用程式時、只有聲音還是只有麥克風。藍牙耳機麥克風會在沒有操作時休眠，恢復有時要花幾秒，先確認這種程度的中斷是否在規格範圍內，就能避免不必要的設定變更。

## 依連線方式分開要看的地方

| 連線方式 | 常見的中斷方式 | 最先看的地方 |
| --- | --- | --- |
| USB・USB-C | 移動線材就斷 | 線材、連接埠、集線器 |
| 3.5mm | 插頭角度一變單邊就斷 | 插入深度、延長線 |
| 藍牙 | 離遠就斷、睡眠後斷 | 省電、驅動程式、干擾 |

USB 連接就拔掉集線器，直接接到 PC 本體的其他連接埠。Microsoft 的聲音問題說明中，用其他 USB 連接埠試耳機也在步驟之內。3.5mm 就插到底，也拔掉延長線與轉接頭比較。藍牙的基本做法是先刪除裝置再重新加入。

## 確認藍牙的斷線

Microsoft 把省電設定、舊驅動程式、暫時性的故障列為藍牙斷線的原因。

1. 確認耳機麥克風的剩餘電量，以及 PC 的藍牙是否開啟
2. 先把省電功能（Energy Saver）關閉一次
3. 在裝置管理員對藍牙裝置按右鍵，在「電源管理」索引標籤取消勾選「允許電腦關閉這個裝置以節省電源」
4. 開啟 `services.msc`，重新啟動「藍牙支援服務」
5. 更新藍牙驅動程式

耳機麥克風若仍與別的 PC 或智慧型手機保持連線，連線有時會移到那一邊。先在沒在用的裝置上解除登錄再試。

## 重新檢視 USB 連接埠與干擾

Microsoft 說明，插在 USB 3.0 連接埠上未遮蔽的 USB 裝置，有時會與藍牙電波干擾。改變 USB 藍牙轉接器的連接埠位置，也不要讓桌子或金屬隔在耳機麥克風之間。

## 只在會議中斷線時也看看應用程式端

OS 上連線仍在，卻只在會議中掉線時，就懷疑應用程式端。在會議應用程式的設定中，確認喇叭與麥克風是否選了同一副耳機麥克風、有沒有選到別的輸出。藍牙耳機麥克風中，有些機型一用麥克風就切到通話用的模式，音質與延遲會改變。當清單中出現「耳機麥克風」與「耳機」兩個項目時就是這個差別。會議前的測試功能確認也有效。

## 修不好就切分問題

- 用別的耳機麥克風接同一台 PC → 不斷線就是耳機麥克風端
- 用同一副耳機麥克風接別的 PC → 不斷線就是 PC 端
- 比較經過集線器與直連 → 有差就是集線器

哪台 PC 都會斷線就懷疑耳機麥克風本體，向製造商諮詢。同一台 PC 上其他藍牙裝置也會斷線，就是轉接器或驅動程式端。無法辨識時可參考[耳機麥克風無法辨識時的確認順序](/sns-affiliate-loop/zh-tw/2026/12/15/headset-not-detected/)，聲音延遲時可參考「[藍牙耳機聲音延遲時](/sns-affiliate-loop/zh-tw/2026/12/15/bluetooth-audio-delay/)」，裝置的選擇也可參考「[居家工作的耳機麥克風選擇](/sns-affiliate-loop/zh-tw/2026/12/09/iteration-098-home-office-headset/)」。

## 總結

- 先記錄中斷方式再確認
- 依連線方式分開要看的地方
- 依省電、驅動程式、干擾、應用程式設定的順序確認
- 用別的耳機麥克風・別的 PC・有無集線器切分問題

延伸閱讀：「麥克風連線中斷時的切分問題」、「滑鼠連線中斷時的切分問題 — 從中斷方式與連線方式收斂原因」、「鍵盤連線中斷時的切分問題 — 依有線・無線・省電的順序確認」

## 參考資料

- Microsoft 支援「Bluetooth keeps disconnecting in Windows」: [頁面](https://support.microsoft.com/en-us/windows/hardware/bluetooth/bluetooth-keeps-disconnecting-in-windows) (確認日期: 2026-12-15)
- Microsoft 支援「Fix Bluetooth problems in Windows」: [頁面](https://support.microsoft.com/en-us/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows) (確認日期: 2026-12-15)
- Microsoft 支援「Fix sound or audio problems in Windows」: [頁面](https://support.microsoft.com/en-us/windows/hardware/audio/fix-sound-or-audio-problems-in-windows) (確認日期: 2026-12-15)

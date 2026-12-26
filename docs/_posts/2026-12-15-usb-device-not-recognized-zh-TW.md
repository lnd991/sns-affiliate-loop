---
layout: post
title: "USB 設備無法辨識時 — 從連接埠與線材依序切分"
description: "USB 設備無法辨識時，整理依更換連接埠與拔下集線器的確認、線材的更換、裝置管理員的狀態確認、用其他 PC 切分的順序的步驟。"
category: device
translation_key: usb-device-not-recognized
lang: zh-TW
permalink: /zh-tw/2026/12/15/usb-device-not-recognized/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56024.svg
sponsor_unit: "dxaffiliate: true"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

USB 設備插入卻沒有反應時，不一定是設備的故障，原因多半在連接埠、線材或集線器。先從更換其他連接埠等負擔少的切分嘗試。用裝置管理員查看狀態，就會容易縮小原因。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="USB 設備無法辨識時，依其他連接埠與直連、更換線材、裝置管理員、其他 PC 確認的順序查看">
<defs><marker id="arr52007" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 其他埠・直連</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 更換線材</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 確認裝置</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 其他 PC 確認</text>
</svg>
<figcaption>經由集線器變得不穩定的設備並不少。先以直連嘗試一次。</figcaption>
</figure>

## 更換其他連接埠直連看看

使用 USB 集線器時拔下集線器，直接連 PC 本體的連接埠。也換成前面板連接埠以外的背面連接埠等其他連接埠。確認設備的電源是否開著、有開關的機型是否開著。Microsoft 的 USB-C 支援也說明了用其他連接埠或線材確認。重插時，也看連接器的方向與髒污的堵塞。

## 更換線材試試

只能充電的線材無法資料通訊，會成為設備無法辨識的原因。換成支援資料傳輸的線材嘗試。線材太長或中途斷線時，也用較短的其他線材比較。USB-C 線材的傳輸速度或影像輸出的對應因產品而異，用設備附屬的線材嘗試最可靠。換線材就修好時，就不是設備本體的故障。

## 用裝置管理員查看狀態

打開裝置管理員，看是否顯示設備名稱、有沒有警告標記或不明裝置。Microsoft 的「Error codes in Device Manager in Windows」按錯誤碼整理了可能的原因與對應。不在清單時，PC 重新啟動後重插。驅動程式的更新，從廠商的官方頁面進行較安全。

## 從症狀切分

| 症狀 | 懷疑的地方 | 確認的事 |
| --- | --- | --- |
| 只有經由集線器無法辨識 | 集線器・電源供給 | 拔下集線器直連 |
| 會充電但看不到資料 | 線材 | 換成支援資料傳輸的線材 |
| 出現警告標記 | 驅動程式・錯誤碼 | 用裝置管理員確認代碼 |
| 哪台 PC 都無法辨識 | 設備本體 | 考慮連接器的破損或故障 |

## 用其他 PC 嘗試之後判斷

同一設備連到其他 PC 看是否能辨識，就能分開 PC 側還是設備側。相反，把其他 USB 設備接到現在的 PC 嘗試也有效。哪台 PC 都無法辨識時，考慮線材或連接器的破損、設備的故障。向廠商支援傳達嘗試過的步驟與錯誤的顯示並諮詢。需要保存資料的設備，不要硬拆解，諮詢處理。

## 總結

- 拔下集線器，直連 PC 本體的其他連接埠
- 換成支援資料傳輸的線材嘗試
- 用裝置管理員確認警告標記與錯誤碼
- 其他 PC 也無法辨識時考慮設備側的故障，詢問廠商

PC 週邊的保養可參考「[居家工作 PC 的保養](/sns-affiliate-loop/zh-tw/2026/12/09/home-office-pc-maintenance/)」，中古 PC 的看法可參考「[中古 PC 與 Windows 11](/sns-affiliate-loop/zh-tw/2026/12/09/iteration-066-used-pc-windows11/)」。

延伸閱讀：「經由 USB 集線器設備斷線時的確認 — 拔下集線器直連的切分」、「[手機充電緩慢時的確認 — 從線材・充電器與溫度依序切分](/sns-affiliate-loop/zh-tw/2026/12/15/smartphone-charging-slow/)」

## 參考資料

- Microsoft 支援「Fix USB-C problems in Windows」: [頁面](https://support.microsoft.com/en-us/windows/hardware/usb/fix-usb-c-problems-in-windows) (確認日期: 2026-12-15)
- Microsoft 支援「Error codes in Device Manager in Windows」: [頁面](https://support.microsoft.com/en-us/windows/hardware/drivers/error-codes-in-device-manager-in-windows) (確認日期: 2026-12-15)

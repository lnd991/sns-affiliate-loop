---
layout: post
title: "只有晚上 Wi-Fi 變慢時 — 在相同條件下確認的順序"
description: "只有晚上感覺 Wi-Fi 變慢時，整理依時段與地點、裝置的連接目標、會擁塞的使用方式、與有線的比較、路由器的重新啟動的順序切分的手續。"
category: network
translation_key: wifi-slow-at-night
lang: zh-TW
permalink: /zh-tw/2026/12/15/wifi-slow-at-night/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54021.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

白天沒問題，一到晚上 Wi-Fi 就變重的情況可能發生。可能是家人使用重疊的時段、裝置移到了遠的房間、背景正在執行同步或更新等原因。與其憑印象猜測，不如在相同條件下比較著確認。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="只有晚上變慢時，依時段與地點、裝置的連接目標、會擁塞的使用方式、與有線的比較的順序確認">
<defs><marker id="arr54021" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 時段與地點</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54021)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 裝置的連接目標</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54021)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 擁塞的使用方式</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54021)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 以有線比較</text>
</svg>
<figcaption>把晚上使用的條件對齊後比較，就容易分辨是時段的問題，還是地點或裝置的問題。</figcaption>
</figure>

## 對齊時段與地點後比較

首先，把白天與晚上使用的地點與裝置對齊。若存在「晚上只在臥室用、白天在路由器附近用」之類的差異，就無法分辨是時段的緣故還是地點的緣故。用同一台裝置，盡量在同一個地方，白天與晚上都試一次。也確認別的裝置是否也慢，還是只有特定裝置慢。

## 看裝置連接的 SSID

依裝置而定，當 2.4GHz 與 5GHz 的 SSID 分開時，可能自動連到了較遠那一方的 SSID。確認晚上使用的房間裡連接的 SSID 名，再看在路由器附近是否也是同一個 SSID。Microsoft 的指引也建議確認連接中的 Wi-Fi 網路，必要時靠近路由器重新連接。

## 試著停掉晚上重疊的使用方式

家人同時看影片或下載遊戲的時段，線路的使用本身就會重疊。往雲端同步照片或影片、作業系統或應用程式的更新，也可能在晚上執行。先暫停同步與更新後試試同樣的作業，看是否改善。依序停用的話，就容易分辨是哪一項造成了影響。

## 以有線比較

可能的話，把同一台裝置用有線 LAN 連接，試試同樣的頁面或作業。有線也在晚上變重時，懷疑的不是 Wi-Fi 而是線路側或時段的擁塞。只有 Wi-Fi 慢時，重新檢視路由器的設置位置、與周圍電子設備的位置關係、裝置與路由器的距離。Apple 的路由器設定建議事項也促請重新檢視設置位置與設定。

## 從症狀切分

| 症狀 | 可疑的地方 | 要確認的 |
| --- | --- | --- |
| 只有晚上，哪台裝置都慢 | 線路的擁塞 | 停掉使用方式後重新確認 |
| 只有特定裝置慢 | 裝置的連接 | SSID、重新連接、重新啟動 |
| 只有遠的房間慢 | 設置位置與距離 | 路由器的位置、SSID 的切換 |
| 有線也慢 | 線路側 | 變更時段後比較 |

到這裡仍未改善時，重新啟動路由器後在相同條件下再試。即使重新啟動後暫時恢復卻反覆發生時，向廠商支援確認各型號的指引。

## 總結

- 對齊白天與晚上的地點與裝置後比較
- 看連接的 SSID 與遠房間的連接狀態
- 停掉晚上重疊的同步・更新・下載後試試
- 與有線比較，切分是 Wi-Fi 側還是線路側

線路本身的確認可參考「[居家網路線路的選擇方式](/sns-affiliate-loop/zh-tw/2026/12/09/home-internet-line/)」，電波難以到達可參考[Mesh Wi-Fi 的選購前確認](/sns-affiliate-loop/zh-tw/2026/12/11/mesh-wifi-checklist/)，反覆斷線的症狀可參考[路由器反覆重新連接時](/sns-affiliate-loop/zh-tw/2026/12/15/router-reconnects/)。

## 參考資料

- Microsoft Support「Why is my Internet connection so slow?」: [頁面](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/why-is-my-internet-connection-so-slow) (確認日期: 2026-12-15)
- Microsoft Support「Fix Wi-Fi connection issues in Windows」: [頁面](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (確認日期: 2026-12-15)
- Apple Support「Recommended settings for Wi-Fi routers and access points」: [頁面](https://support.apple.com/en-us/102766) (確認日期: 2026-12-15)

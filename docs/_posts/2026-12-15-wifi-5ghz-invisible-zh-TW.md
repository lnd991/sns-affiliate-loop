---
layout: post
title: "看不見 5GHz 的 SSID 時 — 同時確認裝置與路由器"
description: "整理 5GHz 的 SSID 不出現在裝置清單時，依裝置的支援、SSID 的名稱與設定、路由器側的無線設定、距離與重新啟動的順序確認的手續。"
category: network
translation_key: wifi-5ghz-invisible
lang: zh-TW
permalink: /zh-tw/2026/12/15/wifi-5ghz-invisible/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54022.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

明明看得見 2.4GHz 的 SSID，卻只有 5GHz 的 SSID 不出現在清單裡。可能的原因有：裝置側不支援 5GHz、路由器側停用了 5GHz 的 SSID、命名方式難以區分等。從裝置與路由器兩側依序確認。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="看不見 5GHz 的 SSID 時，依裝置的支援、SSID 的顯示、路由器的無線設定、距離與重新啟動的順序確認">
<defs><marker id="arr54022" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 裝置的支援</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54022)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. SSID 的顯示</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54022)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 路由器的設定</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54022)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 距離與重新啟動</text>
</svg>
<figcaption>先分清看不見是裝置側還是路由器側，就不容易改錯設定的地方。</figcaption>
</figure>

## 確認裝置是否支援 5GHz

首先確認該裝置本身是否支援 5GHz 的 Wi-Fi。舊裝置與一部分設備可能只有 2.4GHz。也用別的新裝置試試能否看到 5GHz 的 SSID。別的裝置也看不見時，就懷疑路由器側。在裝置的使用說明書或廠商的產品頁面上，可以確認支援的無線種類。

## 確認看得見的 SSID 的名稱

看清單裡出現的 SSID 在 2.4GHz 與 5GHz 上是不是同名。同名時，裝置會自動切換連接目標，所以 5GHz 的 SSID 不會單獨顯示。在路由器的設定畫面裡，確認是分別命名了 2.4GHz 用與 5GHz 用的名稱，還是設定為合併成一個 SSID。Apple 的建議設定裡也介紹了按頻段分開命名的配置。

## 看路由器側的無線設定

在路由器的管理介面裡，確認 5GHz 的無線是否啟用、SSID 的廣播是否開啟。也看看是否處於只有訪客用 Wi-Fi 或子機功能等其他 SSID 被啟用的設定。剛改完設定時，生效可能需要時間。韌體舊時，依照廠商的指引更新。

## 拉近距離重新確認

把裝置移到路由器附近，重新整理清單。從遠的房間難以找到、近處卻看得見時，就成為考慮設置位置或中繼的對象。重新整理清單時，切換 Wi-Fi 的開與關、重新啟動裝置後再看一次。Microsoft 的指引裡也給出了重新整理網路清單與靠近路由器嘗試的步驟。

## 從症狀切分

| 症狀 | 可疑的地方 | 要確認的 |
| --- | --- | --- |
| 別的裝置看得見 | 裝置的支援 | 裝置的規格與 Wi-Fi 設定 |
| 近處看得見 | 設置位置與距離 | 障礙物與放置地點 |
| 哪個裝置都看不見 | 路由器的設定 | 5GHz 無線的啟用・停用 |
| 同名只顯示一個 | SSID 的合併設定 | 按頻段分開命名 |

改了 SSID 名或密碼時，在已連接的裝置上先刪除該網路再加入一次。修不好時，逐個型號向廠商支援確認指引。

## 總結

- 比較裝置是否支援 5GHz、別的裝置是否看得見
- 看 2.4GHz 和 5GHz 是否用了相同的 SSID 名
- 在路由器側確認 5GHz 的無線是否啟用
- 拉近後重新整理清單，必要時重新啟動

整體設定的重新檢視可參考[重新檢視路由器的設定](/sns-affiliate-loop/zh-tw/2026/12/15/router-settings-review/)，訊號難以到達可參考[Mesh Wi-Fi 的選購前確認](/sns-affiliate-loop/zh-tw/2026/12/11/mesh-wifi-checklist/)，居家 Wi-Fi 的安全設定可參考「[居家 Wi-Fi 的安全](/sns-affiliate-loop/zh-tw/2026/12/09/home-wifi-security/)」。

## 參考資料

- Microsoft Support「Fix Wi-Fi connection issues in Windows」: [頁面](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (確認日期: 2026-12-15)
- Apple Support「Recommended settings for Wi-Fi routers and access points」: [頁面](https://support.apple.com/en-us/102766) (確認日期: 2026-12-15)
- 巴法絡（BUFFALO）「常見問題」: [頁面](https://www.buffalo.jp/support/faq/) (確認日期: 2026-12-15)

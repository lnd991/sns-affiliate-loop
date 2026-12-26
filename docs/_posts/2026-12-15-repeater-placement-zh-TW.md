---
layout: post
title: "決定中繼器的放置位置 — 依序確認與主機的距離・高度・障礙物"
description: "決定中繼器的放置位置時，以廠商的說明為基礎，依序整理與主機的距離、高度與朝向、障礙物、變更後的比較方式。"
category: network
translation_key: repeater-placement
lang: zh-TW
permalink: /zh-tw/2026/12/15/repeater-placement/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52256.svg
sponsor_unit: "flets728affiliate: true"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

中繼器（repeater）是把主機的電波重新送出的設備。放置位置錯了就沒有效果。以廠商的說明為基礎，整理決定的順序。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 190" width="100%" role="img" aria-label="中繼器放在主機與使用的房間之間、主機電波可到達的範圍">
<defs><marker id="arr-repeater-placement" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<ellipse cx="120" cy="85" rx="230" ry="60" fill="none" stroke="#6366f1" stroke-width="1.5" stroke-dasharray="6 6"/>
<text x="120" y="14" text-anchor="middle" fill="#6366f1" font-size="13">主機電波可到達的範圍</text>
<rect x="35" y="57" width="140" height="56" rx="10" fill="#312e81"/>
<text x="105" y="91" text-anchor="middle" fill="#ffffff" font-size="16">主機</text>
<rect x="330" y="57" width="140" height="56" rx="10" fill="#312e81"/>
<text x="400" y="91" text-anchor="middle" fill="#ffffff" font-size="16">中繼器</text>
<rect x="625" y="57" width="140" height="56" rx="10" fill="#312e81"/>
<text x="695" y="91" text-anchor="middle" fill="#ffffff" font-size="16">使用的房間</text>
<path d="M180 85H320" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-placement)"/>
<path d="M475 85H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-placement)"/>
<text x="250" y="168" text-anchor="middle" fill="#4b5563" font-size="13">大約在主機與使用房間的中間</text>
<text x="545" y="168" text-anchor="middle" fill="#4b5563" font-size="13">太近或太遠效果都會變差</text>
</svg>
<figcaption>中繼器放在主機電波可到達範圍之中、主機與使用房間的中間地點。</figcaption>
</figure>

## 中繼器放在「主機與使用的房間之間」

TP-Link 說明，中繼器放在路由器與使用的裝置的中間地點較好。但必須在主機電波可到達的範圍內。緊鄰主機意義不大，在電波到達不了的房間深處則連不上。先決定想使用的房間與主機，尋找兩者之間。候補地點用手機等連上主機的 SSID，確認能否打開網頁。能打開就是在主機的範圍內。TP-Link 舉出，在幾乎沒有障礙物且主機電波良好的情況下的概略值：外接天線的中繼器約 12m、內建天線約 10m 的距離。數值僅作概略使用，以實際的連線狀態判斷。到達不了地方的切分在「[Wi-Fi 死角產生時的對策](/sns-affiliate-loop/zh-tw/2026/12/15/wifi-dead-zone/)」中介紹。

## 對齊高度與朝向

Buffalo 說明，Wi-Fi 的電波以路由器為中心呈球狀擴散，所以放在家的中心較好。中繼器也避開地板與角落，放在視線通透的高度。TP-Link 舉出：放在與主機差不多高度的層架上、天線垂直立起、正面朝向主機。層架避免金屬製。電波視線越好越容易到達，所以也避開家具的陰影與電視後方。

## 避開吸收電波與反射電波的東西

TP-Link 說明，避開鏡子、大型金屬、牆壁、櫥櫃，遠離微波爐、無線電話、電冰箱等。水槽旁也要避開。微波爐有時只在使用中干擾，症狀依時段變化時，懷疑附近的設備。無法避開障礙物時，也有把中繼器設為 AP 模式用 LAN 線連接的方法（TP-Link）。

## 改變放置位置後，用同樣條件比較

一次改變多個條件，就不知道什麼有效。把位置、高度、朝向一項一項改變，用同樣的裝置・場所・時段比較。記下變更前後的位置與數值，要恢復原狀時也不會困擾。使用延長線插座會更容易調整（TP-Link）。分開主機與中繼器的 SSID，容易確認連著哪一方（TP-Link）。設定的重新檢視也可參考[重新檢視中繼器的設定 — 依序確認連接狀態・SSID・併用的注意](/sns-affiliate-loop/zh-tw/2026/12/15/repeater-settings-review/)。

## 即使如此仍未改善的情況

- 中繼器附近也慢: 離主機遠、有障礙物
- 使用的房間沒有改善: 中繼器太遠、朝向不同
- 偶爾斷線: 微波爐等干擾、低的位置

範圍沒有擴大時，也重新檢視設備的組合。TP-Link 說明，裝置不一定會自動切換到附近的存取點，必要時需更換為支援 Mesh 的設備。要 Mesh 化的話，用「[Mesh Wi-Fi 導入前確認](/sns-affiliate-loop/zh-tw/2026/12/11/mesh-wifi-checklist/)」確認台數與放置位置。

## 總結

- 放在主機與使用的房間之間、主機電波可到達的範圍內
- 避開地板與角落，與主機同高且正面朝向主機
- 避開金屬・水・微波爐，條件一項一項改變比較

## 參考資料

- TP-Link「尋找中繼器最適設置位置的方法」: [頁面](https://www.tp-link.com/jp/support/faq/3103/) (確認日期: 2026-12-15)
- TP-Link「設置中繼器卻無法如預期擴展範圍時」: [頁面](https://www.tp-link.com/jp/support/faq/3052/) (確認日期: 2026-12-15)
- Buffalo「Wi-Fi 電波的傳播方式」: [頁面](https://www.buffalo.jp/topics/select/detail/wifi-radiowave.html) (確認日期: 2026-12-15)

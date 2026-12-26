---
layout: post
title: "確認是否為中繼器的故障 — 依序切分主機・中繼器・線路"
description: "Wi-Fi 中繼器不調時，整理依序切分連接對象的確認、擺放位置、中繼器的設定、主機或線路側故障的步驟。"
category: network
translation_key: repeater-outage-check
lang: zh-TW
permalink: /zh-tw/2026/12/15/repeater-outage-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52223.svg
sponsor_unit: "flets728affiliate: true"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

為了延伸家中的 Wi-Fi 而設置的中繼器不調時，容易連主機與線路一起懷疑。但中繼器只是夾在「主機與裝置之間」的 1 hop。切分時，依是否連著中繼器、是否收得到主機的電波、是否為線路側的順序進行，是捷徑。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="確認中繼器的故障時，依確認連接對象、記錄症狀、擺放位置、設定與主機、線路與諮詢的順序進行">
<defs><marker id="arr-repeater-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 確認連接對象</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. 記錄症狀</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. 擺放位置</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 設定・主機</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 線路・諮詢</text>
</svg>
<figcaption>中繼器是插入中間的設備，所以要依序確認裝置側與主機側雙方。</figcaption>
</figure>

## 先確認「是否連著中繼器」

確認裝置正在顯示的 SSID。主機與中繼器是同一個 SSID 時，無法分辨連著哪一方。TP-Link 的設定步驟也為了確實區別主機與中繼器，建議改寫中繼器側的 SSID。分開 SSID，就能分別思考「連得上中繼器但無法通訊」「中繼器的 SSID 本身看不見」。

## 記錄症狀，切分懷疑的地方

用一句話記下「從何時開始、哪台裝置、什麼做不到」。同樣是「連不上」，懷疑的地方依症狀而不同。

| 症狀 | 先懷疑的地方 | 確認方式 |
| --- | --- | --- |
| 中繼器的 SSID 沒有出現 | 中繼器的電源・故障 | 電源、燈號、管理介面 |
| 連得上中繼器但慢・斷線 | 擺放位置・電波的接收方式 | 與主機的距離、障礙物、頻寬 |
| 只有經由中繼器無法通訊 | 中繼器的設定・與主機的相容性 | 管理介面、主機的 DHCP 或 MAC 過濾 |
| 直接連主機也不行 | 主機・線路 | 用有線嘗試、查看故障資訊 |
| 只有特定裝置不行 | 裝置側 | 用其他裝置比較是否相同 |

## 確認擺放位置與電波的接收方式

中繼器接收主機的電波再送出。離主機太遠，接收的電波微弱，即使中繼品質也不會提升。放在主機與電波到達不了的地方的中間附近，遠離障礙物與微波爐等干擾源。改變位置後，在同樣場所・同樣裝置做同樣的確認並比較結果，避免一次改變多個條件。頻繁斷線時，也可參考「Wi-Fi 時常中斷時的切分」。

## 查看中繼器的管理介面與設定

在中繼器的管理介面確認與主機的連接狀態、SSID、安全方式、韌體版本。初始設定一般是先連上中繼器的 SSID，再打開管理介面，掃描主機的 SSID 並輸入密碼的流程（TP-Link 的步驟）。同公司提醒，主機側啟用 MAC 位址過濾、DHCP 伺服器停用、隱藏 SSID 啟用時，中繼器有時無法連上主機。改變設定後一項一項嘗試。

## 排除主機・線路側的可能性

在中繼器附近直接連上主機的 SSID，嘗試能否打開同一個網站。直接連主機可用、只有經由中繼器不行，是中繼器側；兩者都不行，是主機或線路側。有線 LAN 也出現同樣症狀時，中繼器更外側的可能性高。在同一時段確認線路業者（NTT東日本等）的故障資訊。裝置即使顯示「已連接」，也可能因 DHCP 收不到位址而無法通訊，在租約到期之前可能繼續使用舊位址（RFC 2131）。切分的整體樣貌整理在「確認是否為 Wi-Fi 的故障」，主機側整理在[確認是否為路由器的故障 — 依序切分線路・路由器・裝置](/sns-affiliate-loop/zh-tw/2026/12/15/router-outage-check/)。

## 總結

- 最初用 SSID 確認「是否連著中繼器」，主機與中繼器的 SSID 分開
- 記錄症狀，改變擺放位置後用同樣條件比較，一項一項嘗試
- 依直接連主機・有線・故障資訊的順序，逐漸排除外側的可能性
- 修不好時，附上型號、韌體版本、發生時刻、嘗試過的步驟諮詢

延伸閱讀：「[決定中繼器的放置位置 — 依序確認與主機的距離・高度・障礙物](/sns-affiliate-loop/zh-tw/2026/12/15/repeater-placement/)」

## 參考資料

- TP-Link「關於中繼器的初始設定（網頁瀏覽器）」: [頁面](https://www.tp-link.com/jp/support/faq/1577/) (確認日期: 2026-12-15)
- TP-Link「關於無線 LAN 中繼器的初始設定步驟」: [頁面](https://www.tp-link.com/jp/support/faq/1699/) (確認日期: 2026-12-15)
- NTT東日本「關於故障・障礙・災害」: [頁面](https://www.ntt-east.co.jp/info/trouble.html) (確認日期: 2026-12-15)
- RFC 2131「Dynamic Host Configuration Protocol」: [頁面](https://www.rfc-editor.org/rfc/rfc2131) (確認日期: 2026-12-15)

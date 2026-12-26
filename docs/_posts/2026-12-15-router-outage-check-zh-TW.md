---
layout: post
title: "確認是否為路由器的故障 — 依序切分線路・路由器・裝置"
description: "連不上網路時，整理依序切分線路業者的故障、路由器的不調、裝置側問題的確認步驟。"
category: network
translation_key: router-outage-check
lang: zh-TW
permalink: /zh-tw/2026/12/15/router-outage-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52076.svg
sponsor_unit: "flets728affiliate: true"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

網路突然連不上時，最先想懷疑路由器。但若是線路業者的故障，重新啟動或更換路由器都不會改變。相反，若原因是路由器，等故障資訊也不會復原。先把「線路側還是裝置側」分開確認。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="確認路由器的故障時，依記錄症狀、燈號與管理介面、線路側的故障資訊、直連的比較、重新啟動與諮詢的順序進行">
<defs><marker id="arr-router-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 記錄症狀</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. 燈號・畫面</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. 線路的故障資訊</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 直連與比較</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 重新啟動・諮詢</text>
</svg>
<figcaption>先排除線路側的可能性，再懷疑路由器與裝置，可減少繞遠路。</figcaption>
</figure>

## 先用一句話記錄症狀

切分之前記下「從何時開始、哪台裝置、什麼做不到」。打不開網頁、只有特定應用程式、還是 Wi-Fi 連著，懷疑的地方會不同。其他裝置也相同時影響範圍廣，只有 1 台時裝置側可能性高。時刻也留下。

## 用燈號與管理介面查看狀態

本體燈號一般分為電源、線路側、LAN、Wi-Fi 等。顏色與點亮・閃爍的意義因機型而異，不要只憑外觀判定故障，與說明書對照。管理介面確認線路側的連接狀態、IP 位址的取得狀況、韌體版本。解讀方式在「確認路由器燈號意義的文章」中詳述。

## 查看線路業者・網路供應商的故障資訊

NTT東日本在官方網站公開有關通訊服務故障・障礙・災害的通知。請在同一時段確認簽約的線路業者與網路供應商的故障資訊。若是地區整體的故障或維護中，動路由器也不會解決。停電或施工的影響也一併查看。

| 症狀 | 先懷疑的地方 | 確認方式 |
| --- | --- | --- |
| 所有裝置都連不上 | 線路側・路由器 | 故障資訊、燈號、重新啟動 |
| 只有 1 台連不上 | 裝置側 | 用其他裝置嘗試、裝置的 Wi-Fi 設定 |
| 看得到 Wi-Fi 但無法通訊 | 路由器〜線路 | 管理介面的連接狀態 |
| 只有速度出不來 | 線路・電波・裝置 | 與直連的比較、統一測定條件 |

## 與直連比較縮小範圍

可能的話，把 PC 不連路由器而直接連線路終端裝置（ONU・數據機），與經由路由器比較同一網站。TP-Link 也說明了在經由路由器與不經由路由器的情況下比較同樣條件下載的方法。直連會改善是路由器側，不行則線路側或 PC 側還在。無線的話也看與有線的差異。速度也可參考「路由器速度出不來時要確認的事」。

## 一項一項確認重新啟動與配線

重新啟動的基本是，關閉線路終端裝置與路由器的電源，稍等之後依線路終端裝置、路由器的順序重新打開。線材注意不要弄錯線路側與 LAN 側的插入位置。TP-Link 也說明重新啟動有時會改變速度。不要重複多次，每次確認結果。重新啟動後無法取得 IP 位址時，可能是 DHCP 沒有回應。DHCP 是在一定期間出借位址的機制，沒有回應時裝置可能繼續使用舊位址直到到期（RFC 2131）。

## 即使如此修不好時的諮詢對象

沒有線路側的故障、直連也沒有改善、多台裝置出現相同症狀時，向網路供應商或線路業者諮詢。直連可用、只有經由路由器不調時，廠商支援較合適。聯絡前整理型號、韌體版本、發生時刻、燈號狀態、嘗試過的步驟，說明會簡短。斷線或重新啟動頻繁時，也請確認[Wi-Fi 頻繁重新連接時的切分步驟](/sns-affiliate-loop/zh-tw/2026/12/15/router-reconnects/)。

## 總結

- 最初切分「線路側・路由器・裝置」的哪一邊，記錄症狀與時刻
- 燈號的意義因機型而異，用說明書與管理介面確認
- 看過業者的故障資訊後，用與直連的比較縮小原因位置
- 重新啟動每次確認結果，修不好時附上型號與經過諮詢

延伸閱讀：「確認是否為有線 LAN 的故障 — 依序切分線材・連接埠・線路」、「確認是否為光纖線路的故障 — 用 ONU 的燈號與施工・故障資訊切分」、「確認是否為 VPN 的故障 — 切分的順序與要記錄的項目」、「[確認是否為中繼器的故障 — 依序切分主機・中繼器・線路](/sns-affiliate-loop/zh-tw/2026/12/15/repeater-outage-check/)」、「確認是否為 ONU 的故障 — 依序點檢電源・燈號・線材」、「確認是否為 Mesh Wi-Fi 設備的故障 — 分開子機離線與線路停止的步驟」

## 參考資料

- NTT東日本「關於故障・障礙・災害」: [頁面](https://www.ntt-east.co.jp/info/trouble.html) (確認日期: 2026-12-15)
- TP-Link「關於路由器的速度」: [頁面](https://www.tp-link.com/jp/support/faq/690/) (確認日期: 2026-12-15)
- RFC 2131「Dynamic Host Configuration Protocol」: [頁面](https://www.rfc-editor.org/rfc/rfc2131) (確認日期: 2026-12-15)

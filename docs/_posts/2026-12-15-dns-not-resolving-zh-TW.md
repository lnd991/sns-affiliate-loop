---
layout: post
title: "無法進行名稱解析時的排查 — 從 DNS 開始依序確認"
description: "整理無法進行名稱解析時，依能否以 IP 位址連線、DNS 快取、DNS 伺服器設定、路由器端的順序排查的步驟。"
category: network
translation_key: dns-not-resolving
lang: zh-TW
permalink: /zh-tw/2026/12/15/dns-not-resolving/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52012.svg
sponsor_unit: "flets728affiliate: true"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

有時會出現「找不到伺服器」的訊息，但 Wi-Fi 本身卻是連著的。這時要懷疑的是負責名稱解析的 DNS。用能否以 IP 位址連線來排查，就能看出原因所在。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="無法名稱解析時，依 IP 連線確認、快取、DNS 設定、路由器端的順序確認">
<defs><marker id="arr52012" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 以 IP 確認連線</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 快取</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. DNS 設定</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 路由器端</text>
</svg>
<figcaption>名稱打不開時，用數字能否直接開啟，可判斷是否為 DNS 的問題。</figcaption>
</figure>

## 確認能否以 IP 位址連線

首先，看不是名稱而是 IP 位址的數字能否傳達到對方。在 Windows 用命令提示字元執行 `ping`，確認預設閘道與 DNS 伺服器是否有回應。以 `ipconfig` 確認目前的 IP 位址與 DNS 伺服器是起點。數字連得上、名稱卻打不開時，問題不在線路或 Wi-Fi，而在名稱解析這一側。

## 清除 DNS 快取

舊的解析結果留在快取中時，在對方位址剛改變之後等情況下，名稱解析可能失敗。在 Windows 可用 `ipconfig /flushdns` 清除 DNS 用戶端快取。Microsoft Learn 的 `ipconfig` 說明中也記載了這個選項。清除後再用瀏覽器重新開啟一次。

## 用名稱查詢看看

使用 `nslookup` 可以確認 DNS 伺服器對指定名稱回傳了什麼。Microsoft Learn 的 `nslookup` 說明中解釋了向 DNS 伺服器查詢的方法。若回傳的結果是名稱查不到、逾時等，就懷疑 DNS 伺服器端的設定或回應問題。Google Public DNS 的疑難排解中，也說明了確認對 DNS 的查詢是否送達的步驟。

## 查看 DNS 伺服器設定與路由器端

IP 位址採自動取得時，DNS 伺服器通常也是由路由器發放。PC 端手動設定了 DNS 時，先暫時改回自動設定試試。所有設備都無法名稱解析時，有時靠路由器端的 DNS 設定或重新啟動路由器就能解決。改完設定之後立刻出問題時，優先把該變更改回來。

## 依症狀排查

| 症狀 | 懷疑的位置 | 確認的事項 |
| --- | --- | --- |
| 只有名稱打不開 | DNS 快取・設定 | `ipconfig /flushdns`、改回自動設定 |
| 用 IP 也傳不到 | 線路・Wi-Fi | 用 `ping` 確認閘道的回應 |
| 只有特定網站打不開 | 對方的名稱解析 | 用 `nslookup` 確認能否查到 |
| 所有設備都打不開 | 路由器端 | DNS 設定與重新啟動 |

## 總結

- 名稱打不開時，先確認以 IP 位址能否傳達
- 用 `ipconfig` 查看目前設定，快取用 `/flushdns` 清除
- 用 `nslookup` 確認 DNS 伺服器的回應
- 所有設備都發生時，確認路由器端的設定與重新啟動

線路本身的確認可參考「[居家網際網路線路的選擇方式](/sns-affiliate-loop/zh-tw/2026/12/09/home-internet-line/)」，全家網路環境可參考「[遠距工作的居家辦公網路](/sns-affiliate-loop/zh-tw/2026/12/09/iteration-139-home-office-network/)」。

延伸閱讀：無法連上 VPN 時的確認 — 依線路、登入資訊、應用程式設定、公司內部聯絡的順序排查、LAN 線路的燈號不亮時的確認 — 依插入、連接埠、線材、設定的順序查看、遠端桌面延遲的排查 — 依線路、對方 PC、顯示負荷、時段的順序查看、無法以 IPv6 連線時 — 排查線路、路由器與終端設備、[5GHz 的 SSID 看不到時 — 終端設備與路由器兩端都要確認](/sns-affiliate-loop/zh-tw/2026/12/15/wifi-5ghz-invisible/)

## 參考資料

- Microsoft Learn「ipconfig」: [頁面](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (確認日期: 2026-12-15)
- Microsoft Learn「nslookup」: [頁面](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) (確認日期: 2026-12-15)
- Google for Developers「Troubleshooting | Public DNS」: [頁面](https://developers.google.com/speed/public-dns/docs/troubleshooting) (確認日期: 2026-12-15)

---
layout: post
title: "重新檢視 DNS 設定 — 檢查居家名稱解析的項目與還原方式"
description: "整理重新檢視 DNS 設定時，記錄目前值、確認在 PC、路由器、終端設備的哪一層指定、優先查看的項目、變更後的測試與還原方式的步驟。"
category: network
translation_key: dns-settings-review
lang: zh-TW
permalink: /zh-tw/2026/12/15/dns-settings-review/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52085.svg
sponsor_unit: "flets728affiliate: true"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

換線路、換路由器、追加工作用的設備。在這些時機前後，只有 DNS 設定殘留舊值的情況時有發生。重新檢視的目的不是導入「會變快的設定」，而是掌握現在在哪裡指定了什麼，減少無法說明的覆蓋。前提是先建立變更前可還原的狀態。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="DNS 設定的重新檢視依記錄、現況確認、優先項目、逐一變更、確認與記錄的順序進行">
<defs><marker id="arr-dns-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="76" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 記錄</text>
<path d="M144 75H168" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="168" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="236" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 現況確認</text>
<path d="M304 75H328" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="328" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="396" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 優先項目</text>
<path d="M464 75H488" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="488" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="556" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 逐一變更</text>
<path d="M624 75H648" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="648" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="716" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. 確認與記錄</text>
</svg>
<figcaption>變更前先記錄，從優先度高的項目逐一進行，完成後更新記錄。</figcaption>
</figure>

## 重新檢視前先記下目前的設定

在 Windows 用命令提示字元執行 `ipconfig /all`，可一覽包含各介面卡 DNS 伺服器位址在內的設定。Microsoft Learn 的說明也記載，ipconfig 是用來顯示 TCP/IP 設定值或更新 DNS 設定的命令。也開啟路由器的管理介面與智慧型手機的 Wi-Fi 設定，同樣記下目前值。Google Public DNS 的步驟中也建議，變更前先寫下目前的伺服器位址。只要在備註中留下日期、理由、原始值這三點，出問題時就能更快判斷如何還原。

## 設定分為「PC、路由器、終端設備」三層

DNS 的指定不只一處。路由器以 DHCP 發放給全部設備的值、手動輸入 PC 的值、智慧型手機的「私人 DNS」或瀏覽器的 DoH（經由 HTTPS 的 DNS）等，有多個層。Cloudflare 的 1.1.1.1 說明中也解釋，預設使用 ISP 的 DNS 伺服器，可依終端設備或路由器選擇變更目標。PC 上殘留手動設定時，有時會優先於路由器端的值。先逐層整理「是自動還是手動」，也確認是否把同一個 DNS 位址同時填進主要與次要。Google 也說明，為了可靠性應至少設定兩個位址，且不要指定相同的值。

## 優先查看的項目

不要一次全部改掉，依下列順序確認。

- 是否殘留沒有理由的手動設定（原則上改回自動取得後觀察狀況）
- 前一家電信業者或舊路由器的位址，是否殘留在 IPv4 或 IPv6 的其中一邊
- 次要 DNS 是否未設定，或與主要 DNS 相同
- VPN、瀏覽器、終端設備的設定是否覆蓋了 DNS
- 包含家人的設備在內，是否出現相同症狀

路由器端的檢查項目在「[重新檢視路由器設定](/sns-affiliate-loop/zh-tw/2026/12/15/router-settings-review/)」的文章中說明，Wi-Fi 端的設定在「重新檢視 Wi-Fi 設定」的文章中說明。

## 依症狀決定查看的位置

DNS 的角色分為代行查詢的解析器（Resolver），與持有網域資訊的權威伺服器（RFC 1034）。只有某個網站不對，與全部名稱都查不到，兩者懷疑的位置不同。

| 症狀 | 先查看的位置 | 確認的事項 |
| --- | --- | --- |
| 所有設備都查不到名稱 | 路由器 | 上游 DNS、重新啟動 |
| 只有特定 PC | PC 的設定 | 手動 DNS、VPN、hosts |
| 只有特定網站打不開 | 終端設備・瀏覽器 | 快取、DoH、私人 DNS |
| 改完設定後立刻不正常 | 剛做的變更 | 還原為原始值 |
| 只有外出時打不開 | 終端設備 | 每個網路的個別設定 |

## 變更逐一進行，並做到確認與記錄

變更後，用 `ipconfig /flushdns` 清除 DNS 快取，再用瀏覽器重新開啟。Microsoft Learn 也說明了在 DNS 出問題時清除快取的用途。Google 的步驟中說明了分別用名稱與 IP 位址開啟的測試方法。IP 開得了、名稱開不了時，懷疑 DNS 設定。反之兩者都開不了時，先確認線路或 Wi-Fi 端。名稱解析的排查整理在[無法進行名稱解析時的排查](/sns-affiliate-loop/zh-tw/2026/12/15/dns-not-resolving/)中。使用一陣子若有問題就還原，最後重新記錄變更日期、值與理由。

## 總結

- 重新檢視不是變更，而是從記錄 PC、路由器、終端設備的目前值開始
- 手動設定沒有理由就改回自動取得，IPv4 與 IPv6 兩邊都要看
- 主要與次要設成不同位址，逐層確認覆蓋來源
- 變更逐一進行，清除快取與分別用名稱、IP 確認要成套執行
- 有問題就還原原始值，更新變更日期、值與理由

## 參考資料

- Google for Developers「Get Started | Public DNS」: [頁面](https://developers.google.com/speed/public-dns/docs/using) (確認日期: 2026-12-15)
- Cloudflare Docs「Set up | 1.1.1.1」: [頁面](https://developers.cloudflare.com/1.1.1.1/setup/) (確認日期: 2026-12-15)
- Microsoft Learn「ipconfig」: [頁面](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (確認日期: 2026-12-15)
- RFC 1034「Domain Names - Concepts and Facilities」: [頁面](https://www.rfc-editor.org/rfc/rfc1034.html) (確認日期: 2026-12-15)

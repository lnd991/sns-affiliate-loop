---
layout: post
title: "重新檢視中繼器的設定 — 依序確認連接狀態・SSID・併用的注意"
description: "重新檢視中繼器的設定時，整理依現狀的記錄、與主機的連接狀態、SSID 與加密、與 Mesh 的併用、韌體的順序確認的步驟。"
category: network
translation_key: repeater-settings-review
lang: zh-TW
permalink: /zh-tw/2026/12/15/repeater-settings-review/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52225.svg
sponsor_unit: "flets728affiliate: true"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

中繼器（repeater）常以設置時的設定長期使用。主機的更換、搬遷、安全設定的變更、連接裝置的增加，會使只有中繼器還拖著舊設定。這裡整理重新檢視中繼器設定時確認的順序。畫面的項目名稱與顯示的資訊因機型而異，請把各公司的手冊放在手邊進行。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="中繼器的設定重新檢視依記錄、連接狀態、SSID 與加密、併用與更新的順序確認">
<defs><marker id="arr-repeater-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 記錄</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-settings-review)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 連接狀態</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-settings-review)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. SSID・加密</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-settings-review)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 併用・更新</text>
</svg>
<figcaption>改變設定之前記錄現狀，先完成放置位置與連接的確認。</figcaption>
</figure>

## 重新檢視之前，寫出現在的設定

登入管理介面，記下中繼器的 SSID、主機的 SSID、連接模式（中繼・橋接等）、加密方式、密碼、韌體版本。項目名稱因機型而異，若能使用畫面的螢幕截圖或設定檔的保存，就留下來。不只為了變更後恢復原狀，也有助於判斷哪個設定現在仍需要。路由器本體的點檢，若以與[重新檢視路由器的設定 — 依定期點檢整理保留與刪除的設定](/sns-affiliate-loop/zh-tw/2026/12/15/router-settings-review/)相同的順序進行，可避免重複確認。

## 確認與主機的連接狀態

中繼器基本上放在主機與裝置的中間地點。放在主機附近會使中繼失去意義，放在電波微弱的地方則中繼器本身的連接不穩定。管理介面多會顯示與主機的電波強度或連結速度，數值低時改變放置位置比較。哪個房間電波到達不了的切分在「[Wi-Fi 死角產生時的對策](/sns-affiliate-loop/zh-tw/2026/12/15/wifi-dead-zone/)」中介紹。

## 對齊 SSID 與加密的設定

中繼器有繼承與主機相同 SSID 的設定，也有發出中繼器獨自 SSID 的設定。裝置不會自動切換、連接對象分散等症狀，原因常在 SSID 的發出方式。加密選 WPA2 或 WPA3，密碼用難以推測的。總務省的家庭用指引也舉出加密方式、密碼、韌體的更新、設定的定期確認為重點。

## 與 Mesh 功能併用要看廠商的限制事項

Mesh Wi-Fi 與中繼器混用時，連線方式有時會不穩定。NEC 的 Aterm 中繼功能的連接確認資訊中明記，Mesh 網路與不使用 Mesh 功能的中繼器的併用不受動作保證。主機與中繼器的組合依型號而對應不同，請確認各公司的連接確認資訊。考慮 Mesh 化的話，「[Mesh Wi-Fi 導入前確認](/sns-affiliate-loop/zh-tw/2026/12/11/mesh-wifi-checklist/)」也有參考價值。

## 確認韌體與限制事項

更新會使設定初始化、部分功能改變等注意事項寫在廠商的說明中。更新前抄下設定，以更新後重新連接為前提作業。Aterm 的說明要求，使用中繼功能時必須以最新版的韌體使用，並閱讀注記（限制事項）。支援期間結束的設備，更換也是選項。

## 變更後確認的項目

| 確認項目 | 查看的地方 | 判斷的概略 |
| --- | --- | --- |
| 與主機的電波強度 | 中繼器的管理介面 | 是否放在微弱的地方 |
| 裝置的連接對象 | 裝置的 Wi-Fi 設定 | 是否連上預期的 SSID |
| 加密方式 | 中繼器的設定畫面 | 是否為 WPA2 或 WPA3 |
| 韌體 | 管理介面 | 是否為最新版 |
| 連接台數 | 中繼器的管理介面 | 是否有預期外的裝置連著 |

## 總結

- 變更前記錄 SSID、連接模式、加密、韌體
- 看與主機的電波強度，先調整放置位置
- 與 Mesh 的併用，用廠商的連接確認資訊與限制事項按型號確認

延伸閱讀：「[重新檢視 Mesh Wi-Fi 設備的設定 — 從節點配置到漫遊逐一點檢](/sns-affiliate-loop/zh-tw/2026/12/15/mesh-device-settings-review/)」

## 參考資料

- 總務省「關於無線 LAN（Wi-Fi）的安全使用（確保資安）」: [頁面](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (確認日期: 2026-12-15)
- NEC Platforms「Aterm 系列 Wi-Fi（無線 LAN）中繼功能 連接確認資訊」: [頁面](https://www.aterm.jp/support/connect/relay/index.html) (確認日期: 2026-12-15)
- Buffalo「客戶支援」: [頁面](https://www.buffalo.jp/support/) (確認日期: 2026-12-15)

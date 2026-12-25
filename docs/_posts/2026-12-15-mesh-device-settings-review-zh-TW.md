---
layout: post
title: "重新檢視 Mesh Wi-Fi 設備的設定 — 從節點配置到漫遊逐一點檢"
description: "重新檢視 Mesh Wi-Fi 的設定時，整理依現況記錄、節點的配置與連接方式、SSID 與頻段、漫遊、IP 位址、更新與防護的順序確認的手續。"
category: network
translation_key: mesh-device-settings-review
lang: zh-TW
permalink: /zh-tw/2026/12/15/mesh-device-settings-review/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52226.svg
sponsor_unit: "flets728affiliate: true"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

Mesh Wi-Fi 是多台設備作為一個網路運作的機制。增加節點時、因搬家或改變格局而放置位置改變時、韌體更新時，設定總會在不知不覺間與「現在的住家」不再相符。重新檢視的目的不是全部初始化，而是在保留現況的情況下，把沒生效的設定與危險的設定一一修正。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Mesh Wi-Fi 的設定重新檢視依記錄、配置與連接、SSID 與頻段、漫遊、更新與防護的順序進行">
<defs><marker id="arr-mesh-device-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 記錄</text>
<path d="M152 75H168" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="168" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="240" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. 配置・連接</text>
<path d="M312 75H328" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="328" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="400" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. SSID・頻段</text>
<path d="M472 75H488" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="488" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="560" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 漫遊</text>
<path d="M632 75H648" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="648" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="720" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 更新・防護</text>
</svg>
<figcaption>變更不要一次彙整，先記錄再逐項進行，發生問題時才能切分原因。</figcaption>
</figure>

## 決定重新檢視的順序，記錄現況

進入管理畫面之前，先寫出哪台節點是主機、哪台是子機、各節點以有線還是無線連接、韌體的版本是否一致。SSID、密碼、DHCP 的範圍、固定設備的清單也要記下。變更前先把設定寫出來，之後才能切分問題。路由器單機設定的整理可參考「[重新檢視路由器的設定](/sns-affiliate-loop/zh-tw/2026/12/15/router-settings-review/)」，導入前的確認項目可參考「[Mesh Wi-Fi 的選購前確認](/sns-affiliate-loop/zh-tw/2026/12/11/mesh-wifi-checklist/)」。

## 確認節點的配置與回程連線

Mesh 是節點彼此連接、中繼電波的機制。子機離主機太遠，終端雖然收得到電波，但連接節點之間的線路（回程連線，backhaul）會變細，速度出不來。以每層樓一台為目標，減少跨越地板與牆壁的次數，避開微波爐、金屬櫃、水槽的旁邊。宅內若有 LAN 配線，改用有線回程可以減少節點之間的無線。收不到訊號的房間的切分，整理在「[Wi-Fi 出現死角時的對策](/sns-affiliate-loop/zh-tw/2026/12/15/wifi-dead-zone/)」。

## 整理 SSID 與頻段的設計

Wi-Fi Alliance 說明，Wi-Fi EasyMesh 讓多個存取點連動構成一個網路，並依狀況的變化把終端導向更合適的存取點。為了不讓終端停留在舊的 SSID，刪除沒在用的 SSID，把平時用的網路與訪客用分開。像 2.4GHz 給家電與 IoT 設備、5GHz・6GHz 給工作的 PC 與 Web 會議這樣決定角色，就容易判斷連線對象。頻段導引（band steering）的效果因終端而異，切分期間暫時準備按頻段區分的 SSID 也是一個方法。

## 確認漫遊與連線對象

即使在同一個家裡，終端有時不會切換到附近的節點，而一直連著遠處的節點。一邊看終端管理畫面的連線節點與電波強度，一邊移動房間確認。EasyMesh 據說具有把終端導向最佳連線、避開干擾的功能，但支援情況依設備與終端的組合而異。不會切換時，依節點的位置、韌體、終端端的省電設定的順序懷疑。

## 整理 IP 位址與 DHCP

家庭內的 IP 位址，一般使用 RFC 1918 定義的私人位址（10.x、172.16〜31.x、192.168.x）。DHCP 在 RFC 2131 定義了自動、動態、手動的分配。Mesh 形成雙重路由器時，每台設備各自跑不同的 DHCP 伺服器，會成為印表機或 NAS 找不到的原因。把發放 DHCP 的設備集中在 1 台，印表機等用固定分配或保留來管理。本地的名稱解析保留了 home.arpa，設備名稱的設定也能依這個流程整理（RFC 8375）。

## 收緊更新與管理者設定

最後，把所有節點的韌體更新到同一系統，把管理畫面的密碼逐台換成強固的內容。加密選擇支援中最新的方式（WPA3，若困難則 WPA2），沒在用的功能（來自外部的管理、WPS 的常時啟用、舊的相容模式）只在需要時啟用。變更後備份設定，在清單上附上日期留存。

## 總結

- 變更前記錄連接中的節點、連接方式、SSID、DHCP 範圍
- 節點之間減少距離與障礙物，可能的話改用有線回程
- 決定 SSID 與頻段的角色，漫遊用連線對象與電波強度確認
- 把發放 DHCP 的設備集中在 1 台，固定分配列成清單
- 更新所有節點，統一管理者密碼與加密方式

## 參考資料

- Wi-Fi Alliance「Alternative Topologies」（Wi-Fi EasyMesh 的說明）: [頁面](https://www.wi-fi.org/alternative-topologies) (確認日期: 2026-12-15)
- IETF RFC 1918「Address Allocation for Private Internets」: [文件](https://www.rfc-editor.org/rfc/rfc1918.html) (確認日期: 2026-12-15)
- IETF RFC 2131「Dynamic Host Configuration Protocol」: [文件](https://www.rfc-editor.org/rfc/rfc2131.html) (確認日期: 2026-12-15)
- IETF RFC 8375「Special-Use Domain 'home.arpa.'」: [文件](https://www.rfc-editor.org/rfc/rfc8375.html) (確認日期: 2026-12-15)

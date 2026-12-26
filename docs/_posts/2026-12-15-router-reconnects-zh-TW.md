---
layout: post
title: "Wi-Fi 頻繁重新連接時的切分步驟"
description: "Wi-Fi 頻繁斷線又重新連接時，整理依裝置的省電設定、電波與頻道、IP 位址的取得、路由器的設定與韌體的順序確認的步驟。"
category: network
translation_key: router-reconnects
lang: zh-TW
permalink: /zh-tw/2026/12/15/router-reconnects/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52101.svg
sponsor_unit: "flets728affiliate: true"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

Wi-Fi 每隔幾分鐘斷線又重新連上時，線上會議或線上作業會在中途停止。路由器的燈號熄滅再亮是「重新啟動」，燈號亮著只有裝置斷線是「重新連接」，懷疑的地方不同。整理從負擔少的順序切分的步驟。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Wi-Fi 頻繁重新連接時，依裝置的設定、電波與干擾、IP 位址、路由器本體的順序確認">
<defs><marker id="arrRouterReconnects" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 裝置的設定</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 電波・干擾</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. IP 位址</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 路由器本體</text>
</svg>
<figcaption>頻繁重新連接時，從裝置側依序確認，家中所有裝置都發生時查看路由器本體。</figcaption>
</figure>

## 分開「重新連接」與「重新啟動」

先確認現象是哪一種。重新啟動是燈號熄滅一次，到重新亮起需要數十秒到數分鐘。重新連接是燈號亮著，只有 Wi-Fi 圖示斷線，數秒後再次連上。Microsoft 的支援說明，訊號條上下變動的期間是正在進行連接處理。是重新連接的話，在電源或熱之前先確認裝置與 IP 位址。重新啟動側的確認整理在「路由器頻繁重新啟動時的確認」。

## 確認裝置的省電設定

Windows 的筆電等，為了省電，Wi-Fi 介面卡會在一定時間後斷線，每次使用時重新連接。Microsoft 的支援舉出以下 2 點：在裝置管理員的 Wi-Fi 介面卡內容中取消勾選「允許電腦關閉這個裝置以節省電源」；把電源選項的「無線介面卡設定」設為最高效能。同時把驅動程式更新到最新，會容易比較斷線方式的變化。

## 重新檢視電波與頻道

接下來是電波。Apple 建議各頻段的 SSID 統一為一個名稱、頻道設為自動、2.4GHz 頻段的寬度設為 20MHz 的設定。2.4GHz 頻段容易與微波爐或 Bluetooth 設備干擾，也可能與鄰居的路由器同頻道。Microsoft 也說明了減少干擾的頻道變更方法。距離、牆壁、金屬製家具也有影響，放置位置的確認也可參考「[Wi-Fi 死角產生時的對策](/sns-affiliate-loop/zh-tw/2026/12/15/wifi-dead-zone/)」。

## 確認是否取得 IP 位址

每次斷線就變成「沒有網際網路」時，懷疑 IP 位址的取得。Windows 用命令提示字元執行 `ipconfig`，看 IPv4 位址是否變成 169.254.x.x。依 Microsoft 的支援，這是無法從路由器取得 IP 位址的狀態，需要確認 DHCP 是否有效。用 `ipconfig /release` 與 `ipconfig /renew` 重新取得，修不好就看路由器的 DHCP 設定。DHCP 伺服器有多台時位址會重複而不穩定，Apple 建議只留 1 台。租約（出借期間）也與斷線間隔有關。RFC 2131 定義了裝置要求延長、位址不正確時伺服器回覆拒絕應答、裝置重新取得設定的流程。

## 確認路由器的設定與韌體

最後是路由器側。總務省的居家 Wi-Fi 指引舉出 5 點：以 WPA2/WPA3 加密、難以推測的密碼、支援期限內的設備、最新韌體、設定的定期確認。Apple 也建議韌體的自動更新與 WPA3（有未對應設備時用 WPA2/WPA3 移轉模式）。改變設定後，在各裝置刪除網路再重新加入就會反映。

## 從症狀切分

| 症狀 | 懷疑的地方 | 確認的事 |
| --- | --- | --- |
| 每隔一定時間斷線 | 裝置的省電 | 介面卡的電源管理、電源計畫 |
| 特定房間或時段斷線 | 電波・干擾 | 頻道、2.4GHz 的寬度、距離 |
| 斷線後「沒有網際網路」 | IP 位址 | 169.254.x.x、release 與 renew |
| 家中裝置同時斷線 | 路由器本體 | 韌體、燈號、連接台數 |

## 總結

- 燈號重新亮起是重新啟動，亮著是重新連接，如此分開
- 先確認裝置的 Wi-Fi 介面卡省電設定與驅動程式
- 重新檢視頻道與 2.4GHz 的寬度、SSID 的統一
- 確認是否取得 IP 位址，調查 DHCP 的重複與租約
- 仍持續的話，把韌體與加密的設定更新到最新

居家 Wi-Fi 整體的設定也可參考「[居家 Wi-Fi 的安全設定](/sns-affiliate-loop/zh-tw/2026/12/09/home-wifi-security/)」。

延伸閱讀：「[只有晚上覺得 Wi-Fi 慢時 — 用同樣條件確認的順序](/sns-affiliate-loop/zh-tw/2026/12/15/wifi-slow-at-night/)」

## 參考資料

- Microsoft 支援「Fix Wi-Fi connection issues in Windows」: [頁面](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (確認日期: 2026-12-15)
- Apple Support「Recommended settings for Wi-Fi routers and access points」: [頁面](https://support.apple.com/en-us/102766) (確認日期: 2026-12-15)
- 總務省「關於無線 LAN（Wi-Fi）的安全使用（確保資安）」: [頁面](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (確認日期: 2026-12-15)
- IETF RFC 2131「Dynamic Host Configuration Protocol」: [頁面](https://www.rfc-editor.org/rfc/rfc2131) (確認日期: 2026-12-15)

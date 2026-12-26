---
layout: post
title: "出現藍屏時留下記錄的方法"
description: "出現藍屏（停止代碼錯誤）時，留下畫面資訊・事件記錄・傾印檔案，用於切分原因的步驟整理。"
category: device
translation_key: iteration-151-device-bsod-record
lang: zh-TW
permalink: /zh-tw/2026/12/15/iteration-151-device-bsod-record/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51007.svg
sponsor_unit: "dxaffiliate: true"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

藍屏是 Windows 判斷無法安全繼續運作時停止處理的「錯誤檢查（停止代碼錯誤）」畫面。多數情況重新開機就能回到平常的操作，但若以相同的停止代碼反覆出現，用來收斂原因的記錄就有幫助。這裡整理畫面出現後想留住的資訊，以及保存場所與用法。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="出現藍屏時，拍下畫面，記下停止代碼，保存傾印與記錄，再進入搜尋或諮詢">
<defs><marker id="arr151" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 拍下畫面</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 停止代碼</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 傾印與記錄</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 搜尋・諮詢</text>
</svg>
<figcaption>重新開機前先拍下畫面，記下停止代碼，保存傾印與記錄，再進入搜尋或諮詢。</figcaption>
</figure>

## 先記下畫面的資訊

停止代碼的畫面，有時會在下方顯示 `PAGE_FAULT_IN_NONPAGED_AREA`、`MEMORY_MANAGEMENT` 之類的停止代碼，與執行中的模組名稱。畫面用智慧型手機拍下來就足夠。同時記下發生的日期時間與前一個操作，之後的切分就用得上。

- 停止代碼（英文字母的代碼名，與 `0x...` 形式的編號）
- 有顯示的話是模組名稱（`.sys` 檔案的名稱等）
- 發生的日期時間，與其前一刻的操作（更新、裝置的插拔、軟體的安裝）
- 重新開機後相同症狀是否持續、還是一次就恢復

另外，Microsoft 說明，Windows 11 的 24H2 之後，停止時的畫面會變黑等，顏色與顯示因版本而異。即使外觀不同，作為停止代碼的處理相同。

## 停止自動重新開機，留下傾印

停止後 PC 若立刻重新開機，就沒有確認畫面的時間。先開啟「進階系統設定」，依 **系統內容 → 進階 → 啟動及修復 → 設定** 前進，把 **偵錯資訊的寫入** 設為 **自動記憶體傾印**。在 Microsoft 的步驟中，設定後重新開機使其生效。

傾印檔案的保存場所依種類固定。

| 傾印的種類 | 保存場所 |
| --- | --- |
| 小型記憶體傾印（256KB） | `%SystemRoot%\Minidump` |
| 核心記憶體傾印 | `%SystemRoot%\MEMORY.DMP` |
| 完整記憶體傾印 | `%SystemRoot%\MEMORY.DMP` |
| 自動記憶體傾印 | `%SystemRoot%\MEMORY.DMP` |

傾印是原因調查的材料，但會佔用容量。磁碟可用空間少的時候，先完成像「PC 可用空間」文章那樣的整理會比較安心。

## 用事件記錄確認發生的日期時間

重新開機後，開啟事件檢視器的「Windows 記錄 → 系統」，確認停止發生的日期時間前後出現的重大錯誤。Microsoft 也把事件記錄上停止代碼的確認列為疑難排解的第一步。即使沒拍到畫面，有時也能從這裡得到停止代碼的線索。

## 再發生時切分問題的順序

記錄備齊後，沿著 Microsoft 舉出的基本步驟切分問題。

1. 有最近新增的硬體就拔除後重新開機
2. 無法開機時用安全模式啟動
3. 在裝置管理員確認有「!」標示的裝置，更新驅動程式
4. 確保磁碟的可用空間（Microsoft 舉出 10～15% 作為標準）
5. 套用 Windows Update
6. 沒有改善就用系統還原等復原選項

在 Microsoft 的分析中，停止錯誤的原因約 70% 是第三方驅動程式、約 10% 是硬體、約 5% 是 Microsoft 的程式碼，其餘約 15% 是因記憶體損壞而無法解析的部分。也就是說，記錄不一定能確定原因。更新的確認也可參考「[居家工作的 PC 維護](/sns-affiliate-loop/zh-tw/2026/12/09/home-office-pc-maintenance/)」的文章。

## 記錄備忘的範本

把下列項目整理成備忘，搜尋與向支援諮詢就會順利。

- 發生的日期時間，與當時使用的軟體
- 停止代碼與模組名稱（有畫面照片就附上）
- 前一刻的操作（更新、周邊裝置的連接、設定變更）
- 傾印檔案的名稱與保存場所
- 試過的處理，與之後的症狀

關機的方式或重新開機的方式不自然時，同時進行電源與配線的確認。「[居家工作的電源與配線](/sns-affiliate-loop/zh-tw/2026/12/09/iteration-083-home-office-power/)」的文章整理了確認項目。另外，為了保護工作資料，在症狀穩定的時候按「[備份](/sns-affiliate-loop/zh-tw/2026/12/09/home-office-backup/)」文章的步驟先撤離比較安全。

## 總結

- 停止代碼的畫面，連同日期時間・前一刻的操作一起拍下記錄
- 停止自動重新開機，留下 `MEMORY.DMP` 與 `Minidump` 的傾印
- 備齊事件記錄與記錄備忘後，依驅動程式・硬體・可用空間的順序切分

## 參考資料

- Microsoft 支援「Troubleshooting Windows unexpected restarts and stop code errors」: [頁面](https://support.microsoft.com/windows/resolving-blue-screen-errors-in-windows-60b01860-58f2-be66-7516-5c45a66ae3c6) (確認日期: 2026-12-15)
- Microsoft Learn「Stop code error or bug check troubleshooting - Windows Client」: [頁面](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/stop-code-error-troubleshooting) (確認日期: 2026-12-15)
- Microsoft Learn「Bug Check Code Reference - Windows drivers」: [頁面](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/bug-check-code-reference2) (確認日期: 2026-12-15)

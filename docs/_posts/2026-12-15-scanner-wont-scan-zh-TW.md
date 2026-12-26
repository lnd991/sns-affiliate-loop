---
layout: post
title: "掃描器無法讀取時 — 依序確認電源・連接・應用程式"
description: "掃描器無法讀取時，整理依電源與連接、把掃描器加入 Windows、讀取應用程式的選擇、原稿與上蓋的狀態的順序切分的步驟。"
category: device
translation_key: scanner-wont-scan
lang: zh-TW
permalink: /zh-tw/2026/12/15/scanner-wont-scan/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56033.svg
sponsor_unit: "dxaffiliate: true"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

掃描器讀取沒有開始時，原因不一定是掃描器本體。多半是電源沒有開、沒有作為設備加入 PC、讀取應用程式沒有被選擇的其中之一。從負擔少的順序確認。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="掃描器無法讀取時，依電源與連接、加入掃描器、選擇應用程式、原稿與上蓋的順序確認">
<defs><marker id="arr52005" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 電源・連接</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52005)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 加入掃描器</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52005)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 選擇應用程式</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52005)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 原稿・上蓋</text>
</svg>
<figcaption>先確認設備是否從 PC 看得到，接著看應用程式側。</figcaption>
</figure>

## 確認電源與連接

看掃描器的電源是否開著、USB 線或 LAN 線是否脫落。無線連接的情況，確認掃描器與 PC 是否在同一網路。複合機有時被認識為印表機，卻沒有作為掃描器加入。Microsoft 的支援也說明了加入掃描器之前確認電源與連接。經由 USB 集線器的情況，先直接連接一次看看。

## 把掃描器加入 Windows

在「設定」→「藍牙與裝置」→「印表機與掃描器」看目的的掃描器是否在清單。不在清單時選擇新增，安裝廠商的驅動程式或應用程式後重試。Microsoft 的「Install and use a scanner in Windows」也說明了把掃描器加入 Windows 的步驟。網路上的掃描器，IP 位址改變時有時會找不到。

## 確認讀取應用程式

用 Windows 的「Windows Fax and Scan」或廠商的應用程式嘗試讀取。依應用程式，有個別選擇使用的掃描器的設定。讀取解析度太高時，看起來像在中途停止。先把解析度恢復標準設定嘗試，順利的話再一點一點調高。也重新檢視保存目的資料夾的寫入權限。

## 查看原稿與上蓋的狀態

原稿把讀取面朝下放在正確的位置。使用 ADF（自動送稿）時，把原稿對齊靠向導紙條，張數在規格內。上蓋浮起時，亮度感應器有時會誤動作。玻璃面的污垢或指紋，用柔軟的布輕輕擦拭。讀取厚的書本時，注意不要用力壓上蓋。

## 從症狀切分

| 症狀 | 懷疑的地方 | 確認的事 |
| --- | --- | --- |
| 沒有出現在清單 | 連接・加入 | 電源、線材、設備的加入 |
| 讀取沒有開始 | 應用程式・選擇 | 應用程式內的掃描器選擇、解析度 |
| 中途停止 | 原稿・ADF | 原稿的對齊方式、玻璃的污垢 |
| 印表機可以用 | 掃描器功能 | 是否已作為掃描器加入 |

## 修不好時的確認

到這裡都修不好時，用其他 USB 連接埠或其他 PC 嘗試，確認驅動程式是否最新。Microsoft 的印表機支援也說明了找不到設備時的切分。哪台 PC 都無法讀取時，也考慮掃描器本體或 ADF 的故障，向廠商支援諮詢。

## 總結

- 最初確認電源、線材、網路連接
- 看是否已加入 Windows 的印表機與掃描器清單
- 確認應用程式內的掃描器選擇與解析度設定
- 重新檢視原稿的放法與 ADF、玻璃的污垢，修不好就詢問廠商

PC 週邊的保養可參考「[居家工作 PC 的保養](/sns-affiliate-loop/zh-tw/2026/12/09/home-office-pc-maintenance/)」，周邊設備的選擇可參考「[周邊設備的整理與 USB 集線器的選擇 — 減少桌面配線](/sns-affiliate-loop/zh-tw/2026/12/09/iteration-105-home-office-peripherals/)」。

延伸閱讀：「掃描結果太暗無法判讀時的確認 — 從設定與原稿的放法修起」、「印表機列印緩慢時 — 依序確認佇列・連接・設定」、「[螢幕畫面暗著回不來時 — 從亮度設定與連接依序確認](/sns-affiliate-loop/zh-tw/2026/12/15/monitor-too-dark/)」

## 參考資料

- Microsoft 支援「Install and use a scanner in Windows」: [頁面](https://support.microsoft.com/en-us/windows/hardware/printer/install-and-use-a-scanner-in-windows) (確認日期: 2026-12-15)
- Microsoft 支援「Fix printer connection and printing problems in Windows」: [頁面](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-connection-and-printing-problems-in-windows) (確認日期: 2026-12-15)
- Microsoft 支援「Fix printer not found and printer not recognized errors in Windows」: [頁面](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-not-found-and-printer-not-recognized-errors-in-windows) (確認日期: 2026-12-15)

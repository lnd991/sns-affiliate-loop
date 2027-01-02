---
layout: post
title: "スプレッドシート案件管理、列は7つで回る？"
description: "在宅案件を管理する表の作り方。列の設計、状態、締切、金額、SUMIFによる集計をまとめます。"
category: apps
translation_key: project-tracker-sheet
date: 2026-12-21 00:00:00 +0900
image: /assets/img/post-60819.svg
affiliate: false
---

案件が増えると、頭の中では回らなくなります。表1枚で管理しましょう。

<svg viewBox="0 0 760 242" width="100%" role="img" aria-label="管理表に必要な列（重要度・目安）">
<text x="0" y="20" font-size="16" font-weight="bold" fill="#111">管理表に必要な列（重要度・目安）</text>
<text x="0" y="58" font-size="13" fill="#333">状態</text>
<rect x="240" y="44" width="420" height="18" rx="4" fill="#eef2f7"/>
<rect x="240" y="44" width="420" height="18" rx="4" fill="#2563eb"/>
<text x="668" y="58" font-size="13" fill="#333">5</text>
<text x="0" y="98" font-size="13" fill="#333">納期</text>
<rect x="240" y="84" width="420" height="18" rx="4" fill="#eef2f7"/>
<rect x="240" y="84" width="420" height="18" rx="4" fill="#2563eb"/>
<text x="668" y="98" font-size="13" fill="#333">5</text>
<text x="0" y="138" font-size="13" fill="#333">金額</text>
<rect x="240" y="124" width="420" height="18" rx="4" fill="#eef2f7"/>
<rect x="240" y="124" width="420" height="18" rx="4" fill="#2563eb"/>
<text x="668" y="138" font-size="13" fill="#333">5</text>
<text x="0" y="178" font-size="13" fill="#333">入金日</text>
<rect x="240" y="164" width="420" height="18" rx="4" fill="#eef2f7"/>
<rect x="240" y="164" width="336" height="18" rx="4" fill="#2563eb"/>
<text x="668" y="178" font-size="13" fill="#333">4</text>
<text x="0" y="232" font-size="12" fill="#666">※ 独自の目安。</text>
</svg>


## 列の設計

| 列 | 内容 |
| --- | --- |
| 案件名 | 短い名前 |
| 依頼主 | 会社名 |
| 状態 | 提案中/受注/納品/入金 |
| 納期 | 日付 |
| 金額 | 数値 |
| 入金日 | 日付 |
| メモ | 範囲・修正回数 |

## 状態を使う

- 提案中
- 受注
- 納品
- 入金

<u>状態が一目で分かると、次にやることが見えます</u>。

## 自動集計

- 入金額の合計: SUMIF(状態, "入金", 金額)
- 今月の納品数: COUNTIFS(状態, "納品", 納期, ">=2026-12-01")
- 未入金の件数

## 条件付き書式

納期が今日より前で未納品 → 赤く表示。

## 注意

- <u>顧客の個人情報は入れない</u>
- クラウド保存は共有範囲を確認する

## まとめ

- 列は7つ程度に絞る
- 状態と日付で管理する
- SUMIF/COUNTIFSで自動集計

## あわせて読みたい

- [無料でも足りない？デザイン・動画編集アプリの選び方](/sns-affiliate-loop/2026/12/16/video-design-free-apps-checklist/)
- [30分の打ち合わせ、日程調整アプリにどこまで任せる？](/sns-affiliate-loop/2026/12/17/calendar-booking-app-checklist/)
- [無料ノートアプリは用途で選ぶ？迷いを減らす選び方](/sns-affiliate-loop/2026/12/18/note-app-checklist/)

## 参考資料

- デジタル庁: [デジタル庁](https://www.digital.go.jp/)（確認日: 2026-12-21）
- 個人情報保護委員会: [個人情報保護委員会](https://www.ppc.go.jp/)（確認日: 2026-12-21）

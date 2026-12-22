---
layout: post
title: "Project tracker in a spreadsheet | Designing columns and automatic totals"
description: "How to build a sheet for managing remote-work projects. Column design, status, deadlines, amounts, and totals with SUMIF."
category: apps
translation_key: project-tracker-sheet
lang: en
permalink: /en/2026/12/21/project-tracker-sheet/
date: 2026-12-21 00:00:00 +0900
image: /assets/img/post-60819.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E5%9C%A8%E5%AE%85%E3%83%AF%E3%83%BC%E3%82%AF%2F"
affiliate_advertiser: "【楽ピク】"
---

When projects pile up, your head can't keep them straight anymore. Manage them with a single sheet.

<svg viewBox="0 0 760 242" width="100%" role="img" aria-label="Columns a tracker needs (importance, guide)">
<text x="0" y="20" font-size="16" font-weight="bold" fill="#111">Columns a tracker needs (importance, guide)</text>
<text x="0" y="58" font-size="13" fill="#333">Status</text>
<rect x="240" y="44" width="420" height="18" rx="4" fill="#eef2f7"/>
<rect x="240" y="44" width="420" height="18" rx="4" fill="#2563eb"/>
<text x="668" y="58" font-size="13" fill="#333">5</text>
<text x="0" y="98" font-size="13" fill="#333">Deadline</text>
<rect x="240" y="84" width="420" height="18" rx="4" fill="#eef2f7"/>
<rect x="240" y="84" width="420" height="18" rx="4" fill="#2563eb"/>
<text x="668" y="98" font-size="13" fill="#333">5</text>
<text x="0" y="138" font-size="13" fill="#333">Amount</text>
<rect x="240" y="124" width="420" height="18" rx="4" fill="#eef2f7"/>
<rect x="240" y="124" width="420" height="18" rx="4" fill="#2563eb"/>
<text x="668" y="138" font-size="13" fill="#333">5</text>
<text x="0" y="178" font-size="13" fill="#333">Payment date</text>
<rect x="240" y="164" width="420" height="18" rx="4" fill="#eef2f7"/>
<rect x="240" y="164" width="336" height="18" rx="4" fill="#2563eb"/>
<text x="668" y="178" font-size="13" fill="#333">4</text>
<text x="0" y="232" font-size="12" fill="#666">※ Original guide.</text>
</svg>


## Designing the columns

| Column | Content |
| --- | --- |
| Project name | A short name |
| Client | Company name |
| Status | Proposed / Won / Delivered / Paid |
| Deadline | Date |
| Amount | Number |
| Payment date | Date |
| Notes | Scope / revision count |

## Using status

- Proposed
- Won
- Delivered
- Paid

<u>When the status is clear at a glance, you can see what to do next</u>.

## Automatic totals

- Total paid: SUMIF(status, "Paid", amount)
- Deliveries this month: COUNTIFS(status, "Delivered", deadline, ">=2026-12-01")
- Number of unpaid items

## Conditional formatting

Deadline before today and not delivered → show in red.

## Cautions

- <u>Don't put customers' personal information in it</u>
- For cloud storage, check the sharing scope

## Summary

- Keep the columns to about seven
- Manage with status and dates
- Totals with SUMIF/COUNTIFS

## References

- Digital Agency: [Digital Agency](https://www.digital.go.jp/) (checked: 2026-12-21)
- Personal Information Protection Commission: [Personal Information Protection Commission](https://www.ppc.go.jp/) (checked: 2026-12-21)

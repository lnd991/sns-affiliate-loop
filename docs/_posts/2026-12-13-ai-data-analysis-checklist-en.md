---
layout: post
title: "A checklist for organizing and analyzing data with AI"
description: "When asking AI to organize or analyze tabular data, we organize the purpose, data anonymization, input format, how to give instructions, verification, checking the output and records."
category: ai
translation_key: ai-data-analysis-checklist
lang: en
permalink: /en/2026/12/13/ai-data-analysis-checklist/
date: 2026-12-13 00:00:00 +0900
image: /assets/img/post-1319.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E9%9B%BB%E5%8D%93&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

AI can help total up tabular data and organize trends. However, it can get numbers wrong in a plausible-looking way. Treat AI output as a draft and verify it yourself.

## 1. Decide the purpose and the question

- What you want to know (sales, counts, trends, comparisons)
- Target period
- Unit of aggregation (day, month, customer, product)
- Who will finally use it and how

## 2. Prepare the data

- Delete or replace personal information (names, addresses, contact details, numbers)
- Replace customer names with things like "Company A"
- Check your internal rules for whether it can be sent outside
- For details, see [the checklist for using AI chat safely](/sns-affiliate-loop/en/2026/12/13/ai-chat-work-safety-checklist/) and [handling of customer data](/sns-affiliate-loop/en/2026/12/12/private-customer-data-handling-checklist/)

## 3. Arrange the input format

- Use a tabular format (CSV or TSV)
- Align column names
- State units, currency and date formats
- Decide how to handle missing values
- Narrow large data to the necessary range
- Check that total rows or note rows are not mixed in

## 4. Make instructions specific

- The axis of aggregation (e.g. by month, by customer)
- Conditions (e.g. only 2026 sales)
- Calculation method (total, average, median, count)
- Output format (table, bullet list, data for charts)
- Have it ask questions instead of guessing when unsure

## 5. Always verify

- Check totals, counts and averages with a spreadsheet or calculator
- Whether the overall total matches the sum of the breakdown
- Whether units or digits are off
- Whether rows of the original data are missing
- For spreadsheet basics, see [the spreadsheet basics checklist](/sns-affiliate-loop/en/2026/12/12/spreadsheet-basics-checklist/) too

## 6. Know the common mistakes

- Making up numbers or totals that do not exist
- Confusing yen with thousands of yen, or people with counts
- Including rows that do not match the conditions
- Judging by the average alone and missing outliers
- Treating correlation as causation

## 7. Check charts and visualizations

- Whether the vertical axis range is manipulated to look deliberate
- Whether a pie chart totals 100%
- Whether colors or ordering mislead
- Whether the numbers in the chart match the original data

## 8. Save the output and records

- Original data
- The instructions (prompt)
- Output
- Verification results
- Tools used and date and time
- Save so that it can be reproduced

## 9. People are responsible for decisions

- Do not use AI analysis directly for management decisions
- Check important numbers against the original sources
- Re-ask the AI about unclear points and have it show its basis
- Record the reasons for decisions

## 10. Check before sharing

- Whether personal information remains
- Whether the period, units and conditions of the numbers come across
- Add assumptions and limitations
- Check who you share with and their permissions

## Summary

- Decide the purpose and aggregation axis first
- Remove personal information and align the tabular format and units
- Give conditions and calculation methods specifically
- Always verify totals, counts and units
- Treat AI analysis as a draft; people make the decisions

## References

- OpenAI "Enterprise Privacy": [Page](https://openai.com/enterprise-privacy/) (checked: 2026-12-13)
- Ministry of Economy, Trade and Industry "AI Business Operator Guidelines Study Group": [Page](https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/index.html) (checked: 2026-12-13)

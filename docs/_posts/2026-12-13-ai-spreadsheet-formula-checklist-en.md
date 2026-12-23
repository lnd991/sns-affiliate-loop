---
layout: post
title: "Checklist for creating spreadsheet formulas with AI"
description: "When having AI create spreadsheet functions and formulas, this article organizes the purpose, the format of the source data, explaining the formula, verifying it, checking errors, range specification, cautions when copying, and confidential information."
category: ai
translation_key: ai-spreadsheet-formula-checklist
lang: en
permalink: /en/2026/12/13/ai-spreadsheet-formula-checklist/
date: 2026-12-13 00:00:00 +0900
image: /assets/img/post-1426.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F"
affiliate_advertiser: "楽天市場"
---

If you tell AI what aggregation you want, it suggests functions and formulas. However, it sometimes gets column ranges or conditions wrong. Always verify a formula on a small range.

## 1. Decide the purpose

- What you want to aggregate (total, average, count, extract, match)
- The conditions (period, owner, classification)
- Where the output will be used

## 2. Check the format of the source data

- Is it one record per row?
- Is there a header row?
- Are blank rows or total rows mixed in?
- Are numbers stored as text?
- Are the date formats consistent?

## 3. Ask AI

- Tell it what you want in plain language
- Tell it the column names and ranges
- Tell it the software you use (Excel, Google Sheets)
- Also ask for an explanation of what the formula means

## 4. Read the formula

- Is the range it references correct?
- The direction of the conditions (greater than or equal to / greater than, includes / doesn't include)
- Absolute and relative references
- Does it include error handling?

## 5. Try it on a small range

- Try it on a few sample rows
- Compare it with a manual calculation
- Also try the case where only one row matches the condition
- Try the case with blanks or text mixed in

## 6. Verify it

- Do the total and the breakdown match?
- Does the count match what you expected?
- Check with another method (sorting, filtering)
- Are there any extremely large or small values?

## 7. Check for errors

- Are the referenced columns off?
- A mix of numbers and text
- Is the end of the range missing?
- How hidden rows are handled
- Have AI explain what the error means

## 8. Be careful with copying and pasting

- Does the range expand when you add rows?
- Do the references shift when you copy the formula?
- References across sheets
- Use absolute references for cells you want to fix

## 9. Check confidential information

- Don't put customer names or amounts into AI as they are
- Replace them with dummy data
- Check that your data isn't used for training
- For details, see the [checklist for using AI chat safely](/sns-affiliate-loop/en/2026/12/13/ai-chat-work-safety-checklist/) and [data anonymization](/sns-affiliate-loop/en/2026/12/13/ai-data-anonymization-checklist/)

([OpenAI Enterprise Privacy](https://openai.com/enterprise-privacy/))

## 10. Save and record

- Leave the purpose of the formula in a comment or memo
- Save the source data and the results separately
- Keep a change history
- For spreadsheet basics, also refer to the [spreadsheet basics checklist](/sns-affiliate-loop/en/2026/12/12/spreadsheet-basics-checklist/)

([OpenAI Terms of Use](https://openai.com/policies/terms-of-use/))

## Summary

- Tidy up the format of the source data
- Tell AI the software name and the ranges
- Check what the formula means and try it on a small range
- Verify it by hand or with another method
- Replace personal information

## References

- OpenAI "Terms of Use": [Page](https://openai.com/policies/terms-of-use/) (checked: 2026-12-13)
- OpenAI "Enterprise Privacy": [Page](https://openai.com/enterprise-privacy/) (checked: 2026-12-13)

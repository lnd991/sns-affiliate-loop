---
layout: post
title: "A checklist for anonymizing data before handing it to AI"
description: "Before handing materials to AI, we organize removing and replacing identifying information, coarsening granularity, re-identification risk, information left in files, aggregation, destination settings, checks and records."
category: ai
translation_key: ai-data-anonymization-checklist
lang: en
permalink: /en/2026/12/13/ai-data-anonymization-checklist/
date: 2026-12-13 00:00:00 +0900
image: /assets/img/post-1348.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%82%B7%E3%83%A5%E3%83%AC%E3%83%83%E3%83%80%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Handing materials to AI is convenient, but if they contain personal information there is a risk of leakage. Anonymization is not enough if you "just delete the names." Check the following before handing anything over.

## 1. Check the purpose and the destination

- What you are handing it to AI for
- Cloud or local
- Whether the settings allow it to be used for training
- Retention period
- For details, see [the checklist for using AI chat safely](/sns-affiliate-loop/en/2026/12/13/ai-chat-work-safety-checklist/)

## 2. List the identifying information

- Names, phonetic readings
- Addresses, postal codes
- Phone numbers, email addresses
- Dates of birth, ages
- Customer numbers, employee numbers, account IDs
- Account numbers, card numbers
- Face photos, voice
- Company names, department names

## 3. Delete or replace

- Delete entirely
- Replace with "Company A", "Mr./Ms. B", "User 1"
- Replace with dummy values (so they do not get mixed up with real ones)
- Keep the replacement table out of AI's hands and manage it separately

## 4. Coarsen the granularity

- Make dates monthly
- Turn ages into age brackets
- Turn addresses into city level
- Turn amounts into ranges
- Aggregate before handing over

## 5. Watch for re-identification

- Unusual combinations of job title, region and date
- Cases with only one record
- Information that identifies a person when combined
- If needed, merge rows or narrow the range you hand over

## 6. Check the information left in files

- File name
- Author and editor
- Comments, revision history
- Hidden sheets, rows and columns
- Image location data (Exif)
- PDF metadata
- Formatting pasted along with copied text

## 7. Check it

- Compare against the original data
- Search to confirm no personal names remain
- Have someone else look and try to identify anyone
- Check that the numbers are still consistent

## 8. Check the destination settings

- Settings that keep data out of training
- Retention period
- Whether it is a team account or a personal account

([OpenAI Enterprise Privacy](https://openai.com/enterprise-privacy/))

## 9. Record and delete

- What you handed over
- The anonymization method
- Destination and date and time
- Deleting files after the work
- Storing the replacement table

## 10. Related material

- [Handling of customer data](/sns-affiliate-loop/en/2026/12/12/private-customer-data-handling-checklist/)
- [File encryption](/sns-affiliate-loop/en/2026/12/12/file-encryption-checklist/)
- [Personal Information Protection Commission "Personal Information Protection"](https://www.ppc.go.jp/personalinfo/)

## Summary

- Check not only names but addresses, contact details, IDs and face photos
- Use deletion, replacement and granularity adjustment as appropriate
- Watch for re-identification through unusual combinations
- Check file names, metadata and revision history too
- Go as far as sending settings, records and deletion

Also worth reading: [How to ask AI when sharing your premises — passing purpose, constraints and material in order](/sns-affiliate-loop/en/2026/12/15/iteration-183-ai-share-context/)

## References

- Personal Information Protection Commission "Personal Information Protection": [Page](https://www.ppc.go.jp/personalinfo/) (checked: 2026-12-13)
- OpenAI "Enterprise Privacy": [Page](https://openai.com/enterprise-privacy/) (checked: 2026-12-13)

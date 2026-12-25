---
layout: post
title: "Checklist for using AI chat safely during remote work"
description: "When using AI chat during remote work, this article organizes what information is okay to input, training use and retention periods of data, checking settings, and reviewing output."
category: ai
translation_key: ai-chat-work-safety-checklist
lang: en
permalink: /en/2026/12/13/ai-chat-work-safety-checklist/
date: 2026-12-13 00:00:00 +0900
image: /assets/img/post-1250.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20chat%20work%20safety&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

AI chat is convenient for drafting text, summarizing and research. On the other hand, what you input may be stored or used by the service. In remote work you often handle information from your employer or clients, so check how data is handled before using it.

## 1. Check the plan you are subscribed to

- The default data handling differs between consumer plans (free and paid) and business plans or the API
- According to OpenAI's official explanation, consumer services (Free, Plus, Pro) may use input content to train models, and you can opt out in settings
- ChatGPT Business, Enterprise, Edu and the API do not use inputs and outputs for model training by default
- Check which plan you use, and whether it is your employer's contract or your own

([OpenAI Enterprise Privacy](https://openai.com/enterprise-privacy/), [OpenAI Help "How your data is used to improve model performance"](https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance))

## 2. Check that it is set not to be used for training

- In consumer ChatGPT, turn off "Improve the model for everyone" under "Settings > Data controls"
- Or choose "Do not train on my content" in the privacy portal (either one is enough)
- On business plans, administrators can set the retention period
- After changing settings, keep a record such as a screenshot

## 3. Check the retention period

- API inputs and outputs are deleted after 30 days in principle (except when legally required to be kept)
- Zero data retention (ZDR) can be requested for eligible uses
- On Enterprise and similar, administrators can control the retention period
- Even deleted conversations may take up to 30 days to disappear completely from systems

([OpenAI Enterprise Privacy](https://openai.com/enterprise-privacy/))

## 4. Information you must not input

- Customer names, addresses, contacts, My Number
- Credit card numbers, bank accounts, passwords, API keys
- Unpublished contracts, withholding tax slips, health information
- Full text of writing by third parties (without confirmed rights)
- When handling personal information, also see [Handling customer data](/sns-affiliate-loop/en/2026/12/12/private-customer-data-handling-checklist/)

## 5. Prepare before inputting

- Replace proper nouns with "Company A", "Staff X" and so on
- Paste only the necessary parts, and summarize long documents first
- Keep numbers and dates so they can be checked against the originals later
- If truly necessary, use a tool whose contract does not use data for training

## 6. Do not use the output as is

- Check for factual errors (plausible but unfounded statements)
- Back up statements about amounts, legal systems, medicine or safety with official information
- Check that it does not resemble existing text or images
- Do not submit text without sources as your own work

## 7. Work rules and records

- Check your employer's and clients' AI use rules
- Record which tool you used for what purpose
- When delivering generated work, check with the client whether AI use is acceptable
- Review plans and fees regularly with the [subscription audit](/sns-affiliate-loop/en/2026/12/12/subscription-audit/)

## 8. When an incident happens

- If you enter confidential information by mistake, delete the conversation immediately
- Report to the administrator or employer, and respond according to [Security incident first response](/sns-affiliate-loop/en/2026/12/12/security-incident-first-response-checklist/)
- Change passwords and API keys as needed
- Manage logs saved on devices with reference to [File encryption](/sns-affiliate-loop/en/2026/12/12/file-encryption-checklist/)

## Summary

- Default data handling differs between consumer plans and business plans or the API
- Check the training opt-out and retention settings
- Do not input customer information, secrets or credentials
- Check facts and rights before using output
- Check unclear points with your employer and each service's official information

Also worth reading: [Organizing your AI chat history: separating what to keep, delete and export](/sns-affiliate-loop/en/2026/12/15/iteration-179-ai-chat-history/)

## References

- OpenAI "Enterprise Privacy": [Page](https://openai.com/enterprise-privacy/) (checked: 2026-12-13)
- OpenAI Help "How your data is used to improve model performance": [Page](https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance) (checked: 2026-12-13)

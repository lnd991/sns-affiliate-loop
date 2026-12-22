---
layout: post
title: "Checklist for fixing code and web pages with AI"
description: "When a non-engineer asks AI to fix code or a website, this article organizes the purpose, backup, confidential information, how to give instructions, reviewing generated code, testing, security, deploying to production, and records."
category: ai
translation_key: ai-coding-assistant-checklist
lang: en
permalink: /en/2026/12/13/ai-coding-assistant-checklist/
date: 2026-12-13 00:00:00 +0900
image: /assets/img/post-1347.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIGBC+EX10FM+5YWE+5ZEMP"
affiliate_advertiser: "BSP Design まるなげHP"
---

AI is useful for fixing small sites and explaining the causes of errors. However, publishing generated code as is can cause broken layouts or security problems. Check before and after the fix.

## 1. Decide the purpose

- What you want to do (change text, colors or layout, broken links, errors)
- Files you may touch
- Files you must not touch
- Conditions for completion

## 2. Back up

- Copy the files before the change
- Keep history if you use version control (Git)
- Make it possible to return to the published version

## 3. Remove confidential information

- API keys, passwords, private keys
- Customer data
- Internal URLs
- Remove any credentials left in the code before pasting it
- For details, see [Checklist for using AI chat safely during remote work](/sns-affiliate-loop/en/2026/12/13/ai-chat-work-safety-checklist/)

([OpenAI Enterprise Privacy](https://openai.com/enterprise-privacy/))

## 4. Make instructions specific

- The technology you use (HTML, CSS, JavaScript, WordPress, etc.)
- Current behavior
- Expected behavior
- Constraints (do not add libraries, support smartphones, etc.)
- The full error message
- The relevant part of the related file

## 5. Do not use generated code as is

- Check the meaning line by line
- Whether there is any processing that must not be deleted
- Whether it calls external services on its own
- Check the contents, not just the appearance
- Have AI explain the parts you do not understand

## 6. Test

- Whether the layout is broken
- Whether it is easy to see on a smartphone
- Whether links and forms work
- Whether characters are garbled
- Whether existing features are broken
- Check in another browser too

## 7. Check security

- Whether input values are displayed as is
- Whether passwords or keys are written in the code
- The origin and license of added libraries
- Whether unnecessary external scripts are loaded

## 8. Deploy to production

- Check in the test environment
- Apply small changes one at a time
- Check display and behavior after deployment
- Revert if there is a problem (rollback)

## 9. Record

- What changed
- The AI used and the instructions
- Who checked and when
- Problems and how they were handled

([OpenAI Terms of Use](https://openai.com/policies/terms-of-use/))

## Summary

- Decide the purpose and the range you may touch
- Back up before changing
- Do not paste credentials
- Check the meaning of generated code before using it
- Prepare tests and rollback, then deploy

## References

- OpenAI "Terms of Use": [Page](https://openai.com/policies/terms-of-use/) (checked: 2026-12-13)
- OpenAI "Enterprise Privacy": [Page](https://openai.com/enterprise-privacy/) (checked: 2026-12-13)

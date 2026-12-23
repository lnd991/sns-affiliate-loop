---
layout: post
title: "Checklist when delegating work to an AI agent"
description: "When delegating work to an AI agent, this article organizes the scope to delegate, permissions, checkpoints, input data, logs, cost, stopping and recovery, verifying output, and review."
category: ai
translation_key: ai-agent-delegation-checklist
lang: en
permalink: /en/2026/12/13/ai-agent-delegation-checklist/
date: 2026-12-13 00:00:00 +0900
image: /assets/img/post-1435.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%8E%E3%83%BC%E3%83%88%2F"
affiliate_advertiser: "楽天市場"
---

An AI agent can carry out several steps at once, such as researching, drafting and manipulating files. It is convenient, but you need to be careful about wrong operations and how information is handled. Decide the scope and permissions before delegating.

## 1. Choose the work to delegate

- Whether it only reads, only suggests, or rewrites
- Start with work that can be undone
- Do not delegate sending, purchasing, deleting or publishing, or put a human check in between

## 2. Keep permissions minimal

- Only the necessary files and folders
- Start read-only
- Do not give administrator privileges
- Do not let it operate the production environment

## 3. Decide checkpoints

- External sending
- Deleting or overwriting files
- Payment and purchase
- Publishing and posting
- Handling customer information
- Decide who checks and by what criteria

## 4. Decide the scope of input data

- Do not put in customer information
- Settings that opt out of training
- Retention period
- For details, see [the checklist for using AI chat safely at work](/sns-affiliate-loop/en/2026/12/13/ai-chat-work-safety-checklist/) and [data anonymization](/sns-affiliate-loop/en/2026/12/13/ai-data-anonymization-checklist/)

([OpenAI Enterprise Privacy](https://openai.com/enterprise-privacy/))

## 5. Keep logs

- What you instructed
- What it executed
- Files it changed
- Cost
- Errors

## 6. Limit cost and count

- Per-run limit
- Daily limit
- Alerts for overuse
- Time and count used

## 7. Stopping and recovery when it fails

- How to stop it
- Restoring from backup
- Contact if something was sent by mistake
- Who handles it

## 8. Verify the output

- Factual errors
- Numbers
- File contents
- Compare with the original data
- For details, see [the checklist for fact-checking AI output](/sns-affiliate-loop/en/2026/12/13/ai-fact-checking-checklist/)

## 9. Review regularly

- Whether delegating was appropriate
- Whether errors are increasing
- Cost-effectiveness
- Whether to widen or narrow permissions

## 10. Follow internal rules

- Tools that may be used
- How to record
- Contact in case of an incident
- For details, see [the checklist for deciding AI usage rules for remote work](/sns-affiliate-loop/en/2026/12/13/ai-workplace-rules-checklist/)
- Users are responsible for operations that happen under their own account ([OpenAI Terms of Use](https://openai.com/policies/terms-of-use/))

## Summary

- Start with work that can be undone
- Keep permissions minimal, and have a human confirm sending, deleting, purchasing and publishing
- Do not include personal information, and keep logs and costs
- Decide how to stop and recover
- Verify output and review permissions regularly

Also worth reading: [How to ask when an AI answer is too long](/sns-affiliate-loop/en/2026/12/15/iteration-177-ai-answer-too-long/), [How to split work you delegate to AI and work you do not](/sns-affiliate-loop/en/2026/12/15/iteration-185-ai-good-bad-tasks/), [Judgment on work you must not delegate to AI: criteria for deciding the scope to delegate](/sns-affiliate-loop/en/2026/12/15/iteration-181-ai-not-delegate/)

## References

- OpenAI "Enterprise Privacy": [Page](https://openai.com/enterprise-privacy/) (checked: 2026-12-13)
- OpenAI "Terms of Use": [Page](https://openai.com/policies/terms-of-use/) (checked: 2026-12-13)
- Ministry of Economy, Trade and Industry "AI Business Operator Guidelines Study Group": [Page](https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/index.html) (checked: 2026-12-13)

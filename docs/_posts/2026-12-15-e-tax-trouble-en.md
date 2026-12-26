---
layout: post
title: "Troubleshooting e-Tax — the order for narrowing down login, sending and electronic certificate errors"
description: "When you cannot log in to e-Tax, cannot send, or get an electronic certificate error, this guide organizes the order of checks and how to prepare notes before contacting support, based on the National Tax Agency's error guidance and FAQ."
category: business
translation_key: e-tax-trouble
lang: en
permalink: /en/2026/12/15/e-tax-trouble/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52244.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=e%20tax%20trouble&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Where the cause of an e-Tax problem lies — "input," "card," "communication" or "software" — changes how you handle it. Noting the on-screen message and organizing at which stage it appeared before investigating saves you from going the long way around. Here we summarize the order of narrowing things down, based on National Tax Agency guidance.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="e-Tax trouble is narrowed down in the order: note the message, check where it appeared, check the official FAQ, consult a desk">
<defs><marker id="arr-e-tax-trouble" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Message</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-e-tax-trouble)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Where shown</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-e-tax-trouble)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Official FAQ</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-e-tax-trouble)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Consult a desk</text>
</svg>
<figcaption>Think of errors as split between what you can fix yourself and what you should confirm with a support desk.</figcaption>
</figure>

## First note the message and where it appeared

Errors fall into three stages: before login, while creating data, and after sending (the "immediate notice" and "reception notice"). After sending, you may think it went through when it was not accepted. Always check the result in "Notices / Reception Notice," and if it is a "send error," read the content, correct it and send again.

If an individual logged in with only an ID and password, some messages cannot show details and additional authentication with an electronic certificate is required. Keeping the message exactly as shown on screen helps later comparison.

## When you cannot log in

When logging in with a user identification number (16 digits) and password, the password must contain at least one lowercase letter and one digit each, and the usable symbols are limited. While displaying what you entered on screen, check for these easy confusions.

- 1 (digit) vs l (lowercase L) vs I (uppercase i)
- 0 (digit) vs O (uppercase o)
- 2 (digit) vs Z (uppercase z)
- Uppercase and lowercase mixed up

If it still fails, submit a notification form for reissuing the password to your local tax office. With the My Number card method you use a four-digit user certification password, and repeated mistakes lock it. Once locked, it can be reset with the JPKI password reset app and a kiosk terminal at a convenience store or similar. For card-side preparation, [My Number card procedures checklist](/sns-affiliate-loop/en/2026/12/13/ai-mynumber-card-procedures-checklist/) is also useful.

## Sending and connection errors

When "Failed to connect to the reception system" appears, what to check changes by the error information number.

| Error information | Main place to check |
| --- | --- |
| 12029 | Internet connection and encrypted communication (TLS 1.2 support) settings |
| 12031 | Whether the connection to the server was lost, line status |
| 12045 | Reinstalling the root certificate |
| 12057 | Server certificate revocation check settings or security software |

If there is no number, check in the order of the recommended environment, shutting down and trying again, and the e-Tax software version, and reinstall if it doesn't improve. e-Tax is available 24 hours except during maintenance, but some procedures run only from 8:30 to 24:00. For thinking on avoiding the last minute before a deadline, see [Managing e-Tax deadlines](/sns-affiliate-loop/en/2026/12/15/e-tax-deadline/).

## Electronic certificate and card errors

With electronic certificate errors, distinguish whether "signature" or "user certification" is being asked for. Login uses the user certification certificate (4 digits), and electronic signatures use the signature certificate (6 to 16 alphanumeric characters). Electronic certificates have an expiration date, and once expired they must be renewed at a municipal office. Expiry or revocation is not resolved by repeating the operation.

Using a different card or the smartphone electronic certificate at login and at signing can cause errors. Once you decide how to read the card, use the same method all the way through.

## What to note before contacting support

Notes prepared before contacting a desk make the exchange shorter.

- The message displayed (as-is, including the error code)
- The stage (before login, during creation, after sending)
- e-Tax software version (menu "Help" → "Version information")
- PC OS and browser version
- How you read the card (IC card reader, smartphone)
- What you tried yourself and the result

The right desk also depends on your purpose.

- e-Tax operation or resolving errors: "e-Tax / Creation Corner Help Desk"
- Card or IC card reader setup: "My Number General Toll-Free Number"
- JPKI client software: "Public Personal Authentication Service User Help Desk"
- Return content or the processing status of sent data: tax office or telephone consultation center

Payment methods themselves are organized in [Checking tax payment methods](/sns-affiliate-loop/en/2026/12/15/tax-payment-method-check/).

## Summary

- Note messages including the error code, and after sending check the result in the reception notice
- Login problems differ between ID/password and the card's 4-digit password; for locks, check the reset method
- For connection errors, check line, root certificate, recommended environment and version in the order of the error information number
- Before contacting support, note the message, stage, version and OS

## References

- e-Tax "e-Tax Home Page": [Page](https://www.e-tax.nta.go.jp/) (checked: 2026-12-15)
- e-Tax "Frequently Asked Questions (Q&A)": [Page](https://www.e-tax.nta.go.jp/toiawase/yokuaru.htm) (checked: 2026-12-15)
- e-Tax "Error Resolution (Troubleshooting)": [Page](https://www.e-tax.nta.go.jp/toiawase/qaindex/yokuaru_09.htm) (checked: 2026-12-15)
- e-Tax "Contact Us": [Page](https://www.e-tax.nta.go.jp/toiawase/toiawase.htm) (checked: 2026-12-15)

---
layout: post
title: "When a security incident happens in remote work: first-response checklist"
description: "A practical checklist organized chronologically for three cases (a suspicious email, a lost device or documents, and a suspected account compromise): first steps to keep damage from spreading, time-based records, contacts and deadlines, and preventing recurrence."
category: network
translation_key: security-incident-first-response-checklist
lang: en
permalink: /en/2026/12/12/security-incident-first-response-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-473.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%82%BB%E3%82%AD%E3%83%A5%E3%83%AA%E3%83%86%E3%82%A3%E3%82%AD%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

In remote work, noticing something is wrong and judging on the spot tends to fall on you alone. That is exactly why you prepare to move in a fixed order instead of erasing something in a panic or continuing to use it as is. Here we organize three cases ("opened an attachment in a suspicious email", "lost a device or documents", "suspected account compromise") in chronological order.

## 1. Right after noticing: first, "don't spread it"

The first priority is not finding the cause but preventing the damage from spreading. JPCERT/CC recommends isolating systems that may be compromised from the network immediately, where possible, for investigation and preservation. To avoid erasing clues for the investigation, wait for instructions before initializing, deleting, or reinstalling.

- Opened an attachment: Do not open more links or attachments from the same email, and do not reply. Disconnect the device from the network. IPA warns that connecting a possibly infected device to the company network can spread the virus. In a Personal Information Protection Commission case, an employee working remotely opened an email with a virus and connected that PC to the company network upon coming to the office, and information is said to have leaked.
- Lost device or documents: Check whether screen lock, location, and remote control features are usable, and for documents, list what was written on them. For devices containing work data, organize whether encryption was on, how strong the lock was, and what was stored.
- Account compromise: Change the password from another device, and invalidate active sessions. Enable multi-factor authentication. IPA recommends avoiding password reuse and using multi-factor authentication.

## 2. Record: keep it on a timeline

If you rely on memory when reporting or explaining, things will not match. Keep the following in one note, in chronological order.

- Time you noticed, time you opened, time you operated
- Email subject, sender, attachment file name, URL you opened
- State of the screen (screenshot)
- Actions taken (disconnect, lock, password change) and their results
- Who you told, when, and what

Save the record somewhere other than the affected device.

## 3. Contact: order and deadlines

Alongside the record, contact in the following order.

1. The administrator or security staff at your employer or the contracting company. IPA also recommends consulting rather than deciding alone.
2. The provider of the service where a leak is suspected. Check for unauthorized logins and change the password.
3. Specialist organizations. There are JPCERT/CC incident consultation, IPA's Anshin consultation desk, and the police cybercrime consultation desk.
4. If personal information is involved, check whether reporting to the Personal Information Protection Commission is required.

The Commission requires prompt reporting once discovered. Examples of reportable cases include special-care-required personal information, risk of financial damage, leaks for improper purposes, and leaks affecting more than 1,000 people; when there is a risk of an improper purpose, there is a deadline category of within 60 days of discovery. For contacting customers and partners, decide the owner and wording early as facts are confirmed.

## 4. Preventing recurrence: eliminate causes one by one

Once the first response settles, move to a review to avoid repeating the same incident.

- Apply patches for the OS, software, and router
- Do not reuse passwords, and set up multi-factor authentication
- Take backups, and try the restore procedure once
- Decide habits to avoid opening suspicious email, and rules for connecting devices to the network
- Encrypt devices you carry out, and enforce carry-out rules
- Prepare a one-page list, even on paper, of contacts for when something is lost

Related: [Information security measures for remote work](/sns-affiliate-loop/en/2026/12/09/iteration-075-home-office-security/), [What to check before introducing a security key](/sns-affiliate-loop/en/2026/12/11/security-key-checklist/), and [PC backup and recovery for remote work](/sns-affiliate-loop/en/2026/12/09/iteration-081-home-office-backup/) are also useful.

## References

- Personal Information Protection Commission "Notes on personal information leakage incidents associated with telework": [Page](https://www.ppc.go.jp/news/careful_information/telework/) (checked: 2026-12-12)
- Personal Information Protection Commission "Response to leakage, etc., and useful resources": [Page](https://www.ppc.go.jp/personalinfo/legal/leakAction/) (checked: 2026-12-12)
- Information-technology Promotion Agency, Japan (IPA) "Everyday information security measures": [Page](https://www.ipa.go.jp/security/anshin/measures/everyday.html) (checked: 2026-12-12)
- Information-technology Promotion Agency, Japan (IPA) "Unauthorized login countermeasures special page": [Page](https://www.ipa.go.jp/security/anshin/measures/account_security.html) (checked: 2026-12-12)
- JPCERT Coordination Center "FAQ to read when hit by an intrusion ransomware attack": [Page](https://www.jpcert.or.jp/magazine/security/ransom-faq.html) (checked: 2026-12-12)

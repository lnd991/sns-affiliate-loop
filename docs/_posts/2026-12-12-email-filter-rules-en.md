---
layout: post
title: "Sorting work email: from folder design to rule order"
description: "When organizing work email with folders or labels, decide the classification first, build rules from sender domains and subject lines, and test their order and scope. Also covers the line between email you can automate and email a person should read."
category: business
translation_key: email-filter-rules
lang: en
permalink: /en/2026/12/12/email-filter-rules/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-844.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%93%E3%82%B8%E3%83%8D%E3%82%B9%E3%83%A1%E3%83%BC%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When inquiries, invoices, deliveries, and notifications all land in one inbox, the mail you need to read gets buried. Here is an order of work: decide the classification first, keep the rules narrow, and test them. This article contains affiliate advertising (product links).

## Decide the folder design first

Gmail uses "labels" and Outlook uses "folders". Gmail labels are not the same as folders (Gmail Help). Start with four broad groups.

- Clients: one per company name
- Projects: work in progress
- Administration: invoices, contracts, tax, banking
- Receipts and notifications: things that only need reading

For project names, include the year-month and the other party, like "2026_12_client-name_production", and keep the format consistent. Don't split things finely from the start; stay within 10 to 15 folders.

## Build conditions from sender domain and subject

Conditions are easiest to handle as a combination of "who from" and "words in the subject". If a client's domain is example.co.jp, combine from:(@example.co.jp) with subject:(invoice OR estimate). Subject lines vary in wording, so list every phrasing you can think of with OR.

In Gmail, try the conditions in the search box, check the results, and then click "Create filter". You can use search operators such as from:, subject:, has:attachment, and filename:pdf. In Outlook, go to Settings → Mail → Rules, create a new rule, use conditions like "From" or "Subject", and set "Move to folder" as the action.

## Avoid over-sorting

If you sort by sender alone, newsletters, automatic notifications, invoices, and replies from the same company all land in the same place. Narrow what you move, and leave the following in your inbox.

- Active projects that need a reply or a decision
- Anything about contracts, amounts, or delivery-date changes
- Messages from someone new
- Notifications about payments, banking, tax, or legal procedures
- Messages containing personal information or attachments

Leave spam filtering and deletion to the service's own features and sender blocking rather than to rules. Forwarding rules can also lead to leaks or misdelivery, so don't create them without a clear purpose. Gmail Help also notes that forwarding filters apply only to new mail. If you need to forward something, check the destination and permissions and send it a safe way. For pre-send checks, see also [the pre-send check for preventing email misdelivery](/sns-affiliate-loop/en/2026/12/12/email-misdelivery-prevention-checklist/).

## Use read, unread, and archive differently

The action for sorting isn't only "move".

- Receipts and notifications: move to a label or folder and mark as read
- Invoices and waiting-for-reply: move but keep unread, so they stay until handled
- Newsletters you only read: take them out of the inbox and archive them, and look at them by label when needed

Gmail filters can also mark as read, mark as unread, or archive, while Outlook combines "Move to folder" with "Mark as read". Leave unread anything you would stop noticing otherwise.

## Check order and test

Outlook rules apply from the top of the list down, and with "Stop processing more rules" on, only the first matching rule runs (Microsoft Help). Put specific conditions higher and broad ones lower.

After setting them up, check in this order.

1. Send yourself test mail with different subject lines and senders
2. Before applying to existing mail, check in the search results that too much isn't matched
3. For one week, check daily where things moved and what stayed unread; if something is sorted wrongly, narrow the condition or disable the rule

## If you have too many folders, use search instead

Sometimes searching is faster than hunting for "where did I file it".

- from:client.co.jp subject:invoice
- has:attachment filename:pdf newer_than:30d
- label:receipts after:2026/01/01

When searching company names, watch for spelling variations (with or without "Inc.", full-width vs half-width characters) and try the exact form that arrived. Keep your frequent searches in a note. Once a month, review the count in each folder and any rule that moves too much. Add receipt and invoice folders only around tax-return or billing season, then put them back when things calm down.

## Summary

- Decide the four groups first and keep names consistent
- Combine sender domain and subject with OR
- For important mail, only move it and leave it unread
- Start with narrow conditions and test for a week

Related reading: [Email search and folder organization tips: using labels and search conditions differently](/sns-affiliate-loop/en/2026/12/15/email-folder-organization/)

## References

- Gmail Help "Create rules to filter your emails": [Page](https://support.google.com/mail/answer/6579?hl=ja) (checked: 2026-12-12)
- Gmail Help "Create and manage labels in Gmail": [Page](https://support.google.com/mail/answer/118708?hl=ja) (checked: 2026-12-12)
- Gmail Help "Refine searches in Gmail": [Page](https://support.google.com/mail/answer/7190?hl=ja) (checked: 2026-12-12)
- Microsoft Support "Manage email messages by using rules in Outlook": [Page](https://support.microsoft.com/en-us/office/manage-email-messages-by-using-rules-c24f5dea-9465-4df4-ad17-a50704d66c59) (checked: 2026-12-12)

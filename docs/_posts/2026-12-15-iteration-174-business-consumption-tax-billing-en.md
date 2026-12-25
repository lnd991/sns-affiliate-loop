---
layout: post
title: "Displaying consumption tax on invoices — splitting by rate and rounding"
description: "How to show consumption tax on an invoice: splitting amounts and tax by rate, rounding, total-price display and registration numbers, following National Tax Agency materials."
category: business
translation_key: iteration-174-business-consumption-tax-billing
lang: en
permalink: /en/2026/12/15/iteration-174-business-consumption-tax-billing/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51030.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=business%20consumption%20tax%20billing&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Consumption tax on an invoice isn't just "multiply the total by 10%." There are cases where 8% and 10% mix, where fractions below 1 yen appear, and where how to display changes depending on whether the client is a consumer or a business. Here's the checking order when creating an invoice, following primary National Tax Agency sources.

Whether you can calculate or state certain things also depends on the contract and on whether you're a taxable or exempt business. This article covers the general procedure; for individual decisions, consult a tax accountant or the tax office.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Invoice consumption tax display: confirm the client, split by rate, calculate tax and round, recalculate the total, in that order">
<defs><marker id="arr174" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="72" text-anchor="middle" fill="#ffffff" font-size="15">1. Client, purpose</text>
<text x="90" y="92" text-anchor="middle" fill="#c7d2fe" font-size="12">Consumer or business</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr174)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="72" text-anchor="middle" fill="#ffffff" font-size="15">2. Split by rate</text>
<text x="295" y="92" text-anchor="middle" fill="#c7d2fe" font-size="12">10% and 8%</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr174)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="72" text-anchor="middle" fill="#ffffff" font-size="15">3. Tax, rounding</text>
<text x="500" y="92" text-anchor="middle" fill="#c7d2fe" font-size="12">Once per rate</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr174)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="72" text-anchor="middle" fill="#ffffff" font-size="15">4. Recheck total</text>
<text x="705" y="92" text-anchor="middle" fill="#c7d2fe" font-size="12">Addressee, reg. no.</text>
</svg>
<figcaption>After confirming the client and purpose, align the split by rate, rounding of tax amounts, and totals in that order to reduce missing entries.</figcaption>
</figure>

## Split the rules by client and purpose

First, split by who the display is for. Prices that consumers see in advance are shown tax-included (No.6902). This covers not only stores and flyers but advertising too, though it doesn't apply when no price is shown or when the price is spoken.

Invoices to business clients are checked against the qualified invoice entries. If the client is a company or a sole proprietor, this check is the main one.

## Split the amount and tax by rate

When there are 10% and 8% items, total the amounts by rate, and write the applicable rate and consumption tax for each (No.6625). Show also that items are subject to the reduced rate. Besides marking items with a symbol like "※", you may show them split by rate or issue separate invoices (No.6625). Even if everything is 10%, don't omit the applicable-rate field.

## Round once per invoice and per rate

Fractions below 1 yen are handled once per qualified invoice and per tax rate (No.6371). Rounding up, down or to nearest is your choice, but be consistent within the invoice.

Calculating consumption tax per line item, rounding each, and writing that sum in the tax field is not permitted (No.6371). Multiply each rate's subtotal by the rate, round, then total the tax by rate. If you want to know only about rounding in detail, [Checklist for rounding and consumption tax on invoices](/sns-affiliate-loop/en/2026/12/13/invoice-rounding-tax-checklist/) is also useful.

## Align tax-excluded/included and total display

You can choose whether to write the amount by rate tax-included or tax-excluded (No.6625). Either way, label unit price, subtotal, tax and total clearly, and make the calculation consistent.

| Display item | What to check |
| --- | --- |
| Amount by rate | Split 10% and 8%, state whether tax is included |
| Applicable rate | Write it on each rate's line |
| Consumption tax | Round once per rate only |
| Addressee | The recipient's name |
| Registration number | Only when you are a registered business |
| Consumer prices | Show tax-included |

## Check registration number, addressee and simplified invoices

A qualified invoice states the issuer's name and registration number, transaction date, transaction details, amount by rate and applicable rate, tax by rate, and the recipient's name (No.6625). Only registered businesses can issue qualified invoices; exempt businesses cannot (No.6498).

Retail, food service, taxi businesses and the like may be able to issue simplified invoices omitting the addressee and stating only the applicable rate or the tax amount (No.6625). For all invoice fields, the [practical checklist for invoices and the invoice system](/sns-affiliate-loop/en/2026/12/09/iteration-071-invoice-practice/) is also useful.

## Display changes for exempt and taxable businesses

How you write it changes depending on whether you're a taxable or exempt business. Exempt businesses can't issue qualified invoices, and handling for the client's input tax credit becomes an issue (No.6498). Whether you can bill an amount equivalent to consumption tax on top depends on the contract, so this article doesn't settle it. Check your category with [Checklist for deciding whether to become a consumption tax taxable business](/sns-affiliate-loop/en/2026/12/13/consumption-tax-taxable-status-checklist/), and consult a tax accountant or the tax office for individual billing.

## Summary

- For consumers, use tax-included total display; for businesses, check against the qualified invoice entries
- Split amount and tax by rate, and indicate reduced-rate items
- Round once per invoice and per rate. Don't round per line item
- For cases like invoices from exempt businesses, confirm with a tax accountant or the tax office

## References

- National Tax Agency (Japan) "No.6625: Entries on qualified invoices": [Page](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shohi/6625.htm) (checked: 2026-12-15)
- National Tax Agency (Japan) "No.6371: Fractional amounts": [Page](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shohi/6371.htm) (checked: 2026-12-15)
- National Tax Agency (Japan) "No.6902: Mandatory 'total price display'": [Page](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shohi/6902.htm) (checked: 2026-12-15)
- National Tax Agency (Japan) "No.6498: Qualified invoice retention method (invoice system)": [Page](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shohi/6498.htm) (checked: 2026-12-15)

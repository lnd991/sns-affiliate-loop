---
layout: post
title: "The basics of building a work management sheet in a spreadsheet"
description: "When you start managing remote work projects in a spreadsheet, this guide goes through column design, the one-row-per-item rule, freezing the header, using SUM, COUNTIF, and IF, data validation, sorting and filtering, and backups."
category: learn
translation_key: spreadsheet-basics-checklist
lang: en
permalink: /en/2026/12/12/spreadsheet-basics-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-870.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B01LYNYK5M/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you work from home, dates, work hours, invoice amounts, and payment status per project scatter easily. With a spreadsheet you can gather them into one table and have totals and summaries computed automatically. Here we organize the basics of building a table you can keep using without strain in a spreadsheet such as Excel or Google Sheets.

### 1. Decide the columns first

First decide what each row describes. Recommended are seven columns: date, client, project name, work content, hours, amount, status. Order the columns in input order from the left, and put the header only in the first row. Do not mix tax-included and tax-excluded amounts; if needed, add columns for "consumption tax", "withholding", and "payment date". A column for the client's invoice registration number makes later checks easier. What can be booked as expenses is organized in [Expenses for remote work](/sns-affiliate-loop/en/2026/12/09/iteration-070-home-office-expenses/).

### 2. Keep one row = one item

Even for the same project, split into separate rows if the date or work differs. Do not cram multiple pieces of information into one cell like "Company A quote 3 hours". When you total or filter later, the more the information is separated, the easier it is to summarize.

Do not use merged cells except for header decoration. Merged cells can break sorting and filtering. Prioritize one value per cell over the table's appearance.

### 3. Freeze the header row

As rows increase, you lose track of which column is which when scrolling down. Select the cell below the header row and freeze the first row with "Freeze Panes" on the View tab. In Google Sheets, use View → Freeze and specify the number of rows.

### 4. Standardize input with data validation

Making the status column a dropdown of choices like "Not started / In progress / Delivered / Paid" reduces inconsistent spelling. In Excel use "Data Validation" on the Data tab; in Google Sheets use Data → Data validation. Set the date column to date format and the amount column to number format.

### 5. Basics of SUM, COUNTIF, IF

For summaries, these three are enough at first.

- Total: =SUM(E2:E100) totals the hours or amounts in column E.
- Count: =COUNTIF(G2:G100,"Paid") counts the rows where column G is "Paid".
- Conditional: =IF(G2="Paid","Done","Not yet") shows "Done" if paid, otherwise "Not yet".

Take the range generously to the last row of the table, and extend it when you add rows. Putting formulas in a summary area outside the table rather than in data rows makes them less affected by sorting.

### 6. Sorting and filtering

After freezing the header row, select the whole table and apply a filter. Filtering by client or status lets you check only unpaid projects. Always select the whole table before sorting. Sorting with only one column selected breaks the correspondence between rows.

### 7. Backups and version management

What matters is not overwriting the original file directly. At the start of each month, duplicate it with a dated name like "2026-12_management-sheet", and keep a copy before major changes too. In the cloud you can go back to a previous state from version history. Copy it to another place once a month as well.

### 8. Where spreadsheets do not fit

Automatic invoice issuance, tax return ledgers, simultaneous editing by several people, and data over thousands of rows are safer and faster in dedicated software. Invoicing and payments especially can be done in a spreadsheet, but the more entries there are, the more time you spend searching. Pre-introduction checks are summarized in [Checklist before introducing invoice software](/sns-affiliate-loop/en/2026/12/12/freelance-invoice-software-checklist/).

### Summary

- Keep it to about seven columns and keep one row = one item, one cell = one value
- Freeze the header row and standardize status with data validation
- Start with SUM for totals, COUNTIF for counts, IF for decisions
- Select the whole table before sorting, and duplicate with a date to keep copies
- For invoicing, tax filing, and co-editing, also consider dedicated software

## References

- Microsoft "SUM function": [Page](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89) (checked: 2026-12-12)
- Microsoft "COUNTIF function": [Page](https://support.microsoft.com/en-us/office/countif-function-e0de10c6-f885-4e71-abb4-1f464816df34) (checked: 2026-12-12)
- Microsoft "IF function": [Page](https://support.microsoft.com/en-us/office/if-function-69aed7c9-4e8a-4755-a9bc-aa8bbff73be2) (checked: 2026-12-12)
- Microsoft "Freeze panes to lock rows and columns": [Page](https://support.microsoft.com/en-us/office/freeze-panes-to-lock-rows-and-columns-dab2ffc9-020d-4026-8121-67dd25f2508f) (checked: 2026-12-12)
- Google "SUM": [Page](https://support.google.com/docs/answer/3093669) (checked: 2026-12-12)
- Google "COUNTIF": [Page](https://support.google.com/docs/answer/3093480) (checked: 2026-12-12)
- Google "IF function": [Page](https://support.google.com/docs/answer/3093364) (checked: 2026-12-12)
- Google "Create a dropdown list": [Page](https://support.google.com/docs/answer/186103) (checked: 2026-12-12)
- Google "Freeze, group, hide, or merge rows and columns": [Page](https://support.google.com/docs/answer/9060449) (checked: 2026-12-12)
- Google "Sort and filter data": [Page](https://support.google.com/docs/answer/3540681) (checked: 2026-12-12)
- Google "See changes to a file": [Page](https://support.google.com/docs/answer/190843) (checked: 2026-12-12)

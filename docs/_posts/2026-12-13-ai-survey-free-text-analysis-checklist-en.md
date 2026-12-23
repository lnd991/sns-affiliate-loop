---
layout: post
title: "Checklist for classifying free-text survey answers with AI"
description: "When classifying free-text survey answers with AI, this article organizes the purpose, removing personal information, preprocessing, classification criteria, asking AI, human checking, tallying, choosing representative examples, summarizing the results, and storage and deletion."
category: ai
translation_key: ai-survey-free-text-analysis-checklist
lang: en
permalink: /en/2026/12/13/ai-survey-free-text-analysis-checklist/
date: 2026-12-13 00:00:00 +0900
image: /assets/img/post-1450.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Free-text answers contain reasons and complaints that multiple-choice questions can't capture. AI helps classify a large number of answers, but people should set the criteria and do the final check. Answers may contain personal information.

## 1. Decide the purpose

- What you want to know
- Who you will tell
- How the classification results will be used
- Whether you will look at every answer or just the trends

## 2. Decide what information is safe to give AI

- Remove names, contact details, addresses and company names
- Mask specific order numbers
- Blur events that could identify an individual
- Check that your data isn't used for training
- For details, see the [checklist for using AI chat safely](/sns-affiliate-loop/en/2026/12/13/ai-chat-work-safety-checklist/) and the [checklist for anonymizing data with AI](/sns-affiliate-loop/en/2026/12/13/ai-data-anonymization-checklist/)

## 3. Preprocess

- Remove blank and no-answer entries
- Check for duplicates
- Decide how to handle overly long answers
- Fix garbled characters
- Save the original data

## 4. Create the classification criteria

- Tentatively decide the categories
- Decide whether one answer can have multiple categories
- Provide an "Other" category
- Decide the examples that are ambiguous in advance
- For survey design, also refer to the [checklist for creating a survey with AI](/sns-affiliate-loop/en/2026/12/13/ai-survey-design-checklist/)

## 5. Ask AI

- Give it the categories and definitions
- Specify the output format (category name, reason, original text)
- Use "Other" when unsure
- Don't hand over too much at once - split it and try
- Classify a few yourself as examples

## 6. Have a person check

- Check a random sample
- Look especially at "Other"
- Note the trends in misclassification
- Fix the criteria and redo
- A person confirms the final counts

## 7. Tally

- The count per category
- Proportions
- Combining with other questions (such as satisfaction)
- Changes over time
- Consider merging small categories
- Verify AI's numbers in a spreadsheet

## 8. Choose representative examples

- Typical answers per category
- Extreme examples
- Shorten them so individuals can't be identified
- Don't publish the original text as it is

## 9. Summarize the results

- Interpret them back against the purpose
- Opinions with many responses
- Few but important opinions
- Limitations (sample bias, possible misclassification)
- Improvement proposals
- For analysis in general, also refer to the [checklist for analyzing data with AI](/sns-affiliate-loop/en/2026/12/13/ai-data-analysis-checklist/)

## 10. Decide storage and deletion

- Where the original answers are stored
- The classification results
- Retention period
- When to delete
- The scope you share
- For information on personal information protection, also check the [Personal Information Protection Commission](https://www.ppc.go.jp/personalinfo/)

## Summary

- Decide the purpose first
- Remove personal information before giving it to AI
- Create the classification criteria and examples
- A person checks part of AI's classification
- Verify the tallies, and anonymize representative examples in the summary
- Decide the retention period and deletion

## References

- Personal Information Protection Commission "Personal Information Protection": [Page](https://www.ppc.go.jp/personalinfo/) (checked: 2026-12-13)
- OpenAI "Enterprise Privacy": [Page](https://openai.com/enterprise-privacy/) (checked: 2026-12-13)

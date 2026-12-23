---
layout: post
title: "What to check when AI makes image-occlusion flashcards"
description: "When AI prepares a diagram or photo and you hide part of it to answer, this article lays out the order of checks: the area to hide, whether the answer can be guessed from the image, multiple occlusion modes, image rights, cross-checking against the original, and review after use."
category: learn
translation_key: learning-ai-flashcard-occlusion-checklist
lang: en
permalink: /en/2026/12/12/learning-ai-flashcard-occlusion-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50120-learning-ai-flashcard-occlusion-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=learning%20ai%20flashcard%20occlusion&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you have AI draft the base image and turn it into a card where you hide part of it and answer the name or position, everything from preparing the diagram to listing what to hide takes only a short time. It is also a task where misaligned hidden areas, answers that are still visible from elsewhere, and images whose orientation or count differs from the original tend to remain. Before you start, getting the basics from [what to check before making image-occlusion cards](/sns-affiliate-loop/en/2026/12/12/learning-flashcard-image-occlusion-checklist/), the handling of images from [what to check before making image flashcards](/sns-affiliate-loop/en/2026/12/12/learning-flashcard-image-checklist/), and output verification from [what to check before using an AI study assistant](/sns-affiliate-loop/en/2026/12/12/learning-ai-study-assistant-checklist/) will reduce the number of cards you have to redo. This article contains affiliate advertising (product links).

## Six things to check

| Item to check | What to look at |
| --- | --- |
| Hidden area | Does it cover only the answer? Are labels or legends left visible, giving the answer away? |
| Guessability | Can the answer be narrowed down from color, shape, position, or the neighboring name? |
| Multiple hide modes | Hide everything, or one at a time? Are regions for the same answer grouped? |
| Image rights | Have you recorded the source, author, and license? Is the modification allowed? |
| Cross-check against the original | Do the count, orientation, order, and names match the original material? |
| Review | Have you fixed cards that are too easy, too hard, or ambiguous? |

## Decide what to hide

Hide only the part that determines the answer. If the answer is a name, cover the name's text; if it's a position, cover the indicator line or the part itself. If you hide only the label and leave the line, following the line gives the answer away. Conversely, if the area is too large, you can't tell what you're supposed to answer. For shapes a rectangle can't enclose, use an ellipse or polygon, and zoom in to check that the mask doesn't spill outside the target.

## Make sure the answer can't be guessed from the image

Look at the masked image for a few seconds and see whether the answer comes to mind. Check whether color coding, shape symmetry, ordering, a remaining neighboring name, or a legend or axis label gives it away. If the same name appears elsewhere in the same figure, the answer is already out. When AI burns text into the image, the answer also tends to remain outside the masked area, so have it generate without text, or write the text yourself on the back of the card.

## Choose between the hide modes

Anki's image occlusion has "Hide All, Guess One", which hides every region and asks you to answer one at a time, and "Hide One, Guess One", which hides just one and shows the rest. The latter, with more clues, suits the early learning stage; the former suits review. If one answer spans several regions, group them into one card. Grouping unrelated regions means one wrong answer breaks the others too. If you make several cards from the same image, split them by hidden location and keep to one question per card.

## Check the image rights

As soon as you pick an image, note its URL, author, license, and the date you obtained it. Hiding part of an image counts as modification, so for NoDerivatives (ND) material or diagrams from teaching material with unclear terms, don't use them as-is: confirm permission or redraw them yourself. If credit is required, decide where to put it, such as on the back of the card or in the distributed material. AI-generated images can resemble existing works, so keep their provenance and save them under a new name instead of overwriting.

## Cross-check against the original image

Put the finished card side by side with the original material or official page. Point at each element and compare the number of parts, left-right orientation, order, color, and connections one by one. AI can fudge counts, add parts that don't exist, or flip a diagram. Check names character by character, and keep anything doubtful aside as "unverified" rather than mixing it into what you memorize.

## Review after using it

After about a week of use, sort the cards into ones you answered immediately, ones you got stuck on for lack of clues, and ones with more than one possible answer. If a card is too easy, widen the hidden area or switch to "Hide All"; if it's too hard, reduce it to one region or leave a hint line. Also check for mismatches between image and answer, and whether source notes exist, and set the next date to fix them.

## Summary

- Hide only the part that determines the answer, and zoom in to check the mask doesn't spill over
- Look at the masked image yourself and test whether color, shape, position, or legend gives the answer away
- Hide one when starting out, hide all for review. Group only regions that belong to one answer
- Record the source, author, and license, and don't use images whose modification isn't allowed
- Cross-check the count, orientation, order, and names against the original, and fix based on difficulty after use

## References

- Anki Manual "Adding/Editing (Image Occlusion)": [Page](https://docs.ankiweb.net/editing.html#image-occlusion) (checked: 2026-12-13)
- SuperMemo "Effective learning: Twenty rules of formulating knowledge": [Page](https://super-memory.com/articles/20rules.htm) (checked: 2026-12-13)
- Creative Commons "About CC Licenses": [Page](https://creativecommons.org/share-your-work/cclicenses/) (checked: 2026-12-13)

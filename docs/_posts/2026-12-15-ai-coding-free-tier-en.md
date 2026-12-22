---
layout: post
title: "Understanding AI coding free tiers — what you can do and what is missing"
description: "The free tiers of GitHub Copilot, OpenAI Codex, Claude and Gemini Code Assist, as confirmed on their official pages, organized in the order of features, usage counts, data handling, and whether to go paid."
category: ai
translation_key: ai-coding-free-tier
lang: en
permalink: /en/2026/12/15/ai-coding-free-tier/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52195.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%82%AD%E3%83%BC%E3%83%9C%E3%83%BC%E3%83%89%2F"
affiliate_advertiser: "楽天市場"
---

A "free plan" for AI coding tools doesn't mean the same thing everywhere. There are differences like code completion available but agents limited, or chat available but only automatic model selection. Here, based on what can be confirmed on the official pages of GitHub Copilot, OpenAI Codex, Claude and Gemini Code Assist, we organize how to read a free tier and what to do when it runs short. Usage counts and prices are as of December 2026 and may change.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Check a free tier in the order of features, usage counts, data handling, and whether to go paid">
<defs><marker id="arrow-ai-coding-free-tier" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Features</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-coding-free-tier)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Usage counts</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-coding-free-tier)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Data handling</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-coding-free-tier)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Decide on paid</text>
</svg>
<figcaption>Checking a free tier in the order of features, usage counts, data handling and whether to go paid keeps you from getting lost.</figcaption>
</figure>

## Read a free tier as two layers: "features" and "how often"

When looking at a free tier, first separate "what you can do" from "how many times you can do it." Even among free plans, ones with only completion, ones that go as far as chat, and ones that let an agent edit files differ in the range of work possible. How usage is counted also differs by service: per month, per day, or per five hours. On top of that come differences like whether you can choose the model or only automatic selection, and whether cloud features are available. Where to draw the line on what you delegate to AI is organized in choosing when to use AI coding.

## Free tiers that can be confirmed from official information

Here is what could be confirmed on each company's official page (as of December 2026). Specific counts change often, so check the help screen in your own environment before use.

| Tool | Basics of the free tier | What is limited |
| --- | --- | --- |
| GitHub Copilot Free | Free. Includes an allotment of GitHub AI credits | Inline completion up to 2,000 times a month. Only automatic model selection. Agents limited |
| OpenAI Codex Free | $0/month. For short coding tasks | The models and screens available are limited (GPT-6 Luna, standard speed, depending on rollout). Codex image generation is not included |
| Claude (free plan) | Chat is available. Usage limits per five hours and per week | Claude Code is not included (Pro and above) |

Some tools, like Google Cloud's Gemini Code Assist, define daily request counts per edition. The official quota page lists 6,000 for code generation and completion, 960 for chat and similar, and 1,500 for agent mode and Gemini CLI (Standard). Separate from free or paid, looking only at the usage cap doesn't tell you the character of the tool.

## How to reduce usage when you hit a limit

Hitting a limit doesn't always mean you need a paid plan right away. First, split requests smaller. Showing only the relevant part instead of a whole large file uses less. Next, open a new conversation. A long conversation re-reads its context every time, so even the same question gets heavier. If it's not urgent, wait. Reset intervals differ by service, so check the official help. Another approach is to combine tools: send light work to another tool with quota left.

## Data handling to check even on a free tier

Even on a free tier, how your input code or text is handled is not necessarily the same as on a paid plan. Even for services that say you can opt out of training use, you need to check the default settings and retention period yourself. Customer personal information, API keys, passwords, and materials that can't leave the company should be removed or replaced before sending. For organizing what you hand over, see [Preparing data for AI coding](/sns-affiliate-loop/en/2026/12/15/ai-coding-data-prep/).

## Deciding whether to upgrade to paid

Whether to upgrade depends on how often limits stop your work and whether you need features unavailable on the free tier. If the waiting happens a few times a month, reviewing how you split requests is often enough. If it stops you almost every day, weigh the price against the time you get back. For example, the official pages list Claude Pro at $20 a month (about $17 a month equivalent when paid annually) and GitHub Copilot Pro at $10 a month. Trying one month on the free tier alone before deciding makes the decision easier. For other tools' free tiers, [AI chat free tiers](/sns-affiliate-loop/en/2026/12/15/ai-chat-free-tier/) is also useful.

## Summary

- Check a free tier by separating "what you can do" from "how often"
- Usage is counted differently by service and the numbers change, so check the official help
- Long conversations and big files use more, so hand things over in small pieces
- Even on a free tier, check the training-use settings and the information you input
- Decide on upgrading by how often you're stopped and which features you need

## References

- GitHub "Plans for GitHub Copilot": [Page](https://docs.github.com/en/copilot/about-github-copilot/plans-for-github-copilot) (checked: 2026-12-15)
- OpenAI "Pricing (Codex)": [Page](https://developers.openai.com/codex/pricing) (checked: 2026-12-15)
- Anthropic "Pricing": [Page](https://www.anthropic.com/pricing) (checked: 2026-12-15)
- Google Cloud "Gemini Code Assist quotas and limits": [Page](https://developers.google.com/gemini-code-assist/resources/quotas) (checked: 2026-12-15)

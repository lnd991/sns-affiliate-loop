---
layout: post
title: "How to Use AI Coding — What to Delegate and What to Verify Yourself"
description: "Organizing which tasks to delegate to AI coding tools and which to verify personally, based on whether correctness can be confirmed. Covers choosing between completion, chat, and agent modes, four points for request prompts, and the order of checking generated code before publishing."
category: ai
translation_key: ai-coding-when-to-use
lang: en
permalink: /en/2026/12/15/ai-coding-when-to-use/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52185.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%82%AD%E3%83%BC%E3%83%9C%E3%83%BC%E3%83%89&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

AI coding tools help with tasks such as asking about code meaning, narrowing down error causes, and drafting tests. But if you delegate design policy and publish decisions with the same attitude, code that appears to work can cause problems later. This article, aimed at people working from home or side jobs touching homepages and small tools, organizes what to delegate to AI and what to verify yourself.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AI coding shifts from tasks easier to delegate to AI—understanding, drafting, testing, to publish decisions needing human verification">
<defs><marker id="arrow-ai-coding-when-to-use" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Understand</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-coding-when-to-use)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Draft</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-coding-when-to-use)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Verify with tests</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-coding-when-to-use)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Decide publish</text>
</svg>
<figcaption>Left is easier to delegate to AI; right needs human verification. Tasks like tests with clear pass/fail results can be delegated to AI and repeated.</figcaption>
</figure>

## Divide by "Can You Run and Verify?"

Code produced by AI, unlike text, can be executed to check results. Tasks with clear pass/fail verification, such as tests and builds, are areas AI can handle by repeating. Conversely, specification interpretation, authentication design, and decisions involving pricing and contracts cannot be answered by machines, so humans decide. GitHub's official Copilot documentation also explains that Copilot suits test and boilerplate creation, syntax fixes, and code explanation, but does not replace your own expertise.

## Where AI Coding Works Well

- Code explanation: Reading unfamiliar functions and configuration files
- Small fixes: Narrowing down error message causes and proposing fixes
- Test drafts: Listing normal and boundary cases
- Boilerplate: Repetitive processing, regular expressions, configuration templates

All are tasks where you can read and verify the output. First decide the purpose and acceptable scope using [Checklist for fixing code and web pages with AI](/sns-affiliate-loop/en/2026/12/13/ai-coding-assistant-checklist/), then request safely.

## Do Not Delegate Everything

- Design decisions: What to build, what structure to use
- Authentication, billing, and personal information handling
- Production environment deployment, data deletion
- License and contract decisions

These are difficult to undo if wrong, or difficult to verify correctness personally. Have AI compare proposals, but humans make the final choice. The concept of scope of delegation is summarized in [Dividing work to delegate to AI and not to delegate](/sns-affiliate-loop/en/2026/12/15/iteration-185-ai-good-bad-tasks/).

## Choosing Tools (Completion, Chat, Agent)

Even among AI coding, completion, chat, and file-editing agents suit different uses. GitHub documentation organizes that inline completion suits short code and boilerplate being written, while chat suits dialogues like "explain this code" and "output larger code and fix it." When delegating work to an agent, decide beforehand which files may be touched and which commands should be confirmed. The line between what to ask and not to ask is summarized in [How to use AI chat](/sns-affiliate-loop/en/2026/12/15/ai-chat-when-to-use/).

## Four Points to Write in Requests

1. Purpose: Expected behavior and completion conditions
2. Current state: Current behavior, full error messages, reproduction steps
3. Constraints: Files that may be touched, libraries that must not be added
4. Verification method: Tests or builds to execute

OpenAI's Codex prompting guide also recommends conveying goal, context, output, and boundaries (what must not be changed). Anthropic's Claude Code best practices emphasize conveying information AI cannot know from reading code, and providing pass/fail verification.

## Order to Check Generated Code

1. Read the diff first (what was deleted, what was added)
2. Run small-scale execution to check if the target symptom is reproduced
3. Run tests, lint, and type checks
4. Prepare a restorable state (backup or commit)

When told "tests pass," ask them to show the executed commands and results. Often reading output is faster than running verification yourself.

## Summary

- Tasks where pass/fail can be verified (explanation, small fixes, tests) suit AI
- Humans handle design, authentication, publishing, and contract decisions
- Choose completion, chat, or agent based on delegation granularity
- Include purpose, current state, constraints, and verification method in requests; verify with diffs and test results

## References

- GitHub "Best practices for using GitHub Copilot": [Page](https://docs.github.com/en/copilot/get-started/best-practices) (checked: 2026-12-15)
- GitHub "Choosing the right AI tool for your task": [Page](https://docs.github.com/en/copilot/concepts/agent-capabilities/choosing-and-delegating-agent-work/ai-tools) (checked: 2026-12-15)
- Anthropic "Best practices for Claude Code": [Page](https://code.claude.com/docs/en/best-practices) (checked: 2026-12-15)
- OpenAI "Prompting": [Page](https://developers.openai.com/codex/prompting) (checked: 2026-12-15)

---
layout: post
title: "Checks for using AI coding safely — permissions, diffs, isolated execution, rollback"
description: "Before and after having an AI coding tool write code, this article organizes the procedure for checking, in order, the permissions you grant, secrets, how to read the diff, running in an isolated place, dependencies, and how to roll back."
category: ai
translation_key: ai-coding-safety-check
lang: en
permalink: /en/2026/12/15/ai-coding-safety-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52175.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%82%AD%E3%83%BC%E3%83%9C%E3%83%BC%E3%83%89%2F"
affiliate_advertiser: "楽天市場"
---

AI coding tools can go as far as editing files directly, running commands, and adding packages. Convenient as that is, skipping checks can delete settings that must not be deleted, leak credentials, or leave dangerous code that only looks like it works. Here, for people working on small sites or tools in remote work or side jobs, are the points to check before asking and after receiving, in order.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AI coding safety checks proceed in the order of narrowing permissions, reading the diff, trying it in isolation, and keeping a rollback path">
<defs><marker id="arr-ai-coding-safety-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Narrow permissions</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-safety-check)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Read the diff</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-safety-check)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Try in isolation</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-safety-check)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Keep rollback</text>
</svg>
<figcaption>Narrow permissions before letting it write, read the diff when you receive it, check execution in an isolated place, and keep a state you can roll back from.</figcaption>
</figure>

## 1. Decide the scope you may touch and the permissions first

Before letting it edit files, decide the working directory and which files may be touched. Anthropic's Claude Code documentation explains that manual mode starts read-only, asks for approval before file edits or command execution, and that reads and writes outside the working folder trigger a confirmation. The boundary, however, is the confirmation prompt: approved shell commands can write anywhere the user's permissions allow, so look at the contents of each command. Keep Git history or a copy of the pre-change state, and use only settings that connect to external tools, such as MCP servers, whose origin you know.

## 2. Remove secrets before handing anything over

API keys, passwords, customer information, and internal URLs easily slip into code and error logs. IPA's "Security tips for AI users" also puts not telling cloud AI trade secrets first among its countermeasures. Before pasting, search for key-like strings and mask them, and replace configuration files with sample values. For organizing what you hand over, see also [Preparing data for AI coding](/sns-affiliate-loop/en/2026/12/15/ai-coding-data-prep/).

## 3. Read the returned code as a diff

GitHub's official documentation also recommends always verifying Copilot suggestions, understanding code before implementing it, and checking security and maintainability as well as features. Open the diff view and look at the following places first.

| Where to look | What to check |
| --- | --- |
| Deleted lines | Whether necessary settings or processing disappeared |
| Outbound communication | Whether there are unfamiliar URLs or sending routines |
| File reads and writes | Whether it touches anything outside the working folder |
| Dynamic execution | Whether there is eval or command execution from strings |
| Dependency packages | The origin and purpose of added libraries |

OWASP's Top 10 for LLM applications also lists using AI output without validating it (LLM05), giving AI more permissions than needed (LLM06), and risks via dependency packages (LLM03). For parts you don't understand, have the AI explain them before running anything.

## 4. Check execution in an isolated place

Prepare checks with automatic pass/fail results, such as tests, lint, and type checks, and record the commands you ran and their results. Code that connects to a database or external service should be tried first with dummy data or in an isolated environment. Anthropic's documentation also recommends not handing over untrusted content as-is, confirming changes to important files, and running scripts in a virtual machine. If a sandbox (an execution environment that restricts file and network access) is available, enable it before trying things.

## 5. Check dependencies and licenses

For added libraries, check whether they aren't a similarly named different thing, along with their origin, license, and update status. GitHub's documentation mentions that checks can be automated with tools like lint, code scanning, and IP scanning, and that similarity to existing public code can also be checked. Whether to accept a suggestion similar to public code is a decision to make after setting your project's policy.

## 6. Keep a rollback state before applying

Commit changes in small pieces and keep a branch. If there is a problem, roll back from history and record what you rolled back. Leaving a record of who asked which AI for what and which command confirmed it lets you trace the cause later. For deciding what to delegate, see also choosing when to use AI coding, and for the overall workflow, the [checklist for fixing code and web pages with AI](/sns-affiliate-loop/en/2026/12/13/ai-coding-assistant-checklist/).

## Summary

- Narrow the working folder and permissions, and look at the contents of commands you approve
- Remove secrets before handing anything over
- Read suggestions as diffs and watch for deletions, communication, dynamic execution, and added dependencies
- Check with tests and an isolated environment, and record commands and results
- Commit in small pieces and prepare a rollback path before applying

## References

- GitHub "Best practices for using GitHub Copilot": [Page](https://docs.github.com/en/copilot/using-github-copilot/best-practices-for-using-github-copilot) (checked: 2026-12-15)
- OWASP "Top 10 for LLM Applications 2025": [Page](https://genai.owasp.org/llm-top-10/) (checked: 2026-12-15)
- IPA "Security tips for AI users": [Page](https://www.ipa.go.jp/digital/ai/security/ai_security_tips.html) (checked: 2026-12-15)
- Anthropic "Claude Code Security": [Page](https://code.claude.com/docs/en/security) (checked: 2026-12-15)

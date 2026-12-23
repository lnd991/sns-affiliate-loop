---
layout: post
title: "Preparing data for AI coding — narrow the goal, remove secrets, hand it over in a verifiable form"
description: "Before giving code or errors to an AI coding tool, this article organizes the procedure: narrow the goal and the definition of done to one, pick only the relevant files, remove secrets, shape it into something reproducible, and finally check the diff and tests."
category: ai
translation_key: ai-coding-data-prep
lang: en
permalink: /en/2026/12/15/ai-coding-data-prep/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52190.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%82%AD%E3%83%BC%E3%83%9C%E3%83%BC%E3%83%89&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

In AI coding, the state of the data you hand over changes the result more than how clever your prompt is. Handing over unrelated files, stale errors, or production secrets sends the answer off track and adds checking work. GitHub's official Copilot documentation also recommends opening relevant files and closing unrelated ones, and giving concrete examples. Here are five steps for preparing code before handing it over.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Prepare data for AI coding in the order of goal, relevant code, removing secrets, reproducible form, and verification">
<defs><marker id="arr-ai-coding-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="73" text-anchor="middle" fill="#ffffff" font-size="14">Goal</text>
<text x="80" y="92" text-anchor="middle" fill="#c7d2fe" font-size="12">Define done</text>
<path d="M150 75H168" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-data-prep)"/>
<rect x="170" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="240" y="73" text-anchor="middle" fill="#ffffff" font-size="14">Relevant code</text>
<text x="240" y="92" text-anchor="middle" fill="#c7d2fe" font-size="12">Narrow it down</text>
<path d="M310 75H328" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-data-prep)"/>
<rect x="330" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="400" y="73" text-anchor="middle" fill="#ffffff" font-size="14">Secrets</text>
<text x="400" y="92" text-anchor="middle" fill="#c7d2fe" font-size="12">Remove first</text>
<path d="M470 75H488" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-data-prep)"/>
<rect x="490" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="560" y="73" text-anchor="middle" fill="#ffffff" font-size="14">Align the shape</text>
<text x="560" y="92" text-anchor="middle" fill="#c7d2fe" font-size="12">Smallest reproduction</text>
<path d="M630 75H648" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-data-prep)"/>
<rect x="650" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="720" y="73" text-anchor="middle" fill="#ffffff" font-size="14">Verify</text>
<text x="720" y="92" text-anchor="middle" fill="#c7d2fe" font-size="12">Diff and tests</text>
</svg>
<figcaption>Decide the goal, then pick the code, remove secrets, align the shape, and finally check with the diff and tests.</figcaption>
</figure>

## Decide the goal and "what done looks like" in one sentence

Narrow what you want fixed to one thing. Instead of a vague "fix the login bug," write the target, symptom and definition of done, like "login fails after the session expires. Check token refresh in src/auth/, write one failing test, then fix it." Claude Code's official guide also recommends stating the file name, the symptom, and the condition for judging it "fixed" up front. Deciding the output shape (diff only, tests included) also makes checking easier. For handing over assumptions, the [guide on asking AI to share context](/sns-affiliate-loop/en/2026/12/15/iteration-183-ai-share-context/) is also useful.

## Hand over only the relevant files

Narrow to the files relevant to this change, not the whole repository. GitHub's documentation recommends "open relevant files and close unrelated ones" when using completions. In chat, you can also choose files with @, or hand over only the configuration files. Splitting the request into exploration, fixing, and testing makes the context less likely to get mixed up along the way. The idea of narrowing what you hand over also connects to [Preparing data to hand to AI chat](/sns-affiliate-loop/en/2026/12/15/ai-chat-data-prep/).

## Remove secrets and personal information first

Before handing over code, check that .env files, API keys, connection strings, and logs containing customer information aren't mixed in. Replace values with dummies and make the code a minimal reproduction. OWASP's Top 10 for LLM applications also lists sensitive information disclosure (LLM02) and prompt injection (LLM01). READMEs and code taken from outside can contain instructions aimed at the AI, so treat what you hand over as "data" and don't let it be executed as-is.

## Shape it into the smallest reproducible form

When asking about an error, hand over the smallest working code and the full, unedited error message. Filling in the following table before pasting makes omissions easier to notice.

| What to hand over | Example | Why it's needed |
| --- | --- | --- |
| Goal and definition of done | Fix the 1-yen discrepancy in the total | Keeps the discussion on what to fix |
| Reproduction steps | The command you ran and the input data | Lets the symptom be tried under the same conditions |
| Full error | The whole stack trace | Reduces guesswork |
| Expected and actual values | Expected 1200 yen, actual 1199 | Gives a basis for comparison |
| Environment | OS, language version, package manager | Isolates compatibility issues |
| What you tried | Settings you changed and the results | Avoids repeating the same attempts |

## Check the returned diff with tests

Read the diff of the returned code, and check it by running tests, type checks, and lint. Claude Code's guide recommends preparing checks the AI can use to judge pass/fail itself (tests, build exit codes). Asking for the commands you ran and their output, not just the words "all tests passed," speeds up checking. When moving to another task, start a new conversation or use /clear to switch context, and briefly record what you handed over and what came back. Thinking on the scope to delegate is organized in choosing when to use AI coding.

## Summary

- Narrow the goal, target and definition of done to one sentence before handing it over
- Open only the relevant files and close unrelated ones
- Replace secrets and personal information with dummies and remove them
- Include the error unedited, with reproduction steps and expected/actual values
- Check the response with the diff, tests, and execution results

## References

- GitHub Docs "Best practices for using GitHub Copilot": [Page](https://docs.github.com/en/copilot/using-github-copilot/best-practices-for-using-github-copilot) (checked: 2026-12-15)
- GitHub Docs "Prompt engineering for GitHub Copilot": [Page](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering) (checked: 2026-12-15)
- Anthropic "Best practices for Claude Code": [Page](https://code.claude.com/docs/en/best-practices) (checked: 2026-12-15)
- OWASP "LLM Top 10": [Page](https://genai.owasp.org/llm-top-10/) (checked: 2026-12-15)

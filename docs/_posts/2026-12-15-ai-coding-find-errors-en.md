---
layout: post
title: "Finding mistakes in AI coding — flushing out errors in working code with diffs and tests"
description: "Code written by AI coding tools is not necessarily correct just because it runs. This article organizes the procedure: decide where to suspect, read the diff, add boundary tests, and check dependencies and execution results."
category: ai
translation_key: ai-coding-find-errors
lang: en
permalink: /en/2026/12/15/ai-coding-find-errors/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52200.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%82%AD%E3%83%BC%E3%83%9C%E3%83%BC%E3%83%89%2F"
affiliate_advertiser: "楽天市場"
---

Code written by AI coding tools sometimes runs without errors. But running and being correct are different. Errors that only show up under certain conditions, accept dangerous input, or pass tests without actually checking anything can be invisible just from running it. GitHub's official documentation also says Copilot is a tool that can make mistakes, and recommends always verifying suggestions, understanding code before implementing it, and checking security and maintainability as well as features (checked: 2026-12-15). Here is the order for finding mistakes in AI-written code.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Finding AI coding mistakes proceeds in the order of deciding where to suspect, reading the diff, probing with tests, and checking dependencies and execution">
<defs><marker id="arr-ai-coding-find-errors" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Where to suspect</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-find-errors)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Read the diff</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-find-errors)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Probe with tests</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-find-errors)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Dependencies & run</text>
</svg>
<figcaption>Verify not by how natural it looks, but in the order of where to suspect, the diff, tests, and execution results.</figcaption>
</figure>

## Running doesn't mean correct

Generative AI keeps producing plausible-looking code. Variable names and syntax look natural, so mistakes are hard to notice just by reading. Especially dangerous is code that runs but means something different. Writing the expected behavior as prose and tests first lets you judge away from surface naturalness.

## First decide where to suspect

Reading everything with the same zeal tires you out and makes you miss the crucial parts. Narrow where to look from the following symptoms.

| Symptom you see | Common mistake | How to check |
| --- | --- | --- |
| Unknown functions or arguments | Outdated API or nonexistent library | Match names and arguments against the official reference |
| Crashes on edge input | Off-by-one boundaries, empty arrays or null | Try 0, 1, and maximum inputs |
| Stops without an error | Swallowed exceptions, ignored return values | Give failing input and see if it surfaces |
| Runs but is dangerous | Insufficient input validation, hardcoded secrets | Trace external input backwards, search for key-like strings |
| Tests pass | Tests that just mirror the implementation | Insert a deliberate error and check the test fails |

## Read the diff in small pieces

Don't accept a suggestion all at once; read it as a diff. GitHub's documentation recommends understanding suggested code before implementing it and carefully checking features, security, readability, and maintainability. Deleted lines, outbound communication, file reads and writes, input validation, and added dependencies are worth looking at with priority. For parts you don't understand, have the AI explain them before running anything. Checks involving permissions and isolated execution are summarized in [Checks for using AI coding safely](/sns-affiliate-loop/en/2026/12/15/ai-coding-safety-check/).

## Probe boundaries and failures with tests

First reproduce the bug you want fixed with a short test. Confirm it fails before the fix, and see it pass after. Next, add tests not only for the happy path but for 0, 1, the maximum, empty strings, null, and unauthorized input. Even if more tests pass, tests that merely mirror the implementation will miss mistakes. Deliberately breaking one line and checking whether the test fails shows how weak the tests themselves are.

## Check execution results and dependencies

Run the commands and record the results as they are. OWASP's Top 10 for LLM applications lists using AI output without validating it (LLM05), giving AI more permissions than needed (LLM06), and risks via dependency packages (LLM03). For added libraries, check whether they aren't a similarly named different thing, along with their origin, license, and update status. Anthropic's documentation also says it is the user's responsibility to check suggested code and commands before approving them.

## Record the mistakes you find and roll them back

When you find a mistake, leave the reproduction conditions, expected behavior, and actual behavior one line at a time. Commit fixes in small pieces, and if you keep a branch you can roll back if something is wrong. Leaving a record of which AI, what instruction, and which command you checked with also helps avoid the same failure later. For deciding what to delegate, see also choosing when to use AI coding, and for the overall workflow, the [checklist for fixing code and web pages with AI](/sns-affiliate-loop/en/2026/12/13/ai-coding-assistant-checklist/).

## Summary

- Separate running from correct, and turn the expected behavior into tests first
- Suspect nonexistent APIs, boundaries, swallowed exceptions, input validation, and thin tests
- Read the diff in small pieces and pay attention to deletions, communication, and added dependencies
- Check the origin and license of added dependencies, and read commands before running them
- Record found errors with reproduction conditions, and fix them in a rollback-able state

## References

- GitHub "Best practices for using GitHub Copilot": [Page](https://docs.github.com/en/copilot/using-github-copilot/best-practices-for-using-github-copilot) (checked: 2026-12-15)
- OWASP "Top 10 for LLM Applications 2025": [Page](https://genai.owasp.org/llm-top-10/) (checked: 2026-12-15)
- Anthropic "Claude Code Security": [Page](https://code.claude.com/docs/en/security) (checked: 2026-12-15)

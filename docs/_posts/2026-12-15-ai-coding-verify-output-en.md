---
layout: post
title: "Verifying AI coding output — checking working, correct and safe separately"
description: "This article organizes the procedure for verifying AI-generated code in the order of reading the diff, running it in an isolated environment, tests, checking dependency packages, and how to roll back. It is a checklist for not publishing code that merely looks like it works."
category: ai
translation_key: ai-coding-verify-output
lang: en
permalink: /en/2026/12/15/ai-coding-verify-output/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52180.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%82%AD%E3%83%BC%E3%83%9C%E3%83%BC%E3%83%89%2F"
affiliate_advertiser: "楽天市場"
---

Code written by AI often "just runs." The syntax passes, the screen displays, no error appears. But running, doing what you asked, and being safe are separate checks. OWASP lists insufficient validation before passing AI output to downstream systems as "Improper Output Handling," and plausible misinformation and overtrust in it as "Misinformation." Here, for people fixing small sites or tools in remote work or side jobs, is the order for checking generated code before publishing it.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Verify AI-generated code in the order of reading the diff, running it in isolation, hardening with tests, checking dependencies, and keeping a rollback path">
<defs><marker id="arr-ai-coding-verify-output" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="75" y="82" text-anchor="middle" fill="#ffffff" font-size="13">1. Read the diff</text>
<path d="M145 75H155" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-verify-output)"/>
<rect x="160" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="225" y="82" text-anchor="middle" fill="#ffffff" font-size="13">2. Run isolated</text>
<path d="M295 75H305" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-verify-output)"/>
<rect x="310" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="375" y="82" text-anchor="middle" fill="#ffffff" font-size="13">3. Harden with tests</text>
<path d="M445 75H455" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-verify-output)"/>
<rect x="460" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="525" y="82" text-anchor="middle" fill="#ffffff" font-size="13">4. Check dependencies</text>
<path d="M595 75H605" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-verify-output)"/>
<rect x="610" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="675" y="82" text-anchor="middle" fill="#ffffff" font-size="13">5. Keep rollback</text>
</svg>
<figcaption>Start checking with "read the diff," and end by keeping a state you can roll back to.</figcaption>
</figure>

## Check working, correct and safe separately

When looking at generated code, trying to do everything in one check leaves something out. Split it into the following three and check each a different way.

| What you want to know | Common oversight | How to check |
| --- | --- | --- |
| Does it run? | Judging success just because no error appeared | Rerun the same steps and open the result yourself |
| Is it correct? | Unrequested changes mixed in | Read the diff and match it against the requirements line by line |
| Is it safe? | Missing input validation or secret handling | Suspect the input, and check credentials and permissions |

## Read the diff first

Before running the code as-is, read the list of changed files and the diff. Look at whether unrequested files changed, whether existing settings or lines disappeared, whether debug output or commented-out code remains, and whether key- or password-like strings are included. If the diff is too large to read, don't take it all at once; ask again split by feature. Permissions and secret handling are covered in detail in [Checks for using AI coding safely](/sns-affiliate-loop/en/2026/12/15/ai-coding-safety-check/).

## Run it in an isolated place

When running to check, prepare a place that doesn't connect to the production database or real customer data: a working copy, dummy data, or a network-disconnected environment if needed. For commands that delete or overwrite, don't run them as-is; display what will be deleted first, or take a backup before running. "No error appeared" is not proof it worked correctly. Open the output yourself and check it.

## Tests: confirm that they fail

When you have AI write the tests too, you can end up with tests that merely match the implementation. Tests that pass with an empty body, or that always return the same answer, are no comfort. Have it write not only normal input but empty values, abnormal values, boundary values, and unauthorized cases, and once confirm that deliberately breaking the implementation makes the test fail. Don't end the check by looking only at coverage numbers.

## Dependencies: check existence and origin

AI sometimes suggests nonexistent package names in the same tone as real ones. OWASP also explains the danger that malicious packages are published targeting such look-alike names. For a package you're told to add, check the name, author, license and update history in the official registry, and see whether it conflicts with the version recorded in the lock file. For source-checking in general, see also [Verifying AI chat output](/sns-affiliate-loop/en/2026/12/15/ai-chat-verify-output/).

## Accept it in a rollback-able state

Finally, make it possible to roll back if a problem is found. Commit changes separately per feature, and record the request text and the returned code. Trying the rollback steps once before moving on lets you fix things with confidence. Detailed check items are gathered in the [checklist for fixing code and web pages with AI](/sns-affiliate-loop/en/2026/12/13/ai-coding-assistant-checklist/).

## Summary

- Check AI code separately for "runs," "correct," and "safe"
- Run in an isolated place, and confirm tests fail when they should
- Verify the existence and origin of dependencies in the official registry, and keep a rollback path

## References

- OWASP "LLM05:2025 Improper Output Handling": [Page](https://genai.owasp.org/llmrisk/llm052025-improper-output-handling/) (checked: 2026-12-15)
- OWASP "LLM09:2025 Misinformation": [Page](https://genai.owasp.org/llmrisk/llm092025-misinformation/) (checked: 2026-12-15)
- GitHub Docs "Application card: GitHub Copilot inline suggestions": [Page](https://docs.github.com/en/copilot/responsible-use-of-github-copilot-features/responsible-use-of-github-copilot-code-completion) (checked: 2026-12-15)

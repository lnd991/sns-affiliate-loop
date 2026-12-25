---
layout: post
title: "When printing is slow — check the queue, connection and settings in that order"
description: "When printing is slow, here is how to narrow it down in order: the print job queue, the printer's connection and status, print settings, and causes on the app side, based on Microsoft's official support pages."
category: device
translation_key: printer-printing-slow
lang: en
permalink: /en/2026/12/15/printer-printing-slow/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54023.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=printer%20printing%20slow&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When pressing print takes a long time to produce a page, the cause may not be the printer alone: stuck print jobs, the connection, settings and app-side factors can all stack up. Rather than suspecting parts or the printer right away, narrow down where the waiting happens, in order.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When printing is slow, check in the order of queue, connection and status, print settings, and the app side">
<defs><marker id="arr54023" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Check queue</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54023)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Connection &amp; status</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54023)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Print settings</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54023)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. App side</text>
</svg>
<figcaption>Telling where it is waiting makes it easier to narrow down what to fix.</figcaption>
</figure>

## Checking whether print jobs are piling up in the queue

First open the print queue and check whether earlier jobs are stuck or the current job is paused. Microsoft Support has a page for when print jobs get stuck in the queue, as well as troubleshooting for slow printing. If an old job sits in front, a new print waits behind it too. When canceling unneeded jobs, check first that they are not jobs for another shared printer. Empty the queue, print just one item again, and see whether the wait changes.

## Checking the printer's status and connection

Next, check the printer's power, error display and paper, and whether it shows as offline. Microsoft Support's "Fix printer connection and printing problems in Windows" walks through checking the connection and whether the printer is recognized. For a wired connection, check the cable; for wireless, that it is on the same network. Whether you just touched a cable or network device is also a clue. If the printer shows an error, clear it before printing.

## Checking print settings and the paper combination

In the print dialog, check the selected printer, number of copies, color or monochrome, and whether the paper size matches the actual paper. If settings do not match reality, printing may start but checking the result and reprinting take longer. Microsoft's slow-printing page also includes reviewing settings as part of narrowing down. Start by printing one ordinary page of text with the default settings, and compare the problem file under the same conditions. If you change settings, note what you changed so you can restore them.

## Narrowing down app-side factors

Print one page from another app with the same printer and compare. If another app is fast but a particular app is slow, the cause is more likely in that app or file. Microsoft Support also has pages dealing with printing problems per app, such as Word and Excel. Basic steps like reopening the file, restarting the app, or checking the page count in print preview can change the wait. Only if every app is equally slow should you strongly suspect the printer side.

## Narrowing down from the symptoms

| Symptom | Suspect | What to check |
| --- | --- | --- |
| No reaction right after pressing | Queue, app | Stuck jobs, restart the app |
| First page slow, then fast | Startup and settings | Power state, one-page print with defaults |
| Equally slow on every page | Connection, settings | Connection status, copies and paper settings |
| Slow only in a particular app | App, file | One-page print from another app under the same conditions |

## Summary

- First check whether old jobs remain in the queue, then print just one item again
- Check power, error display, offline status and connection target in order
- Match printer selection, copies, color and paper size settings to reality
- Compare with another app to narrow it to the app side or the printer side before fixing

For color and image quality checks, see also [Checking when printer colors shift or look off](/sns-affiliate-loop/en/2026/12/15/printer-color-shift/), and for reviewing your peripherals overall, [Choosing peripherals for working from home](/sns-affiliate-loop/en/2026/12/09/iteration-105-home-office-peripherals/).

## References

- Microsoft Support "Troubleshoot slow printing issues in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/printer/troubleshoot-slow-printing-issues-in-windows) (checked: 2026-12-15)
- Microsoft Support "Fix printer connection and printing problems in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-connection-and-printing-problems-in-windows) (checked: 2026-12-15)
- Microsoft Support "Fix print job stuck in queue errors in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/printer/fix-print-job-stuck-in-queue-errors-in-windows) (checked: 2026-12-15)

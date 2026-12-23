---
layout: post
title: "Organizing data before letting go of a USB drive — back up, verify, then erase"
description: "Before disposing of or giving away a USB drive, this guide covers inventorying the contents, backing up needed data and verifying the restore, and choosing an erase method."
category: device
translation_key: usb-memory-before-disposal
lang: en
permalink: /en/2026/12/15/usb-memory-before-disposal/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56006.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB%E3%83%A1%E3%83%A2%E3%83%AA&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

USB drives are small, and several tend to pile up at the back of a drawer. If you let one go without remembering what's on it — work PDFs, invoices, password notes — it's you who will be stuck later. In every case, proceed in the order of "know the contents → take out what you keep → erase."

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Before letting go of a USB drive, proceed in the order of inventory, backup of what you need, verifying the restore, and erasing">
<defs><marker id="arrUsbMemoryBeforeDisposal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Inventory</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrUsbMemoryBeforeDisposal)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Back up needed</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrUsbMemoryBeforeDisposal)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Verify restore</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrUsbMemoryBeforeDisposal)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Erase &amp; let go</text>
</svg>
<figcaption>Before letting it go, organize it in four stages: look, keep, verify, erase.</figcaption>
</figure>

## First take inventory of the contents

Open the USB drive in Explorer and look at the folder structure and modified dates. Showing hidden files too reduces oversights. Don't judge by file name alone; check old versions, same-name files with different extensions, and backup ZIPs as well. Don't open .exe files of unknown origin; check them with security software.

## Back up the data you need and verify you can restore it

Copy the data you keep to two places: a working folder on the PC and a backup destination. After copying, compare the file count and total size, and open representative files to confirm they can be read. Common failures include moving only part of a folder, not writing down a ZIP's password, and misjudging the file type because extensions were hidden. How to think about PC backups is organized in [PC backup and recovery for working from home](/sns-affiliate-loop/en/2026/12/09/iteration-081-home-office-backup/).

## Choose the strength of the erase

"Delete" and "erase" are different things. Choose from the table below based on why you are letting it go.

| Method | What happens | Suitable for |
| --- | --- | --- |
| Delete | Disappears from the list | Temporary tidying. Don't make it the last step before letting go |
| Quick format | Erases file management info. Doesn't overwrite contents | Reuse where remaining data is okay |
| Overwrite format | Fills sectors with zeros, repeating overwrite if needed | Before giving away, selling or discarding |
| Encryption | Makes contents hard to read | Everyday protection. Not a substitute for erasing |
| Physical destruction | Destroys the medium itself | When it is broken and can't be erased |

NIST defines media sanitization as a process that makes the target data inaccessible at the expected level of effort. In Microsoft's documentation, /Q only deletes the file table and root directory, and overwriting is done with /P. Before letting it go, consider overwriting or physical destruction. USB drives are not covered by Windows "Device encryption", so use BitLocker To Go if you want encryption, but encryption is not a substitute for erasing.

## Example of erasing in Windows

Use a command prompt with administrator privileges. First check the drive letter and capacity in Explorer, and make sure not to erase a drive other than the USB drive. If it isn't visible, check [isolating when a USB device isn't recognized](/sns-affiliate-loop/en/2026/12/15/usb-device-not-recognized/) first.

```
format X: /P:1
```

X is the USB drive's drive letter. /P fills all sectors with zeros and then overwrites them the specified number of times with random data. In Microsoft's documentation, /P is ignored when /Q (quick) is specified. diskpart's clean deletes all partitions and formatting on the selected disk. Check the capacity with list disk, select the target with select disk, then run it. Afterward, unplug and reinsert it and confirm it is empty.

If it is so broken that it can't be read or written, consider physical destruction or recycling rather than erasing, and choose a method that won't injure you. Collection categories differ by municipality, so check the guidance where you live. Company devices and business data should follow company procedure rather than being disposed of yourself.

## Checklist before letting go

- Listed the contents and checked hidden files too
- Backed up needed data to two places and confirmed it opens and reads
- Managed passwords for password-protected files as well
- Didn't stop at a quick format
- Confirmed the drive letter before erasing
- Following company procedure for company devices and data

## Summary

- Before letting go, proceed in the order: inventory → back up → verify restore → erase
- Quick format doesn't overwrite the contents. Erase with /P or physical destruction
- If it can't be erased, or for company devices, follow collection or company procedure

Also worth reading: [organizing data before letting go of an external SSD in the order move, verify, erase](/sns-affiliate-loop/en/2026/12/15/external-ssd-before-disposal/), and [organizing data before letting go of a laptop in the order back up, sign out, erase](/sns-affiliate-loop/en/2026/12/15/laptop-before-disposal/)

## References

- NIST "SP 800-88 Rev. 2 Guidelines for Media Sanitization": [Page](https://csrc.nist.gov/pubs/sp/800/88/r2/final) (checked: 2026-12-15)
- Microsoft "diskpart": [Page](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/diskpart) (checked: 2026-12-15)
- Microsoft "format": [Page](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/format) (checked: 2026-12-15)
- Microsoft "BitLocker device encryption": [Page](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/) (checked: 2026-12-15)

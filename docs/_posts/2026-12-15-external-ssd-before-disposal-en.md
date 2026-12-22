---
layout: post
title: "Organizing data before letting go of an external SSD — proceed in the order move, verify, erase"
description: "Usable whether selling, transferring or disposing: this procedure inventories an external SSD's contents, detaches it from sync and backup, verifies the copy, and then erases it."
category: device
translation_key: external-ssd-before-disposal
lang: en
permalink: /en/2026/12/15/external-ssd-before-disposal/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52024.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E5%A4%96%E4%BB%98%E3%81%91SSD&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

An external SSD is a device whose roles easily overlap: photos, work data, backups. Whether you sell it, transfer it, dispose of it or return it, the order is the same: move, verify, erase. Let it go only after confirming that what shouldn't remain doesn't.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Checking before letting go of an external SSD proceeds in the order: inventory, detach, copy, verify, erase">
<defs><marker id="arr-extssd-disposal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Inventory</text>
<path d="M155 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-extssd-disposal)"/>
<rect x="172" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="242" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Detach</text>
<path d="M317 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-extssd-disposal)"/>
<rect x="334" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="404" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Copy</text>
<path d="M479 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-extssd-disposal)"/>
<rect x="496" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="566" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Verify</text>
<path d="M641 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-extssd-disposal)"/>
<rect x="658" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="728" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Erase</text>
</svg>
<figcaption>Erasing is the last step. Keep the original drive as is until you have verified the moved data.</figcaption>
</figure>

## What you need changes with how you let it go

The measures change depending on whether you keep it or someone else gets it. If the drive works normally you can erase it with software, but if it isn't recognized or can't be written to, you need another means.

| How you let it go | What to watch | Minimum work |
| --- | --- | --- |
| Keep it yourself | Contents become unknown | Inventory and label |
| Transfer | Others will see it | Migration and initialization |
| Sell or trade in | It may be read | Erase and check operation |
| Dispose or collect | Cannot erase if broken | Consult the desk |
| Return a rental | Contract conditions | Keep an erasure record |

When preparing the migration destination, see [Pre-installation check for an external SSD](/sns-affiliate-loop/en/2026/12/11/external-ssd-checklist/).

## First inventory the contents

Make a list of the contents, and save the list somewhere other than the drive you are letting go. Check places you don't usually see: the recycle bin ($RECYCLE.BIN), System Volume Information, macOS .Trash and so on. Files merely moved to the recycle bin are still there. If you used Windows, look at Windows.old and app caches too. Also check that customer data, tax return documents and password notes aren't mixed in.

## Detach from sync and backup

Cloud sync and backup apps may be using the external drive as a sync source or destination. Remove it from their settings and close the apps before erasing. Erasing while they run risks the emptied folder state being reflected to the cloud. Erasing a backup destination loses the copy of the original data too.

## A copy is only complete when verified

The copy destination must be a different physical device from the drive you are letting go.

- Copy while preserving the folder structure
- Files with long path names may fail to copy; check error messages without closing them
- After copying, compare file counts and total size
- Actually open a few invoices, photos and videos
- Keep important data in two places ([PC backup for working from home](/sns-affiliate-loop/en/2026/12/09/iteration-081-home-office-backup/))

If there is a difference, stop before erasing.

## Erasing an SSD

A quick format only erases the index; the data area remains. SSDs have wear-leveling that spreads writes, so overwrite tools may not reach every area. NIST's guideline (SP 800-88) defines media sanitization as "making data inaccessible for a given level of effort," and lists cryptographic erasure and secure erase as methods.

- If it was encrypted: delete the partition and destroy the recovery key too
- If it works normally: use the manufacturer's management tool or support page erase feature, after confirming the target device
- On Windows: select the target disk in diskpart, run clean to delete partitions and format information, then create a new partition and format it. Administrator rights are required, and the wrong disk number erases another drive
- On failure: consult the manufacturer's collection desk or a data erasure service
- After erasing, reconnect it and confirm it is empty

BitLocker To Go is a mechanism for encrypting removable drives such as USB sticks, SD cards and external hard disks, and Microsoft explains it helps protect data when disposing of or reusing them.

## Records to keep after letting it go

Keep the date, model and serial number, erasure method and the result screen. If customer data was on it, check the contract and retention conditions, and report if needed. Update the ledger, device registration, password manager entries and the case label too. The overall picture of disposal is summarized in [Safe disposal of information and unsharing for remote work](/sns-affiliate-loop/en/2026/12/12/secure-disposal-for-remote-work/).

## Summary

- The order is move, verify, erase
- Start with an inventory and a check of hidden folders and the recycle bin
- Remove sync and backup settings before erasing
- Verify the copy by count, size and whether files open, and choose the erase method including destroying the encryption key

Also worth reading: [Organizing data before letting go of an external HDD — confirm the backup before erasing](/sns-affiliate-loop/en/2026/12/15/external-hdd-before-disposal/)

## References

- NIST "SP 800-88 Rev. 2, Guidelines for Media Sanitization": [Page](https://csrc.nist.gov/pubs/sp/800/88/r2/final) (checked: 2026-12-15)
- Microsoft Learn "diskpart": [Page](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/diskpart) (checked: 2026-12-15)
- Microsoft Learn "Device Encryption with BitLocker": [Page](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/data-protection/bitlocker/) (checked: 2026-12-15)

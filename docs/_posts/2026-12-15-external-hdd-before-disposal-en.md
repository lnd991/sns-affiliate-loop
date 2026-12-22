---
layout: post
title: "Organizing data before letting go of an external HDD — confirm the backup before erasing"
description: "Before selling, transferring or disposing of an external HDD, this procedure inventories its contents, detaches it from backups and sync, completes evacuation and health checks, and only then erases it."
category: device
translation_key: external-hdd-before-disposal
lang: en
permalink: /en/2026/12/15/external-hdd-before-disposal/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52205.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E5%A4%96%E4%BB%98%E3%81%91HDD&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

External HDDs multiply with every replacement or move. They tend to sit for years with overlapping roles: backup destination, original photos, and so on. Formatting without checking the contents can make you erase the only copy yourself. An HDD is a mechanical medium. The order is: inventory, detach, evacuate, check health, then erase or destroy.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Check procedure before letting go of a drive">
<defs><marker id="arrExternalHddBeforeDisposal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Inventory</text>
<path d="M155 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrExternalHddBeforeDisposal)"/>
<rect x="172" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="242" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Detach</text>
<path d="M317 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrExternalHddBeforeDisposal)"/>
<rect x="334" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="404" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Evacuate</text>
<path d="M479 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrExternalHddBeforeDisposal)"/>
<rect x="496" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="566" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Health check</text>
<path d="M641 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrExternalHddBeforeDisposal)"/>
<rect x="658" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="728" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Erase or destroy</text>
</svg>
<figcaption>Erasing is the last step.</figcaption>
</figure>

## An external HDD easily holds the "only copy"

An HDD that served as a backup destination or storage for an old PC's data may hold a mix of family photos, tax return documents, work deliverables, and disks pulled from a NAS. Make an inventory of the contents and save the inventory somewhere other than the drive you are letting go. Show hidden files and check the recycle bin and multiple partitions too.

## Detach it from backups, sync and NAS

Backup apps, sync tools or NAS jobs may be using the drive as their destination. Remove the settings and close the apps before erasing. Erasing while they run risks the empty state being reflected to the sync destination. If the drive is encrypted, check the recovery key first. BitLocker To Go is a mechanism that can encrypt removable drives such as USB sticks and external hard disks (Microsoft).

## Verify the evacuation down to "can it open"

Copy the data you keep to a different physical drive from the one you are letting go. After copying, compare the file count and total size, and actually open a few representative files. Files with long path names can fail, so check for error messages. Keep important data in two places ([PC backup and recovery for working from home](/sns-affiliate-loop/en/2026/12/09/iteration-081-home-office-backup/)). Until this is done, don't erase the original drive.

## Decide first whether it is erasable

If it makes abnormal noise, isn't recognized, or can't be written to, give up on software erasure. Don't keep powering it on; consult the manufacturer's collection desk or a data erasure service. Even a drive that works normally may have areas that cannot be read or written, where overwriting may not reach. SMART values are interpreted differently by different tools, so don't conclude it is safe from the numbers alone.

## Choose the erase method by purpose

"Delete" and "erase" are different things.

| Method | What happens | When it fits |
| --- | --- | --- |
| Delete / quick format | Management info is erased; contents are not overwritten | Organizing before continuing to use it yourself |
| Overwrite | Fill all sectors with zeros, repeat if needed | Before transfer, sale or disposal |
| Encrypt and destroy the key | Make the contents unreadable | When you want to shorten erasing time |
| Physical destruction / collection | Destroy the disk itself | On failure, when integrity comes first |
| Outsourcing to a service | A certificate of erasure remains | Business data, many drives |

Microsoft's documentation explains that format /Q only deletes the file table and root directory, while /P fills all sectors with zeros and then overwrites with random data for the specified number of passes. If /Q is given, /P is ignored. diskpart's clean deletes all partition and format information from the selected disk. NIST defines media sanitization as a process that makes the target data inaccessible at a level of effort appropriate to the assumed adversary.

## Example of overwriting in Windows

In an administrator command prompt, confirm the drive letter and capacity.

```
format X: /P:1
```

X is the drive letter of the HDD you are letting go. Large capacities take hours, so check your sleep settings and don't unplug it midway. If you use diskpart, confirm the capacity with list disk, select the target with select disk, and then run clean. Choosing the wrong number erases a different disk. After the work, record the date, model number, method and result screen, and update the label on the case. For local government collection categories, check your municipality's guidance.

## Summary

- Before letting it go, proceed in the order "inventory → detach → evacuate → health check → erase"
- If the HDD was a backup destination, detach it before erasing
- If there is abnormal noise or it isn't recognized, don't erase; consult a collection desk or specialist

Also worth reading: [Organizing data before letting go of an external SSD](/sns-affiliate-loop/en/2026/12/15/external-ssd-before-disposal/), [Safe disposal of information and unsharing for remote work](/sns-affiliate-loop/en/2026/12/12/secure-disposal-for-remote-work/)

## References

- NIST "SP 800-88 Rev. 2 Guidelines for Media Sanitization": [Page](https://csrc.nist.gov/pubs/sp/800/88/r2/final) (checked: 2026-12-15)
- Microsoft Learn "format": [Page](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/format) (checked: 2026-12-15)
- Microsoft Learn "diskpart": [Page](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/diskpart) (checked: 2026-12-15)
- Microsoft Learn "Device Encryption with BitLocker": [Page](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/data-protection/bitlocker/) (checked: 2026-12-15)

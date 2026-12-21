---
layout: post
title: "Backup restore drill checklist"
description: "To protect your PC and cloud data, check what you back up, where it is stored, how often, how many generations, test restores, keys, records, and what to improve when something fails."
category: device
translation_key: backup-restore-drill-checklist
lang: en
permalink: /en/2026/12/12/backup-restore-drill-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-452.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B08N4TY6RV/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Having a backup configured is not the same as being able to get your data back. In a restore drill, you restore to a different location without damaging your current data, open the files, and check their contents and permissions. This article contains affiliate advertising (product links).

## Scope and goals

| Item | What to check |
| --- | --- |
| Important data | Where work, invoices, contracts, credentials, household finances, photos, client materials, projects in progress, and password recovery information are kept |
| Excluded data | Explicitly note what is not backed up, what is stored in another system, and what cannot be captured |
| How much you can afford to lose | How far back you need to restore: right after a change, a day ago, a week ago, or the final version |
| Acceptable downtime | How long you can tolerate before data is back and work resumes. Keep measured results separate from requirements |
| Backup frequency | Automatic or manual; daily, weekly, on change, or before sending. Both the latest version and older generations |
| Retention period | How many generations, days, or months you keep. How long it takes to notice an accidental deletion or a corrupted backup |
| Storage location | Internal drive, external drive, NAS, cloud, another service. Make sure one failure cannot destroy them all at once |

The "3-2-1 rule" for important data that IPA describes calls for keeping three copies of your data, on two different kinds of media, with one copy stored offsite. Think of it as one working copy plus two backups. Adjust it to your organization's requirements and acceptable risk.

## Checking backup status

1. Check the last successful run, failure logs, target folders, target apps, exclusion settings, capacity, and whether automatic runs are enabled.
2. Distinguish "the backup ran" from "the backup can be restored." Don't stop at a successful log entry.
3. Check that both the latest version and an older generation can be read, to make sure you can recover from accidental deletion or file corruption.
4. If backups are encrypted, check where the recovery key, password, and recovery code are stored and how you would obtain them. Avoid a situation where the key lives only on the same lost media.
5. For cloud, NAS, and external drives, check sharing settings, authentication, capacity, sync completion, offline storage, and regular disconnection.
6. Check that the handling of personal and business information and contracts, retention periods, and secure disposal follow your organization's rules.

## Restore drill steps

1. Choose important files for the drill. If possible, include recently changed files, complex formats, large files, and files with permissions.
2. Without touching the original, restore to an empty separate folder, drive, PC, or account. Never overwrite the original.
3. Restore the files from the backup and open them. Check that you can edit, save, launch the required apps, use links and attachments, and use permissions.
4. Compare contents, modification dates, sizes, attachments, images, tables, comments, and required versions for the files you chose. Use checksums or a comparison tool if possible. Report only what you actually compared.
5. Record which point in time you restored. If it is not the latest, check how many changes would be lost.
6. Record failed targets, errors, likely causes, actions taken, and the next drill date. If you can't verify something, don't mark it PASS.
7. Delete the restored data and test data safely in your organization's way, without mixing them with the original.

## Conditions that lead to failure

- You have a backup but have never checked that it opens or what it contains.
- The backup and the original are on the same disk, in the same account, or within the reach of the same ransomware.
- You restore only the latest version and have no older generation for accidental deletions or corrupted files.
- Your password manager master password, authentication, or recovery information is missing from the backup.
- You confuse a cloud "trash" or sync deletion with immutable backups, a separate service, or offsite copies.
- You overwrite production during the drill, or mix test data into production.
- The restore procedure exists only in one person's memory.

## Summary

What matters more than having a backup is being able to restore the needed data, to the chosen location, at the chosen point in time, following a verified procedure. Record the drill results and what to fix next, and repeat regularly.

## References

- Information-technology Promotion Agency, Japan (IPA) "Information security measures for everyday life" — regular backups and the 3-2-1 rule: [Page](https://www.ipa.go.jp/security/anshin/measures/everyday.html) (checked: 2026-12-12)
- JPCERT Coordination Center "FAQ for those hit by an intrusive ransomware attack" — recovering from damage: [Page](https://www.jpcert.or.jp/magazine/security/ransom-faq.html) (checked: 2026-12-12)

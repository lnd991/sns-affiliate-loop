---
layout: post
title: "Permission settings when sharing files with clients"
description: "Before sharing files with a client, this guide covers per-person permissions, link scope, expiry, folder inheritance, transferring ownership, revoking after a project ends, and what to do if a link leaks, following the official Google Drive and OneDrive help."
category: business
translation_key: shared-link-permissions
lang: en
permalink: /en/2026/12/12/shared-link-permissions/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-967.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E5%A4%96%E4%BB%98%E3%81%91HDD&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When handing materials to a client, decide four things before sending the link: the recipient, the scope, the deadline, and how to revoke.

## Decide permissions per person, at the minimum

Google Drive offers "Viewer", "Commenter", "Editor"; OneDrive offers "Can view", "Can review", "Can edit", "Block download". Make deliverables viewers, revision requests commenters, and only people who need to collaborate editors. Edit permission may include resharing and deletion, so do not give it to a large group.

| Recipient | Example permission | Notes |
| --- | --- | --- |
| Client contact | Viewer | Check download separately |
| Person requesting revisions | Commenter | Do not give edit |
| People working together | Editor | Check whether resharing is allowed |

## Do not use "anyone with the link" for client data

"Anyone with the link" (OneDrive: "Anyone") can include people who open it without signing in if they know the link. For customer information, contracts, and personal information, use "Restricted" (OneDrive: "Specific people") and give it only to named people.

## Understand the range you can set for expiry before using it

Google Drive expiry is up to one year for work and school accounts, and for folders only viewers. OneDrive expiry and passwords can be set on added links, but do not apply to the normal hero link. Register the revocation date in your calendar and revoke manually too.

## Do not confuse folders and files

Sharing a folder inherits permissions to the files inside. In Google Drive, you cannot set a file's permission lower than its parent folder's. Separate folders per project, and move files you want to restrict into another folder. OneDrive also has a setting to block the effect of parent folder sharing.

## Transfer ownership

When a person is replaced or leaves, transfer file ownership. In Google Drive use "Transfer ownership" in the sharing menu. Moving a folder does not change the ownership of files inside, so check each file. For work accounts, the transfer target is limited to users in the same organization.

## Check before and after sending

- In a private window while signed out, open the link and check what is visible.
- Open it with another account (test) that has the same permissions as the client, and check the visible scope, comments, and whether editing is possible.
- Immediately revert permissions granted for testing.
- Check the access list for "other links" or old sharing that remain.

## Remove after the project ends

Not only disable the link, but delete the named recipients' permissions and added links too. In OneDrive the highest of direct permissions, groups, folders, and links wins, so lowering one setting may still leave another link granting edit. In Google Drive too, remove people one by one with "Remove access". Ask the other party to confirm the revocation as well.

## When a link leaks

1. Immediately change the link scope to "Restricted" or "Specific people".
2. Delete added links, and if needed disable the OneDrive hero link (it changes to a new URL).
3. Open the list of people it is shared with, and check for anyone you do not recognize or external users.
4. Check the possibility of downloaded copies and forwards.
5. If it is customer information, report to the administrator, the client, and the privacy officer, and check whether reporting is required using the Personal Information Protection Commission's materials.

Even if you delete the link, downloaded copies do not disappear. Record what information you handed over, and if needed contact the client and change credentials.

General pre-sharing checks are in [What to check before sharing confidential files externally](/sns-affiliate-loop/en/2026/12/12/secure-file-sharing-for-remote-work/), and choosing cloud storage in [What to check before sharing files with cloud storage](/sns-affiliate-loop/en/2026/12/11/cloud-storage-sharing-checklist/).

## References

- Google Drive Help "About sharing files and folders in Google Drive and managing access permissions": [Page](https://support.google.com/drive/answer/7166529?hl=ja) (checked: 2026-12-12)
- Google Drive Help "Make someone else the owner of your file": [Page](https://support.google.com/drive/answer/2494892?hl=ja) (checked: 2026-12-12)
- Microsoft Support "Share files and folders in Microsoft OneDrive": [Page](https://support.microsoft.com/ja-jp/onedrive/share-files-and-folders-in-microsoft-onedrive) (checked: 2026-12-12)

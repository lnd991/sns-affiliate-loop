---
layout: post
title: "Checking encryption for work files and devices"
description: "So a lost laptop or USB drive is harder to read: device-level and file-level encryption, storing recovery keys, sending to clients, and what encryption doesn't prevent."
category: business
translation_key: file-encryption-checklist
lang: en
permalink: /en/2026/12/12/file-encryption-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-845.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E6%9A%97%E5%8F%B7%E5%8C%96%20USB%E3%83%A1%E3%83%A2%E3%83%AA&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

In home work or a side business, client documents, invoices, and project files tend to concentrate on one laptop or USB drive. Encryption protects the contents if the device is lost or stolen, but it is no substitute for backups or checking before sharing. This article contains affiliate advertising (product links).

### 1. Check full-disk encryption

On Windows, "BitLocker" or "Device encryption", and on Mac, "FileVault", encrypts the whole disk. Check in settings that it is on and that encryption has completed. Microsoft advises always backing up the recovery key once BitLocker is on. The recovery key is a 48-digit number, and without it you can lose access to the drive.

### 2. Keep recovery keys and passwords off the device

If the recovery key exists only on the encrypted device, you can't get it when you need it. Know where it is saved (Microsoft account, work or school account, printed paper, USB drive) and keep it in a password manager too. Try retrieving it before you need it.

### 3. Use file-level encryption where appropriate

For sending by email or putting on external media, use a password-protected encrypted archive (such as 7-Zip) or an encrypted container (such as VeraCrypt). Rather than a short word, a long passphrase like a sentence is easier to remember and harder to guess. IPA recommends at least 10 characters mixing upper and lower case, digits, and symbols, and not reusing them. Some tools don't hide file names, so check whether the contents, the names, or both are protected.

### 4. Check cloud storage and USB drives

For cloud storage, check not only encryption at rest but the scope, permissions, and expiry of shared links. Encrypting highly confidential files yourself before uploading reduces the damage if you get a sharing setting wrong. Use an encrypted USB drive or one holding an encrypted container, and never plug in media whose owner you don't know. IPA also warns about handling external media.

### 5. Sending to a client

Send the encrypted file by email or cloud, and pass the password by another channel such as phone, chat, or SMS. The basic rule is never to put the file and password in the same email. Match the recipient's name, company, and email address, and set an expiry on links. Ask the recipient to confirm they could open it, and to delete any unneeded copies. The procedure for handling customer information is collected in [the notes for handling customer and personal data when working from home](/sns-affiliate-loop/en/2026/12/12/private-customer-data-handling-checklist/).

### 6. What encryption doesn't protect

Encryption makes a powered-off device or a stolen disk harder to read. It does nothing for an unlocked screen, malware or keyloggers, weak passwords, or phishing. Plain copies can also remain in sent mail, temporary files, downloads, synced folders, and backups. Don't rely on encryption alone; combine it with screen lock, updates, and multi-factor authentication.

### 7. Before disposal or resale

Back up the data you need, sign out of your accounts, and then reset and dispose of it following the maker's or OS's official steps. Even if it is encrypted, don't sell it as-is; go through the steps to erase the data. For the full flow, see [the notes on secure disposal and unsharing for remote work](/sns-affiliate-loop/en/2026/12/12/secure-disposal-for-remote-work/).

## Summary

- Checked that BitLocker/FileVault is on and kept the recovery key off the device
- Encrypted files before sending and passed passwords by another channel
- Checked cloud sharing scope and who owns the USB drives
- Listed the leak paths encryption can't prevent
- Did backups and the reset steps before disposal or resale

## References

- Microsoft "BitLocker overview": [Page](https://support.microsoft.com/ja-jp/windows/security/encryption/bitlocker-overview) (checked: 2026-12-12)
- Microsoft "Find your BitLocker recovery key": [Page](https://support.microsoft.com/ja-jp/windows/security/encryption/find-your-bitlocker-recovery-key) (checked: 2026-12-12)
- Apple "FileVault overview": [Page](https://support.apple.com/ja-jp/guide/deployment/dep82064ec40/web) (checked: 2026-12-12)
- IPA "Everyday information security measures": [Page](https://www.ipa.go.jp/security/anshin/measures/everyday.html) (checked: 2026-12-12)
- Personal Information Protection Commission "Notes on personal information leakage incidents associated with telework": [Page](https://www.ppc.go.jp/news/careful_information/telework/) (checked: 2026-12-12)

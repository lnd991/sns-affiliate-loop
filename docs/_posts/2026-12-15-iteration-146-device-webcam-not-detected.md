---
layout: post
title: "Webカメラが認識されないときの確認手順 — 接続・権限・アプリ・ドライバーを順に切り分ける"
description: "Webカメラが映らないときに、ケーブルと端子、Windowsのカメラ権限、アプリ側の機器選択、ドライバーの順で確認する手順を整理します。"
category: device
translation_key: iteration-146-device-webcam-not-detected
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51002.svg
---

カメラが映らないときは、故障と決めつけず、接続 → 権限 → アプリ → ドライバーの順に確認します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Webカメラの確認は接続、権限、アプリ、ドライバーの順に行う">
<defs><marker id="arr146" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 接続</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr146)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 権限</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr146)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. アプリ</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr146)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. ドライバー</text>
</svg>
<figcaption>上流から順に確認します。</figcaption>
</figure>

## まず「どこで映らないか」を分ける

映らない範囲で、見る場所を分けます。

| 症状 | 疑う原因 | 最初に確認する場所 |
| --- | --- | --- |
| どのアプリでも映らない | 接続・権限・ドライバー | ケーブル、Windowsの設定 |
| 特定のアプリだけ映らない | アプリの機器選択 | アプリのカメラ設定 |

## 物理接続と端子を確認する

ケーブルが最後まで差さっているか、端子にほこりがないかを見ます。USBハブ経由ならPC本体に直挿しします。ハブは[USBハブの選び方の導入前確認](/sns-affiliate-loop/2026/12/12/usb-hub-selection-checklist/)を参考にしてください。

## Windowsのカメラ権限を確認する

Microsoftの案内では、設定の「プライバシーとセキュリティ」から「カメラ」を開き、「カメラへのアクセス」をオンにしたうえで、アプリごとの許可も確認します。ブラウザーや会議アプリはデスクトップアプリ扱いなので、「デスクトップアプリにカメラへのアクセスを許可する」もオンにします。

## アプリ側のカメラ選択を確認する

Google Meetでは、参加前のプレビュー下部のドロップダウン、会議中はカメラのアイコン横の矢印からカメラを選べます。映像が出ればカメラ自体は動作しているため、原因はアプリ側に絞れます。マイクは[Web会議の音声チェック](/sns-affiliate-loop/2026/12/11/iteration-144-web-meeting-audio-check/)も参考になります。

## ドライバーを更新する

Microsoftは、Windows Updateで推奨ドライバーを自動入手でき、「詳細オプション」の「オプションの更新プログラム」から手動で入れる場合もあると案内しています。更新後は再起動します。それでも映らない場合は、別のケーブル・端子・PCで試し、結果をメモします。別のPCで映るならPC側、映らないならカメラ側の可能性が高いと判断できます。

## まとめ

- 「接続・権限・アプリ・ドライバー」の順に切り分ける
- カメラへのアクセスと、デスクトップアプリの許可を確認する
- プレビューに映像が出れば、カメラ本体より設定を疑う
- 別のPCで試した結果をメモし、買い替えは最後に判断する

## 参考資料

- Microsoft Support「カメラのアプリ権限」: [ページ](https://support.microsoft.com/en-us/windows/privacy/manage-app-permissions-for-a-camera-in-windows) (確認日: 2026-12-15)
- Microsoft Support「ハードウェアドライバーの入手」: [ページ](https://support.microsoft.com/en-us/windows/hardware/drivers/automatically-get-recommended-and-updated-hardware-drivers) (確認日: 2026-12-15)
- Google Meet ヘルプ「ビデオと音声の接続」(Connect your video & audio): [ページ](https://support.google.com/meet/answer/10409699) (確認日: 2026-12-15)

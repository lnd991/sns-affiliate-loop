---
layout: post
title: "モニター内蔵スピーカーから音が出ないとき — 出力先と接続から確認する"
description: "モニター内蔵スピーカーから音が出ないときに、Windowsの出力デバイス、モニター側の音量と映像ケーブル、アプリ側の出力先、ドライバーの順で確認する手順を整理します。"
category: device
translation_key: monitor-speaker-no-sound
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-55002.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%A2%E3%83%8B%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

映像はモニターに出ているのに、音だけモニターから出ないことがあります。多くの場合は、音の出力先が別の機器になっている、モニター側がミュートになっている、ケーブルで音声が渡っていない、のどれかです。負担の少ない順に確認します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="モニター内蔵スピーカーから音が出ないときは出力デバイス、音量と接続、アプリの出力、ドライバーの順に確認する">
<defs><marker id="arr55002" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 出力デバイス</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55002)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 音量・接続</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55002)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. アプリの出力</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55002)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. ドライバー</text>
</svg>
<figcaption>モニターに出ていないときは、まずWindowsの出力先がモニターになっているかを見ます。</figcaption>
</figure>

## Windowsの出力デバイスを確認する

最初に、音の出力先がモニターになっているかを見ます。Windowsではタスクバーのスピーカーアイコンの横の矢印から出力先を選べるほか、「設定」→「システム」→「サウンド」→「出力」でも選べます。Microsoftのサポートでは、複数の出力先がある場合は希望する機器が選ばれているか確認するよう案内しています。USBやHDMIでつないだ機器は、既定の出力先に設定する必要があることもあります。内蔵スピーカーのないモニターが選ばれていると音が出ない、という逆のケースもこの画面で分かります。

## モニター側の音量と映像ケーブルを見る

次に、モニター本体のメニューで音量とミュートを確認します。本体ボタンや電源が入っていても、音量だけが下がっていることがあります。映像ケーブルは両端を差し直し、別の端子や別のケーブルでも試します。機種によっては、映像ケーブルとは別に音声入力が必要な場合があるため、取扱説明書で音声の渡り方を確認します。ヘッドホンをPCに差したままだと、そちらに音が出ることもあります。

## アプリ側の出力先を合わせる

Windowsの出力先をモニターにしても、会議アプリや再生アプリで別の出力先を選んでいると音は出ません。アプリの設定画面で、スピーカーとしてモニターを選べるか確認します。システムの通知音だけモニターから出て、動画の音だけ出ない場合は、アプリ側の設定を疑います。ブラウザのタブを変える、アプリを再起動するといった切り分けも有効です。

## 出力デバイスが見えないときはドライバーを見る

「出力」の一覧にモニター名がない場合は、デバイスが検出できていない可能性があります。Microsoftのサポートでは、検出されない出力デバイスの確認手順や、音声ドライバーの更新手順が案内されています。ケーブルを差し直してからデバイスマネージャーを開きなおす、Windows Updateで更新を確認する、といった順で試します。別のモニターや別のケーブルで音が出るかどうかも、切り分けの目安になります。音が出た機器と出なかった機器をメモしておくと、ケーブルとモニター本体のどちらを次に疑うべきか分かりやすくなります。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| ほかのスピーカーから音が出る | 出力デバイス | Windowsでモニターを選ぶ |
| 通知音も動画も出ない | モニター側・接続 | 音量、ミュート、ケーブル |
| 特定のアプリだけ出ない | アプリ側の出力 | アプリ設定でモニターを選ぶ |
| 一覧にモニター名がない | 検出・ドライバー | 差し直し、ドライバーの更新 |

## まとめ

- Windowsの出力先がモニター内蔵スピーカーになっているか確認する
- モニター側の音量とミュート、映像ケーブルの差し込みを見る
- 会議アプリなどアプリ側の出力先もモニターに合わせる
- 一覧にないときは検出とドライバーを確認し、最後はメーカーに相談する

音の出力先が勝手に切り替わる場合は[音の出力先が勝手に切り替わるときの確認](/sns-affiliate-loop/2026/12/15/audio-output-device-switch/)、モニター導入時の確認は[モニターの購入前チェックリスト](/sns-affiliate-loop/2026/12/11/monitor-checklist/)も参考にしてください。

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft サポート「Fix sound or audio problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/audio/fix-sound-or-audio-problems-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Fix missing or undetected audio output device in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/audio/fix-missing-or-undetected-audio-output-device-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Automatically get recommended and updated hardware drivers」: [ページ](https://support.microsoft.com/en-us/windows/hardware/drivers/automatically-get-recommended-and-updated-hardware-drivers) (確認日: 2026-12-15)

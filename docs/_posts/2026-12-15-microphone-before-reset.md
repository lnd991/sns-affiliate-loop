---
layout: post
title: "マイクの設定を初期化する前に確認すること"
description: "マイクの調子が悪いときに設定を初期化する前に、消える設定の整理、症状のメモ、ミュートや許可の確認、記録しておく項目、初期化後の戻し方を、MicrosoftとGoogleの公式サポートをもとにまとめます。"
category: device
translation_key: microphone-before-reset
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52018.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%9E%E3%82%A4%E3%82%AF&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

マイクの調子が悪いとき、「設定を初期化」は手早い解決策に見えます。しかし初期化は元に戻す操作ではなく、既定値に置き換える操作です。入力機器、音量、アプリごとの許可、音の強調まで変わり、直らないまま設定だけを失うこともあります。初期化の前に済ませたい確認を、MicrosoftとGoogleの公式サポートから整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="マイクの初期化は症状のメモ、設定の記録、切り分けを経てから行い、最後に設定を戻す">
<defs><marker id="arr-microphone-before-reset" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 症状をメモ</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-before-reset)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 設定を記録</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-before-reset)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 切り分け</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-before-reset)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 初期化と戻し</text>
</svg>
<figcaption>初期化は最後に回し、その前に症状と設定を残しておきます。</figcaption>
</figure>

## 初期化で消えるものを先に知る

「マイクの初期化」はひとつではありません。Windowsのサウンド設定、プライバシー許可、会議アプリ、ブラウザのサイト許可、ドライバー、ヘッドセットなど機器本体の設定です。層が違えば、直す場所もずれます。Microsoftのトラブルシューティングも、音の強調、既定の機器、オーディオサービス、ドライバーと段階を分けています。機器本体の初期化は[ヘッドセットの設定を初期化する前に確認すること](/sns-affiliate-loop/2026/12/15/headset-before-reset/)に整理しました。

## 症状と使っているアプリをメモする

初期化の前に、いつから・どのアプリで・何が起きるかを一行で残します。録音できない、相手に聞こえない、音量が小さい、途切れる、のどれかで見る場所が変わります。Web会議だけならアプリかブラウザ、どこでも起きるならWindowsか機器を疑います。メモがあれば、あとで同じ条件で比べられます。

## 初期化の前に切り分ける

まず、マイクがミュートになっていないかを確認します。Microsoftもミュートを最初に挙げています。次に「設定」→「システム」→「サウンド」で入力機器を選び、プロパティの「マイクのテスト」で録音と再生を確認します。入力音量が小さいときはスライダーで調整します。それでもだめなら、音の強調をオフにし、「デバイスの使用状況」が有効かも見ます。

許可も見ます。「設定」→「プライバシーとセキュリティ」→「マイク」で、「マイクへのアクセス」「アプリがマイクにアクセスできるようにする」、使うアプリのトグルがオンか確認します。デスクトップアプリは一覧に出ないため、「デスクトップ アプリがマイクにアクセスできるようにする」で制御します。ブラウザで会議を使う場合は、Chromeの「設定」→「プライバシーとセキュリティ」→「サイトの設定」→「マイク」で、対象サイトの許可と既定のマイクを確認します。

## 記録しておきたい設定

戻したい項目だけをメモや写真で残します。

| 層 | 初期化で変わりやすいもの | 記録する場所 |
| --- | --- | --- |
| Windowsのサウンド | 既定の入力機器、入力音量、音の強調 | 「設定」→「システム」→「サウンド」 |
| Windowsのプライバシー | マイクへのアクセス、アプリごとの許可 | 「設定」→「プライバシーとセキュリティ」→「マイク」 |
| 会議アプリ | 入力機器、ミュート、ノイズ抑制 | 各アプリの音声設定 |
| ブラウザ | サイトごとの許可、既定のマイク | Chromeの「サイトの設定」→「マイク」 |
| 機器本体 | ペアリング、本体の音の設定 | メーカーのマニュアル |

本体の項目は機種で異なるため、マニュアルで確認します。

## 初期化するときの順番と戻し方

まず、初期化せずに戻せるものを戻します。強調をオフにしたなら元の値、切った許可なら元のオン、消したブラウザの例外なら許可し直しです。ドライバーを入れ直す場合は、デバイスマネージャーで「サウンド、ビデオ、およびゲーム コントローラー」を開き、対象の「デバイスのアンインストール」を実行します。「このデバイスのドライバーを削除する」にチェックして再起動すると、Windowsが再インストールを試みます。戻らない場合は「ハードウェア変更のスキャン」を実行します。

不調が続く場合は、「Windows Audio」と「Windows Audio Endpoint Builder」などのサービスを再起動します。更新後に悪くなったなら、ドライバーのロールバックも選べます。

初期化後は、入力機器、音量、音の強調、アプリのマイク、サイトの許可を順に入れ直し、テスト録音で確認します。直らない場合は、[マイクが認識されないときの確認順](/sns-affiliate-loop/2026/12/15/microphone-not-detected/)や[Web会議の音声チェック](/sns-affiliate-loop/2026/12/11/iteration-144-web-meeting-audio-check/)で切り分けます。

## まとめ

- 「初期化」は層ごとに別。Windows、アプリ、ブラウザ、ドライバー、機器本体を分けて考える
- 初期化の前に症状をメモし、ミュート、既定の入力機器、許可、音の強調を確認する
- 戻したい設定を記録してから初期化し、設定の入れ直しとテスト録音までを1組として行う

あわせて読みたい: [モニターの設定を初期化する前に確認すること](/sns-affiliate-loop/2026/12/15/monitor-before-reset/)

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft サポート「Fix microphone problems」: [ページ](https://support.microsoft.com/en-us/windows/hardware/drivers/fix-microphone-problems) (確認日: 2026-12-15)
- Microsoft サポート「Windows camera, microphone, and privacy」: [ページ](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (確認日: 2026-12-15)
- Microsoft サポート「Fix sound or audio problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (確認日: 2026-12-15)
- Google Chrome ヘルプ「Use your camera and microphone in Chrome」: [ページ](https://support.google.com/chrome/answer/2693767) (確認日: 2026-12-15)

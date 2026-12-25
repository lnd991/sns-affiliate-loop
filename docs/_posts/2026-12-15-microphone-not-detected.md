---
layout: post
title: "マイクが認識されないときの確認順 — 入力先・許可・アプリ・ドライバーを順に切り分ける"
description: "マイクが認識されないときに、接続と入力先、Windowsのマイク許可、アプリとブラウザの権限、ドライバーと別PCでの切り分けの順に確認する手順を、MicrosoftとGoogleの公式サポートをもとに整理します。"
category: device
translation_key: microphone-not-detected
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52005.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%9E%E3%82%A4%E3%82%AF%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

「マイクが認識されない」といっても、一覧にすら出ない、一覧には出るがメーターが動かない、特定のアプリだけ使えない、では見る場所が変わります。買い替えの前に、接続、Windowsの許可、アプリ、ドライバーの順に切り分けると、直せる箇所が見つかります。MicrosoftとGoogleの公式サポートに沿って整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="マイクが認識されないときは接続と入力先、Windowsの許可、アプリとブラウザ、ドライバーと別PCの順に確認する">
<defs><marker id="arr-microphone-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 接続・入力先</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Windowsの許可</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. アプリ・ブラウザ</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. ドライバー・別PC</text>
</svg>
<figcaption>左から順に確認し、問題が見つかった段階でその箇所を直します。</figcaption>
</figure>

## 症状を4つに分ける

次の表で自分の状態を分けます。

| 症状 | 疑う場所 | 最初に見ること |
| --- | --- | --- |
| 入力デバイスの一覧に出ない | 接続・ドライバー | ポート、ケーブル、デバイスマネージャー |
| 一覧には出るがメーターが動かない | 既定の入力先・ミュート | 入力デバイスの選択と音量 |
| 特定のアプリだけで使えない | アプリ・ブラウザの権限 | アプリ設定、サイトごとの許可 |
| 別のPCでは使える | PC側の設定 | Windowsの許可とドライバー |

## 接続と入力先を確認する

まず、マイクが正しくつながっているかを見ます。USBハブを使っている場合はハブを外し、PC本体の別のUSBポートに直接つなぎます。3.5mm端子は、Microsoftの案内にあるとおり、ピンクがマイク入力、緑が音声出力です。USB-Cの変換アダプターは、音声に対応したものかも確認します。Bluetoothのマイクは、ペアリングと接続を見直します。

次に、Windowsの入力先を確認します。「設定」→「システム」→「サウンド」→「入力」でデバイスを選び、マイクのテストで声がメーターに反映されるかを見ます。別のマイクが選ばれているだけで解決する場合もあります。接続方式ごとの切り分けは[ヘッドセットが認識されないときの確認順](/sns-affiliate-loop/2026/12/15/headset-not-detected/)も参考にしてください。

## Windowsのマイク許可を確認する

一覧に出ないときは、Windowsの許可も疑います。Microsoftは、更新後にマイクが検出されない場合、アプリへの許可が必要と案内しています。「設定」→「プライバシーとセキュリティ」→「マイク」で、次の項目がオンか確認します。

- 「マイクへのアクセス」
- 「アプリにマイクへのアクセスを許可」
- 使うアプリ個別のトグル

デスクトップアプリは一覧に出ないため、「デスクトップ アプリがマイクにアクセスできるようにする」で制御します。Webカメラ内蔵のマイクなら、同じ場所の「カメラ」の許可も必要になることがあります。

## アプリとブラウザの権限を確認する

Windows側で許可されていても、アプリ側に権限がないと使えません。会議アプリの設定で、入力先が目的のマイクになっているか、ミュートになっていないかを見ます。ヘッドセットのミュートスイッチや、サービス側のミュートも解除します。

ブラウザで会議サービスを使う場合は、サイトごとの許可も必要です。Chromeなら「設定」→「プライバシーとセキュリティ」→「サイトの設定」→「マイク」で、対象サイトの許可と既定のマイクを確認します。Microsoft Edgeでも、Windowsの許可に加えてサイトごとの許可が必要です。反映されないときは、ブラウザやPCを再起動します。アプリ側の入力先の考え方は[ヘッドセットのマイクが使われないとき](/sns-affiliate-loop/2026/12/15/iteration-149-device-headset-mic-not-used/)でも触れています。

## ドライバーと別PCで切り分ける

ここまでで直らない場合は、ドライバーを入れ直します。デバイスマネージャーで「サウンド、ビデオ、およびゲーム コントローラー」を展開し、音声デバイスを右クリックして「デバイスのアンインストール」を選びます。「このデバイスのドライバーを削除する」にチェックして実行し、PCを再起動します。再インストールされない場合は「操作」→「ハードウェア変更のスキャン」を実行し、「ドライバーの更新」で最新化します。

それでもだめなら、同じマイクを別のPCで試します。別のPCで認識するならPC側、どのPCでもだめならマイク側の問題です。試した手順とエラー表示をメーカーのサポートに伝えて相談します。買い替え前の確認は[PCマイクの導入前確認](/sns-affiliate-loop/2026/12/11/pc-microphone-checklist/)も参考にしてください。

## まとめ

- 入力一覧に出ないのか、出るのにメーターが動かないのかで見る場所を分ける
- ハブを外して直結し、ピンクのマイク端子と既定の入力先を確認する
- Windowsの許可と、アプリ・サイトごとの許可の両方を見る
- ドライバーを入れ直し、別PC・別マイクで切り分ける

## 参考資料

- Microsoft サポート「Fix microphone problems」: [ページ](https://support.microsoft.com/en-us/windows/hardware/drivers/fix-microphone-problems) (確認日: 2026-12-15)
- Microsoft サポート「Windows camera, microphone, and privacy」: [ページ](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (確認日: 2026-12-15)
- Microsoft サポート「Fix sound or audio problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (確認日: 2026-12-15)
- Google Chrome ヘルプ「Use your camera and microphone in Chrome」: [ページ](https://support.google.com/chrome/answer/2693767) (確認日: 2026-12-15)

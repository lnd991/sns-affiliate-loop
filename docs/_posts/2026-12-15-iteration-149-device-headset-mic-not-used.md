---
layout: post
title: "ヘッドセットのマイクが使われないとき — 入力デバイスから順に確認する"
description: "ヘッドセットのマイクが使われないときに、OSの入力デバイス、マイクのプライバシー設定、アプリやブラウザの権限、ミュートスイッチと接続の順で切り分ける手順を整理します。"
category: device
translation_key: iteration-149-device-headset-mic-not-used
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51005.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%98%E3%83%83%E3%83%89%E3%82%BB%E3%83%83%E3%83%88%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

ヘッドセットを付けているのに声が届かないとき、原因は機器の故障とは限りません。別のマイクが選ばれている、権限が許可されていない、ミュートが残っている、のどれかであることが多くあります。負担の少ない順に確認します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="マイクが使われないときは入力デバイス、OSの許可、アプリの許可、ミュートと接続の順に確認する">
<defs><marker id="arr149" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 入力デバイス</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. OSの許可</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. アプリの許可</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. ミュート・接続</text>
</svg>
<figcaption>上流から順に確認すると、直すべき箇所が見つかりやすくなります。</figcaption>
</figure>

## 入力デバイスの選択を見る

最初に、マイクとして何が選ばれているかを見ます。Windowsなら「設定」→「システム」→「サウンド」→「入力」です。モニターやWebカメラ内蔵のマイクが選ばれていることがあります。会議アプリにも独自のマイク設定があるため、OSとアプリの両方をヘッドセットに合わせます。Google Meetのヘルプも、正しいマイクの選択を最初の確認事項に挙げています。

## OSのマイク許可を確認する

Windowsでは「設定」→「プライバシーとセキュリティ」→「マイク」を開き、「マイクへのアクセス」と「アプリにマイクへのアクセスを許可」、使うアプリの個別トグルを確認します。一覧にないデスクトップアプリは「デスクトップ アプリがマイクにアクセスできるようにする」で制御されます。使用中はタスクバーにマイクのアイコンが出ます。Edgeではサイトごとの許可も必要です。

## ブラウザとサイトの権限を確認する

Chromeは「設定」→「プライバシーとセキュリティ」→「サイトの設定」→「マイク」で、許可状態と既定のマイクを確認します。Meetは、Meet自身、ブラウザ、OSの三段階すべてで許可が必要と説明しています。反映されないときは `chrome://restart` でChromeを再起動してから再参加します。

## ミュートと接続を確認する

ケーブル上のミュートスイッチと、会議サービス側のミュートを解除します。Bluetoothでは、オンになっているか、正しい音声デバイスに接続されているかを見ます。有線のマイク入力は通常ピンクのジャックです。別のUSBポートに変える、ハブを外すといった切り分けも有効です。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| メーターが動かない | 入力デバイス | OSとアプリで同じ機器を選ぶ |
| 別のアプリでは使える | サイトの権限 | ブラウザとMeetの許可 |
| 急に使えなくなった | ミュート・接続 | スイッチ、Bluetooth、再起動 |
| どのアプリでもだめ | ドライバ・機器 | 別ポート、別PC、メーカー |

ここまでで直らない場合は、録音デバイスが無効になっていないか、ドライバーが最新かを確認し、最後はメーカーのサポートに相談します。

## まとめ

- OSと会議アプリの両方で入力デバイスを確認する
- マイクの許可と、ブラウザのサイトごとの許可を確認する
- ミュートスイッチ、Bluetooth接続、アプリのミュートを解除する
- 直らないときは症状から疑う場所を絞り、最後はメーカーに問い合わせる

マイク選びは[在宅ワークのヘッドセット選び](/sns-affiliate-loop/2026/12/09/iteration-098-home-office-headset/)、聞き取りにくさの切り分けは[Web会議の音声チェック](/sns-affiliate-loop/2026/12/11/iteration-144-web-meeting-audio-check/)、PC側の確認は[PCマイクの導入前確認](/sns-affiliate-loop/2026/12/11/pc-microphone-checklist/)も参考にしてください。

あわせて読みたい: [スキャナが読み取らないとき — 電源・接続・アプリの順に確認する](/sns-affiliate-loop/2026/12/15/scanner-wont-scan/)、[マウスが途切れる・カーソルが飛ぶとき — 接続と設定から順に確認する](/sns-affiliate-loop/2026/12/15/mouse-disconnects/)、[ヘッドホンの片耳だけ聞こえるとき — 挿し込みと左右バランスから確認する](/sns-affiliate-loop/2026/12/15/headset-one-ear/), [タッチパッドのジェスチャーが効かないとき — 設定のオン・オフからドライバまで順に確認する](/sns-affiliate-loop/2026/12/15/touchpad-gesture-not-working/)、[音の出力先が勝手に切り替わるとき — 既定デバイスとアプリ側の選択から確認する](/sns-affiliate-loop/2026/12/15/audio-output-device-switch/)、[PCの起動が遅いとき — スタートアップアプリからクリーンブートまで順に確認する](/sns-affiliate-loop/2026/12/15/pc-boot-slow/)

## 参考資料

- Google Meet ヘルプ「Fix audio issues in Google Meet」: [ページ](https://support.google.com/meet/answer/10620276) (確認日: 2026-12-15)
- Google Chrome ヘルプ「Use your camera and microphone in Chrome」: [ページ](https://support.google.com/chrome/answer/2693767) (確認日: 2026-12-15)
- Microsoft サポート「Windows camera, microphone, and privacy」: [ページ](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (確認日: 2026-12-15)
- Microsoft サポート「Fix sound or audio problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (確認日: 2026-12-15)

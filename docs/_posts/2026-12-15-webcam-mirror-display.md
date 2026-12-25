---
layout: post
title: "Web会議で自分の映像が反転して見えるとき — プレビューの仕様からカメラ設定まで順に確認する"
description: "Web会議で自分の映像だけ反転して見えるときに、相手側の画面、プレビュー表示の設定、カメラの選択とドライバーの順で切り分ける手順を整理します。"
category: device
translation_key: webcam-mirror-display
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54007.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWeb%E3%82%AB%E3%83%A1%E3%83%A9%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

Web会議で自分の姿が左右反転して見えると、相手側にも反転して映っているのではないかと気になります。しかし自分にだけ見えるプレビューは鏡のように反転して表示される仕様のアプリも多く、相手側の画面とは見え方が異なります。まず相手側でどう見えているかを確認し、次にアプリの設定とカメラを確認します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="自分の映像が反転して見えるときは相手側の表示、プレビュー設定、カメラ選択、ドライバーの順に確認する">
<defs><marker id="arr54007" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 相手側の表示</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54007)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. プレビュー設定</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54007)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. カメラ選択</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54007)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. ドライバー</text>
</svg>
<figcaption>自分側の見え方だけで判断せず、相手側の画面から確認すると切り分けやすくなります。</figcaption>
</figure>

## まず相手側の画面で確かめる

文字が書かれた紙をカメラに向けて見せ、相手側の画面で読めるかを確認します。相手側で文字が読め、自分側のプレビューだけが反転して見える場合は、プレビューの表示仕様であることが多く、問題ではありません。スクリーンショットを頼みにくい相手であれば、文字を読み上げてもらうだけでも確認できます。会議前のプレビュー画面と、会議中に入ってから見える自分の画面では表示が切り替わるアプリもあるため、正式な会議の前にこの確認を済ませておくと安心です。

## プレビュー表示の設定を見る

会議アプリのビデオ設定に、自分の映像のミラー表示を切り替える項目がないか探します。項目があれば希望に応じて切り替えてください。項目が見つからない場合は、設定不足ではなくプレビューの仕様として扱います。録画や配信で映像をそのまま使う場合は、相手側ではなく保存される映像が反転していないかも別途確認します。ブラウザで参加する会議ではブラウザ自体にミラーの設定はなく、アプリ側の表示仕様であることが多い点に注意してください。

## カメラの選択と許可を確認する

内蔵カメラと外付けWebカメラの両方がある環境では、正しいカメラが選ばれているかを確認します。Google Meetのヘルプでも、参加前のプレビューからカメラなどの機器を変更できると案内されています。Windowsでは「設定」→「プライバシーとセキュリティ」→「カメラ」で、カメラへのアクセスとアプリごとの許可を確認します。反転の仕様はアプリごとに異なるため、別の会議アプリやカメラアプリでも同じ見え方になるか比べると、アプリ側かOS側かを切り分けやすくなります。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 相手側では正常、自分だけ反転 | プレビューの仕様 | 相手側の画面で文字が読めるか |
| 相手側でも文字が反転して見える | アプリの設定 | ミラー表示の項目と選択中のカメラ |
| 1つのアプリだけ反転する | アプリ側の表示 | そのアプリの設定と更新 |
| どのアプリでも反転する | カメラ・ドライバー | 別のカメラ、ドライバーの更新 |

相手側でも反転して見える場合は、カメラアプリの設定や、Windows Updateで提供されるドライバーの更新を確認し、最後はカメラやアプリのメーカーの案内に従います。

## まとめ

- まず相手側の画面で、文字などが正常に見えているか確認する
- 自分側のプレビューだけが反転する場合は表示仕様の可能性が高い
- アプリのミラー表示設定と、選択中のカメラを確認する
- どのアプリでも反転する場合はドライバーを確認し、メーカーに相談する

映像の明るさに問題がある場合は[Webカメラの映像が暗いときの確認](/sns-affiliate-loop/2026/12/15/webcam-dark-image/)、会議の音声まで含めた準備は[Web会議の音声チェック](/sns-affiliate-loop/2026/12/11/iteration-144-web-meeting-audio-check/)も参考にしてください。

あわせて読みたい: [Webカメラの映像が固まるとき — 接続とアプリの順に確認する](/sns-affiliate-loop/2026/12/15/webcam-image-freezes/)

## 参考資料

- Google Meet ヘルプ「Connect your video & audio」: [ページ](https://support.google.com/meet/answer/10409699) (確認日: 2026-12-15)
- Microsoft サポート「Windows camera, microphone, and privacy」: [ページ](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (確認日: 2026-12-15)
- Microsoft サポート「Automatically get recommended and updated hardware drivers」: [ページ](https://support.microsoft.com/en-us/windows/hardware/drivers/automatically-get-recommended-and-updated-hardware-drivers) (確認日: 2026-12-15)

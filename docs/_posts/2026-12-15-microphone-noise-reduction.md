---
layout: post
title: "マイクのノイズ、環境音・電気・設定の3つを切り分ける"
description: "マイクに乗るノイズを、部屋の音・電気的なノイズ・入力レベルの3つに分け、録音テストから順に減らす手順を整理します。"
category: device
translation_key: microphone-noise-reduction
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56000.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%82%B3%E3%83%B3%E3%83%87%E3%83%B3%E3%82%B5%E3%83%BC%E3%83%9E%E3%82%A4%E3%82%AF%20USB%20%E5%8D%98%E4%B8%80%E6%8C%87%E5%90%91%E6%80%A7%20%E3%82%B9%E3%82%BF%E3%83%B3%E3%83%89%E4%BB%98%E3%81%8D&tag=loopbg-22"
affiliate_advertiser: "Amazon（コンデンサーマイク USB 単一指向性 スタンド付き）"
---

**結論：**マイクのノイズは指向性で大きく変わります。

結論から言うと、マイクに乗るノイズを、部屋の音・電気的なノイズ・入力レベルの3つに分け、録音テストから順に減らす手順を整理します。

会議中に「ザーッ」「ブーン」が乗る、キーボード音が相手に響く、息づかいばかりが入る。マイクのノイズは本体の故障とは限らず、部屋の音、電気的なノイズ、入力レベルの設定が重なっていることが多いものです。録音で症状を記録しながら、順に切り分けます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="マイクのノイズは録音で記録し、位置と向き、入力レベル、電気ノイズと設定の順に確認する">
<defs><marker id="mnr-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#0ea5e9" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#0c4a6e"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 録音で記録</text>
<path d="M175 75H205" stroke="#0ea5e9" stroke-width="3" fill="none" marker-end="url(#mnr-arrow)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#0c4a6e"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 位置と向き</text>
<path d="M380 75H410" stroke="#0ea5e9" stroke-width="3" fill="none" marker-end="url(#mnr-arrow)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#0c4a6e"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 入力レベル</text>
<path d="M585 75H615" stroke="#0ea5e9" stroke-width="3" fill="none" marker-end="url(#mnr-arrow)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#0c4a6e"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 電気と設定</text>
</svg>
<figcaption>最初に症状を録音で残すと、どの層の問題かを後から比べやすくなります。</figcaption>
</figure>

## ノイズを3つの層に分ける

一口にノイズと言っても、対策する場所は層によって変わります。症状から、疑う層を決めます。

| 層 | よくある症状 | 主な確認先 |
| --- | --- | --- |
| 部屋の音 | キーボード音、エアコン、家族の声、反響 | マイクの位置、吸音、作業する時間帯 |
| 電気的なノイズ | 話していないのに「ブーン」「ジー」が続く | ケーブル、USBポート、電源まわり |
| 入力レベル・設定 | 声が割れる、小さすぎる、息が大きい | ゲイン、マイクブースト、ノイズ抑制 |

## 録音して症状を書き出す

10〜20秒のテスト録音で「黙る」「話す」「キーボードを打つ」「エアコンをつける」を順に入れます。黙っている間にも続く音は部屋か電気。話したときだけ割れるなら入力レベル、特定の操作にだけ反応するなら振動を疑います。対策の前後を比べられるよう、録音は手元に残します。

## マイクの位置と向きを整える

口元に近すぎると息や破裂音、振動まで拾い、遠すぎると部屋の音と反響が増えます。数センチずつ変えて録り比べ、声が十分に入り、息が目立たない位置を探します。正面ではなく少し斜めから拾うのも有効です。エアコンの風を避け、デスクに置くタイプなら下に柔らかい敷物を敷きます。反響が残る場合は在宅勤務の防音・吸音チェックリストも参考にしてください。

## 入力レベルを適正にする

Windowsは「設定」→「システム」→「サウンド」→「入力」で、使うマイクと入力レベルを確認できます。マイクブーストを上げすぎると、声だけでなく周囲の音も増幅されます。話している間のメーターが最大に張り付いて赤くなり続けるなら、高すぎる合図です。Microsoftのサポートでも、音の拡張機能が音のトラブルの原因になることがあり、オフにすると解決する場合があると案内されています。普通の声がメーターの中ほどに来る程度から試します。

## 電気的なノイズを切り分ける

何も話していないのに「ブーン」が続くときは、次の順で試し、変化させる条件はひとつだけにします。

- USBハブを外してPC本体の別ポートに直接つなぐ
- マイクのケーブルを電源アダプターや電源ケーブルから離す
- ノートPCは充電器を外してバッテリーで比べる
- Bluetoothのマイクは削除してペアリングし直す
- 別のマイクで同じ症状ならPC側、別のPCでも出るならマイク側と判断する

ケーブルや給電など機器側の詳しい切り分けはマイクのノイズ対策チェックリストで扱っています。

## Windowsとアプリの設定を確認する

マイクが使えないときは、まず許可を確認します。Windowsは「設定」→「プライバシーとセキュリティ」→「マイク」で「マイクへのアクセス」「アプリにマイクへのアクセスを許可」をオンにし、使うアプリの個別の切り替えも見ます。一覧にないデスクトップアプリは「デスクトップ アプリがマイクにアクセスできるようにする」で制御されます。タスクバーのマイクアイコンで使用中かどうかも分かると、Microsoftは説明しています。

会議アプリでは、入力デバイスが目的のマイクか、ミュートが解除されているかを確認します。ブラウザならアプリ・ブラウザ・OSの三段階すべてで許可が必要です（Google Meetのヘルプ）。ノイズ抑制はオンとオフを同じ録音で比べ、強くかけすぎて声が不自然になっていないかも見ます。他のタブの音まで相手に聞こえるならヘッドホンが基本です。エコーが出るときは、ヘッドホンを使い、スピーカー音量を下げ、話さないときはミュートします。聞く側も整えたい場合はヘッドセットのノイズを減らすが参考になります。

音量で聞き取りやすさを補う考え方にも注意します。WHOは、大きな音を長く聞くことが聴覚の損傷につながるとし、安全な聞き方を呼びかけています。目的はスピーカーを大きくすることではなく、ノイズを減らして声を際立たせることです。

## まとめ

- ノイズは「部屋の音・電気・入力レベルと設定」の3層に分ける
- テスト録音で条件を記録し、位置と向き、入力レベル、ケーブルとUSB、許可と抑制機能の順に確認する
- どのPCでも同じ症状なら、試した内容を添えてメーカーに相談する

## 条件に合うものを探す（PR）

<!-- affiliate-cta-20270103 -->
この記事にはアフィリエイト広告を含みます。マイクのノイズは指向性で大きく変わります。声だけを拾う単一指向性のUSBマイクに絞ると、環境音の入りが減ります。

<a href="https://www.amazon.co.jp/s?k=%E3%82%B3%E3%83%B3%E3%83%87%E3%83%B3%E3%82%B5%E3%83%BC%E3%83%9E%E3%82%A4%E3%82%AF%20USB%20%E5%8D%98%E4%B8%80%E6%8C%87%E5%90%91%E6%80%A7%20%E3%82%B9%E3%82%BF%E3%83%B3%E3%83%89%E4%BB%98%E3%81%8D&tag=loopbg-22" rel="sponsored nofollow noopener" target="_blank" data-affiliate="1" data-ad-name="article-cta-body">単一指向性マイクを見る →</a>

## あわせて読みたい

- [ノートPCが充電されない、ケーブルか温度か設定か切り分ける](/sns-affiliate-loop/2026/12/15/iteration-148-device-laptop-not-charging/)
- [マイクが切れるのはUSBか省電力か、切れ方で切り分ける](/sns-affiliate-loop/2026/12/15/microphone-connection-drops/)
- [キーボードが遅れる・繰り返す、電池か設定か接続か](/sns-affiliate-loop/2026/12/15/keyboard-input-lag/)

## 参考資料

- Microsoft Support「Fix sound or audio problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (確認日: 2026-12-15)
- Microsoft Support「Windows camera, microphone, and privacy」: [ページ](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (確認日: 2026-12-15)
- Google Meet Help「Fix audio issues in Google Meet」: [ページ](https://support.google.com/meet/answer/10620276) (確認日: 2026-12-15)
- WHO「Making listening safe」: [ページ](https://www.who.int/activities/making-listening-safe) (確認日: 2026-12-15)

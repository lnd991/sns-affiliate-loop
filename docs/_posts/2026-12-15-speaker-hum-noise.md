---
layout: post
title: "スピーカーのノイズ・ハム音が気になるとき — ケーブルと電源から順に確認する"
description: "スピーカーからノイズやハム音が出るときに、音量との関係、ケーブルと接続、電源まわりの配置、音声設定とドライバーの順で切り分ける手順を整理します。"
category: device
translation_key: speaker-hum-noise
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53003.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%94%E3%83%BC%E3%82%AB%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

音楽を止めているのに「ブー」という音が聞こえたり、音量を上げたときだけザラついたりするときは、スピーカー本体の故障とは限らず、ケーブルの取り回しや接続方法が原因のことがあります。音の出方を観察してから順に確認します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="スピーカーのノイズ・ハム音は音量との関係、ケーブル、電源まわり、設定の順に確認する">
<defs><marker id="arr53003" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 音量との関係</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53003)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. ケーブル・接続</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53003)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 電源まわり</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53003)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 設定・機器</text>
</svg>
<figcaption>音量で音が変わるかを見ると、ケーブル側かスピーカー側かの見当がつきます。</figcaption>
</figure>

## 音量との関係を見る

無音の状態でスピーカー側の音量を上げ下げし、ハム音が一緒に大きくなるかを見ます。PC側の音量だけを変えても変わらない場合は、スピーカー以降の経路が疑われます。イヤホンやヘッドホンではノイズが出ないかも比べます。ヘッドホンでも同じなら、PC側の出力設定やドライバーを疑う材料になります。

確認のためだけに音量を大きくしすぎず、耳を痛める音量は避けます。

## ケーブルと接続を確認する

オーディオケーブルは、しっかり奥まで挿さっているか、ぐらつきがないかを見ます。ケーブルが断線しかけていると、触る角度でノイズが変わることがあります。別のケーブルや、別の出力ポートで比べます。Bluetoothスピーカーは、接続中の機器をPCだけにして、別の機器でも同じか確認します。

## 電源まわりの配置を見直す

スピーカーのケーブルが電源ケーブルやACアダプターに長く並走していると、ノイズを拾うことがあります。離して配線し直して比べます。USBスピーカーはハブを外してPC本体に直接つなぎます。電源タップを変えたり、別のコンセントで試したりすると、電源側の影響かどうか分けられます。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 音量と一緒に大きくなる | スピーカー以降 | ケーブル、電源、別経路 |
| ケーブルを触ると変わる | ケーブル | 挿し込み、別ケーブル |
| ヘッドホンでも聞こえる | PC側の出力 | 出力デバイス、ドライバー |
| 特定の機器だけ聞こえる | その機器 | 接続し直し、別機器 |

## 音声設定とドライバーを確認する

Windowsの「設定」→「システム」→「サウンド」で、出力デバイスが目的のスピーカーになっているかを確認します。Microsoftの「Fix sound or audio problems in Windows」では、出力デバイスの選択やドライバーの更新が案内されています。Windows Updateで推奨ドライバーを確認し、音響効果がノイズを強めていないか、アプリ側の設定も見ます。

ここまでで直らない場合は、別のスピーカーや別のPCで切り分けたうえで、メーカーに相談します。

## まとめ

- 音量でハム音が変わるか、ヘッドホンと比べて発生箇所を分ける
- ケーブルの挿し込みと別ケーブル、別ポートを試す
- 電源ケーブルとの並走を解消し、ハブ経由を外して比べる
- 出力デバイスとドライバーを確認し、別機器で切り分けてから相談する

聞き取り環境は[在宅ワークのヘッドセット選び](/sns-affiliate-loop/2026/12/09/iteration-098-home-office-headset/)、音声の切り分けは[Web会議の音声チェック](/sns-affiliate-loop/2026/12/11/iteration-144-web-meeting-audio-check/)も参考にしてください。

あわせて読みたい: [Bluetoothイヤホンで音が遅れるとき — 接続モードと音声設定から順に確認する](/sns-affiliate-loop/2026/12/15/bluetooth-audio-delay/)、[Web会議で自分の映像が反転して見えるとき — プレビューの仕様からカメラ設定まで順に確認する](/sns-affiliate-loop/2026/12/15/webcam-mirror-display/)、[PCが勝手にシャットダウンするとき — 異常な熱やにおいがある場合の対応から順に確認する](/sns-affiliate-loop/2026/12/15/pc-sudden-shutdown/)

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft サポート「Fix sound or audio problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/audio/fix-sound-or-audio-problems-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Automatically get recommended and updated hardware drivers」: [ページ](https://support.microsoft.com/en-us/windows/hardware/drivers/automatically-get-recommended-and-updated-hardware-drivers) (確認日: 2026-12-15)
- Microsoft サポート「Fix Bluetooth problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows) (確認日: 2026-12-15)

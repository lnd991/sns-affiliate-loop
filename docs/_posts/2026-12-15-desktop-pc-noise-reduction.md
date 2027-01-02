---
published: false
layout: post
title: "デスクトップPCのノイズを減らす — 音の種類を分けて負荷・通気・設置の順に確認する"
description: "デスクトップPCの動作音が気になるときに、音の種類と発生源を分け、負荷と電源設定、ほこりと通気、置き場所と振動、ファン設定の順で減らす手順を整理します。"
category: device
translation_key: desktop-pc-noise-reduction
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56004.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E5%86%B7%E5%8D%B4%E3%83%95%E3%82%A1%E3%83%B3%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

デスクトップPCの音が気になるとき、いきなりファンやケースを買い替える前に、音の種類と発生源を分けると効果の見込みが立てやすくなります。設定・通気・設置の順で見直す手順を整理します。擦れる音や異音がある場合は、[PCファンの異音が気になるとき](/sns-affiliate-loop/2026/12/09/iteration-066-used-pc-windows11/)の切り分けも参考にしてください。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="デスクトップPCのノイズ対策は音の切り分け、負荷と設定、ほこりと通気、置き場所と振動の順に確認する">
<defs><marker id="arr-desktop-pc-noise-reduction" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 音の切り分け</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-desktop-pc-noise-reduction)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 負荷・設定</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-desktop-pc-noise-reduction)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. ほこり・通気</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-desktop-pc-noise-reduction)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 設置・振動</text>
</svg>
<figcaption>一度に全部を変えず、音の切り分けから順に進めると、効いた対策だけを残せます。</figcaption>
</figure>

## まず音の種類と発生源を切り分ける

PCの音は「空気の音」「振動の音」「機械の音」に分けられます。

電源を入れたままケースを開けたり、ファンに手を入れたりしないでください。側面に触れて音が変わるか、吸気・排気・電源・HDDのどこが大きいかを聞き比べると候補を絞れます。作業中だけ大きいなら負荷、起動直後から大きいなら通気や設定を疑います。

## 負荷と電源設定を見直す

タスクマネージャーでCPU・ディスクの使用率が高いアプリを確認します。大量のブラウザタブ、更新の適用中、バックアップ中は負荷が上がり、ファンが回りやすくなります。Microsoftも、常駐アプリやバックグラウンド実行を減らすことを案内しています。

「設定」→「システム」→「電源とバッテリー」→「電源モード」では、性能と消費電力のバランスを選べます。MicrosoftはSurface向けの案内で、「推奨」はファンの回転を抑えて静かになり、「最高のパフォーマンス」は速くなる代わりに熱とファン音が増えると説明しています。静かさを優先するなら「推奨」や「バランス」にし、重い作業のときだけ性能を上げます。コマンドに慣れていれば、`powercfg /energy`で省電力の問題を、`powercfg /requests`でスリープを妨げるアプリを確認できます。

## ほこりと通気を確保する

電源を切り、電源ケーブルを抜いてから、吸気口・排気口・フィルターのほこりを見ます。ほこりが詰まると冷却効率が落ち、ファンが長く回ります。Intelは過熱時の症状として「CPU・システムファンの音が大きすぎる」ことを挙げ、ファンのほこり、動作、通気、BIOSの既定値の確認を案内しています。ケースは壁や棚に密着させず、布で覆わないようにします。内部の清掃は分解を伴い、保証に影響することがあるため、不安ならメーカーに相談してください。日常の手入れは[在宅ワークのPCメンテナンス](/sns-affiliate-loop/2026/12/21/used-pc-for-remote-work/)、熱の面は[デスクトップPCの夏の熱対策](/sns-affiliate-loop/2026/12/09/iteration-066-used-pc-windows11/)にまとめています。

## 置き場所と振動・共鳴を減らす

机の上なら、吸排気をふさがずに離せないか検討します。ただし、じゅうたんの上に直置きすると吸気がふさがる機種もあるため、底面の吸気口を確認してください。

薄い机や棚は、PCの振動が伝わって「ブーン」と響くことがあります。設置面にゴム製の足やマットを挟む、ネジを増し締めする、上に物を置かない、ケーブルをファンから離す、といった変更をひとつずつ試し、良くなったものだけを残します。

## ファン設定と点検の判断

BIOS/UEFIには、ファンカーブや静音寄りのプリセットがある機種があります。触る場合は現在値をメモし、一度にひとつだけ変えます。回転数を下げすぎるとCPUやGPUが高温になるため、変更後は温度表示を確認し、重い作業でも問題がないか確かめます。意味が分からない項目は触らないでください。

「キーン」「シャリシャリ」「カリカリ」が続く場合は、設定で消そうとせず、使用を控えてメーカーに相談します。HDDのカリカリ音は、まず重要なファイルをバックアップし、保証期間を確認して、自分で分解しないでください。

| 聞こえる音 | 疑うところ | まず試すこと |
| --- | --- | --- |
| 連続する「ゴーッ」 | ファン・通気 | 負荷を下げる、ほこりを取る、吸排気を空ける |
| 低い「ブーン」 | HDD・電源・共振 | 設置面を変える、防振マット、ネジの増し締め |
| 「カタカタ」「ビリビリ」 | パネル・ケーブル | パネルを留め直す、ケーブルをファンから離す |
| 「キーン」「カリカリ」 | ファン軸・HDD | 使用を控える、バックアップ、メーカーに相談 |

## まとめ

- 音を「空気・振動・機械」に分け、大きい場所を聞き比べてから手を入れる
- タスクマネージャーと電源モードで負荷と設定を見直す
- 電源を切ってから、ほこりと吸排気の通り道を確保する
- 置き場所を離し、振動と共鳴をひとつずつ試して減らす
- 機械的な異音は設定で消さず、バックアップとサポート相談を優先する

## 参考資料

- Microsoft サポート「Fan behavior and fan noise in a Surface device」（Surface向けの案内）: [ページ](https://support.microsoft.com/en-us/surface/performance/fan-behavior-and-fan-noise-in-a-surface-device) (確認日: 2026-12-15)
- Microsoft サポート「Tips to improve PC performance in Windows」: [ページ](https://support.microsoft.com/en-us/topic/b3b3ef5b-5953-fb6a-2528-4bbed82fba96) (確認日: 2026-12-15)
- Microsoft Learn「Powercfg command-line options」: [ページ](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options) (確認日: 2026-12-15)
- Intel「Overheating Symptoms and Troubleshooting for Intel® Boxed Processors」: [ページ](https://www.intel.com/content/www/us/en/support/articles/000005791/processors.html) (確認日: 2026-12-15)

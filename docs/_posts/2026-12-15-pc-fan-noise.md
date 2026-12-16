---
layout: post
title: "PCファンの異音が気になるとき — 負荷と吸排気から順に確認する"
description: "PCファンの異音が気になるときに、CPUの負荷、吸気と排気の通り道、置き場所と再起動、異音が続く場合の点検の順で確認する手順を整理します。"
category: device
translation_key: pc-fan-noise
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56035.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E5%86%B7%E5%8D%B4%E3%83%95%E3%82%A1%E3%83%B3&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

PCのファン音が急に大きくなったとき、故障とは限らず、CPUの負荷が高いだけのことも多くあります。逆に、負荷が低いのに異音が続く場合は、ほこりやファンの劣化も考えられます。まず負荷と吸排気を確認し、異音の種類を見分けます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="ファンの異音は負荷を見る、吸排気を空ける、置き場所と再起動、点検の順に確認する">
<defs><marker id="arr52006" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 負荷を見る</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52006)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 吸気・排気</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52006)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 置き場所・再起動</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52006)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 続くときは点検</text>
</svg>
<figcaption>動画編集や更新作業の直後は回転数が上がるため、タイミングも見ます。</figcaption>
</figure>

## CPUの負荷を確認する

タスク マネージャーを開き、CPUやディスクの使用率が高いアプリがないかを見ます。ブラウザのタブを大量に開いている、更新プログラムの適用中、といった状況ではファンが回りやすくなります。Microsoftも、Surfaceが熱くなる場合の確認として、バックグラウンドで負荷の高いアプリがないかを挙げています。負荷の高いアプリを閉じて音が静まるなら、故障ではなく一時的な負荷です。

## 吸気と排気の通り道を空ける

ノートPCは底面や側面の通気口、デスクトップは背面の排気口がふさがれていないかを見ます。布団や膝の上など、柔らかいものの上で使うと吸気がふさがれます。通気口にほこりが詰まっている場合は、電源を切ってから柔らかいブラシで軽く取り除きます。分解して内部を掃除する場合は、保証や感電のリスクがあるため、無理をせずメーカーの案内に従います。

## 置き場所と再起動を見直す

PCを壁際や棚の中に押し込むと、排気の熱がこもります。周囲に少し空間をあけます。Windows Updateの適用直後はバックグラウンド処理が続くため、再起動して様子を見ます。Microsoftの「What to try if your Surface feels too warm」でも、熱くなる場合の対処としてアプリの確認と再起動が案内されています。音が「カラカラ」という擦れる音に変わった場合は、異物の混入も考えられます。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 作業中だけ音が大きい | CPU負荷 | タスクマネージャーで高いアプリを見る |
| 常にファンが回る | 更新・常駐アプリ | 再起動、スタートアップの見直し |
| 擦れるような音 | 異物・ファン劣化 | 通気口の確認、点検を検討する |
| 熱くて動作が重い | 吸排気の詰まり | 通気口のほこり、置き場所 |

## 異音が続くときは点検を依頼する

負荷が低いのに異音が続く、焦げたにおいがする、電源が落ちるといった症状がある場合は、使用を控えてメーカーのサポートに相談します。Microsoftの「Fan behavior and fan noise in a Surface device」でも、ファンの動作が通常の範囲かどうかを説明しています。保証期間内かどうかを確認してから、修理の申し込みをします。自分で分解すると保証の対象外になる機種もあるため、注意します。

## まとめ

- タスクマネージャーで負荷の高いアプリがないか確認する
- 通気口がふさがれていないか、ほこりが詰まっていないかを見る
- 置き場所に空間をあけ、更新後は再起動して様子を見る
- 負荷が低いのに異音が続く場合は使用を控え、メーカーに点検を相談する

PCまわりの手入れは[在宅ワークPCのメンテナンス](/sns-affiliate-loop/2026/12/09/iteration-079-home-office-pc-maintenance/)、中古PCの見方は[中古PCとWindows 11](/sns-affiliate-loop/2026/12/09/iteration-066-used-pc-windows11/)も参考にしてください。

あわせて読みたい: [デスクトップPCを夏に使うときの熱対策 — 置き場所・吸排気・ファン・負荷を順に確認する](/sns-affiliate-loop/2026/12/15/desktop-pc-summer-heat/)

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft サポート「Fan behavior and fan noise in a Surface device」: [ページ](https://support.microsoft.com/en-us/surface/performance/fan-behavior-and-fan-noise-in-a-surface-device) (確認日: 2026-12-15)
- Microsoft サポート「What to try if your Surface feels too warm」: [ページ](https://support.microsoft.com/en-us/surface/performance/what-to-try-if-your-surface-feels-too-warm) (確認日: 2026-12-15)

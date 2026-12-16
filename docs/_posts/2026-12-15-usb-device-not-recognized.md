---
layout: post
title: "USB機器が認識しないとき — ポートとケーブルから順に切り分ける"
description: "USB機器が認識しないときに、別のポートとハブを外す確認、ケーブルの交換、デバイスマネージャーでの状態確認、別のPCでの切り分けの順で手順を整理します。"
category: device
translation_key: usb-device-not-recognized
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56024.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB%E3%83%8F%E3%83%96&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

USB機器を挿しても反応がないとき、機器の故障とは限らず、ポートやケーブル、ハブが原因であることが多くあります。まず別のポートに直接つなぐなど、負担の少ない切り分けから試します。デバイスマネージャーで状態を見ると、原因の絞り込みがしやすくなります。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="USB機器が認識しないときは別ポートと直結、ケーブル交換、デバイスマネージャー、別PC確認の順に見る">
<defs><marker id="arr52007" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 別ポート・直結</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. ケーブル交換</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. デバイス確認</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 別PCで確認</text>
</svg>
<figcaption>ハブ経由で不安定になる機器は少なくありません。一度直結で試します。</figcaption>
</figure>

## 別のポートに直結してみる

USBハブを使っている場合はハブを外し、PC本体のポートに直接つないでみます。前面ポートではなく背面ポートなど、別のポートにも変えます。機器の電源が入っているか、スイッチがある機種はオンになっているかも確認します。MicrosoftのUSB-Cサポートでも、別のポートやケーブルでの確認が案内されています。挿し直しのときに、コネクタの向きやゴミの詰まりも見ます。

## ケーブルを交換してみる

充電専用ケーブルはデータ通信ができず、機器が認識しない原因になります。データ転送対応のケーブルに替えて試します。ケーブルが長すぎたり、途中で断線していたりする場合も、短い別のケーブルで比べます。USB-Cケーブルは、転送速度や映像出力の対応が製品によって異なるため、機器付属のケーブルで試すのが確実です。ケーブルを替えて直るなら、機器本体の故障ではありません。

## デバイスマネージャーで状態を見る

デバイスマネージャーを開き、機器名が表示されるか、警告マークや不明なデバイスがないかを見ます。Microsoftの「Error codes in Device Manager in Windows」では、エラーコードごとに考えられる原因と対処がまとめられています。一覧にない場合は、PCの再起動後に挿し直します。ドライバーの更新は、メーカーの公式ページから行うのが安全です。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| ハブ経由だけ認識しない | ハブ・電源供給 | ハブを外して直結する |
| 充電はされるがデータが見えない | ケーブル | データ転送対応ケーブルに替える |
| 警告マークが出ている | ドライバー・エラコード | デバイスマネージャーでコードを確認する |
| どのPCでも認識しない | 機器本体 | コネクタの破損や故障を検討する |

## 別のPCで試してから判断する

同じ機器を別のPCにつないで認識するかで、PC側か機器側かを分けられます。逆に、別のUSB機器を今のPCで試すのも有効です。どのPCでも認識しない場合は、ケーブルやコネクタの破損、機器の故障が考えられます。メーカーのサポートに、試した手順とエラーの表示を伝えて相談します。データの保存が必要な機器は、無理に分解せず相談します。

## まとめ

- ハブを外してPC本体の別のポートに直結してみる
- データ転送に対応したケーブルに替えて試す
- デバイスマネージャーで警告マークやエラーコードを確認する
- 別のPCでも認識しない場合は機器側の故障を考え、メーカーに問い合わせる

PCまわりの手入れは[在宅ワークPCのメンテナンス](/sns-affiliate-loop/2026/12/09/iteration-079-home-office-pc-maintenance/)、中古PCの見方は[中古PCとWindows 11](/sns-affiliate-loop/2026/12/09/iteration-066-used-pc-windows11/)も参考にしてください。

あわせて読みたい: [USBハブ経由で機器が切れるときの確認 — ハブを外して直接つなぐ切り分け](/sns-affiliate-loop/2026/12/15/usb-hub-device-drop/)、[スマホの充電が遅いときの確認 — ケーブル・充電器と温度から順に分ける](/sns-affiliate-loop/2026/12/15/smartphone-charging-slow/)

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft サポート「Fix USB-C problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/usb/fix-usb-c-problems-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Error codes in Device Manager in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/drivers/error-codes-in-device-manager-in-windows) (確認日: 2026-12-15)

---
layout: post
title: "LANケーブルのランプがつかないときの確認 — 挿し込み・ポート・ケーブル・設定の順に見る"
description: "有線LANのリンク信号ランプが点かないときに、ケーブルの挿し込み、ポートの選び方、ケーブル自体、PC側のネットワーク設定の順で切り分ける手順を整理します。"
category: network
translation_key: lan-cable-link-light
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53013.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FLAN%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

有線LANのランプがつかないとき、ケーブルが抜けかけているだけの場合も珍しくありません。ただし、ポートの選び間違い、ケーブル自体の断線、PC側の設定が無効になっている場合もあります。挿し込みから順に、負担の少ない確認を積み重ねます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="LANケーブルのランプは挿し込み、ポート、ケーブル、設定の順に確認する">
<defs><marker id="arr53013" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 挿し込み</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53013)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. ポート</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53013)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. ケーブル</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53013)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. PCの設定</text>
</svg>
<figcaption>ランプは両端で見ることで、どこで途切れているかが見えます。</figcaption>
</figure>

## 両端の挿し込みを確かめる

最初に、PC側とルーターやハブ側の両端を確かめます。コネクターのツメが引っかかっているか、奥まで入っているかを見て、一度抜いて挿し直します。家具の裏など見えない場所では、ケーブルがドアやキャスターに挟まれて傷んでいないかも確認します。半分だけ挿さっている状態では、ランプがつかないことがあります。

## ポートの選び方を見る

挿し直してもつかない場合は、刺したポートを確認します。ルーターのLANポートではなく、インターネット接続用のポートに挿してしまうとつながりません。ハブを使っている場合は、ハブ側の電源と、つないだポートのランプも見ます。Microsoftの有線接続の案内でも、ケーブルの接続状態の確認から始めるよう案内されています。別のLANポートに挿し替えて点くのなら、ポート側の問題です。

## ケーブル自体を疑う

別のポートでもつかない場合は、ケーブルを別のものに替えて試します。家にある予備ケーブルや、短いケーブルでPCとルーターを直接つなぐと切り分けがはっきりします。コネクターのツメが折れたケーブル、外皮がつぶれたケーブルは見た目に分かりやすいものです。直接つないで点けば、元に戻す過程で配線のどこかに問題があることも分かります。

## PC側の設定を確認する

ケーブルを替えてもつかない場合は、PC側の有線LANが無効になっていないかを見ます。Windowsではネットワーク設定からアダプターの状態を確認し、無効なら有効化します。USB接続のLANアダプターを使っている場合は、別のUSBポートに挿し替える、ハブを経由せず直接つなぐ切り分けも有効です。

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 両端ともランプが消えている | 挿し込み・ケーブル | 挿し直し、別のケーブルで直接接続 |
| 片端だけ点いている | ポート | 別のLANポートに挿し替え |
| ケーブルを替えたら点いた | ケーブル | 元のケーブルは使わず保管・交換 |
| どのケーブルでも点かない | PC側の設定 | アダプターの有効化、USBポート変更 |

## まとめ

- 両端の挿し込みとケーブルの傷みを先に確認する
- WANポートではなくLANポートに挿しているか確かめる
- 予備ケーブルと短いケーブルで直接つないで切り分ける
- それでも点かなければPC側のアダプター設定とUSBポートを見る

回線全体の見直しは[在宅ワークのためのインターネット回線](/sns-affiliate-loop/2026/12/09/iteration-068-home-internet-line/)、ネットワーク環境の確認は[在宅ワークのネットワーク環境](/sns-affiliate-loop/2026/12/09/iteration-139-home-office-network/)も参考にしてください。

## 参考資料

- Microsoft サポート「Fix Ethernet connection problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-ethernet-connection-problems-in-windows) (確認日: 2026-12-15)
- バッファロー「よくあるご質問」: [ページ](https://www.buffalo.jp/support/faq/) (確認日: 2026-12-15)
- TP-Link 日本「ルーターのWi-Fiが不安定な時はどうすればいいですか？」: [ページ](https://www.tp-link.com/jp/support/faq/722/) (確認日: 2026-12-15)

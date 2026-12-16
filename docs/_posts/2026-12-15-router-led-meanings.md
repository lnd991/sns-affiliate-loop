---
layout: post
title: "ルーターのランプの意味を確認する — 電源・回線・Wi-Fi・LANの順に見る"
description: "ルーターのランプが点かない・赤く点滅するなどで困ったときに、電源、回線側の接続、Wi-Fi、LANポートの順で、型番ごとの説明書と照らしながら確認する手順を整理します。"
category: network
translation_key: router-led-meanings
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53011.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

ルーターのランプは、どの色がどの状態を表すかが機種ごとに違うため、一般論だけで判断すると見当違いになりがちです。まずは電源が入っているか、そのうえで回線側の接続、Wi-Fi、LANポートと順に絞り込み、最後に自分の型番の説明書でランプの意味を確認します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="ルーターのランプは電源、回線、Wi-Fi、LANの順に確認する">
<defs><marker id="arr53011" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 電源</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53011)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 回線</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53011)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Wi-Fi</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53011)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. LAN・説明書</text>
</svg>
<figcaption>ランプの色だけで決めつけず、上流から順に確認します。</figcaption>
</figure>

## まず電源まわりを見る

電源ランプが消えているときは、ルーター本体の故障と決める前に、電源ケーブルやACアダプターの差し込み、コンセント側のスイッチを確認します。タップに通している場合はタップ側が切れていないかも見ます。点滅しているときは、起動中なのか異常なのかを型番の説明書で照らします。機種によっては、点滅が正常な起動手順を表すものもあります。

## 回線側のランプで切り分ける

電源が入ったら、光回線の終端装置やモデムとの接続を示すランプを見ます。ルーターはついているのにインターネットが使えない場合、ここが消えていたり異常を示していたりすると、ルーター側でいくら設定を見直しても直りません。ケーブルがWANポートに正しく挿さっているか、ケーブルを挿し直せるかを確認し、それでも異常が続く場合は回線事業者や機器メーカーのサポートで、ランプの状態をそのまま伝えます。

## Wi-FiとLANのランプを見る

Wi-Fiランプが消えているときは、無線機能が意図せず切れている可能性があります。ルーター本体のWi-Fiスイッチや、管理画面の設定を確認します。LANポートのランプは、挿したポートだけを見ます。つながっていないポートまで消えているのは異常ではありません。Appleのルーター設定ガイドでも、機器側の設定変更の前に接続状態の確認が前提とされています。

## 症状と疑う場所

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| すべてのランプが消えている | 電源 | ケーブル、ACアダプター、コンセント、タップ |
| 電源だけ点いている | 回線側 | WANケーブル、終端装置側のランプ |
| Wi-Fiだけ使えない | 無線設定 | Wi-Fiスイッチ、管理画面の無線設定 |
| 有線だけ使えない | LAN側 | ポート番号、ケーブルの挿し込み |

バッファローやTP-Linkの公式FAQでも、型番ごとにランプの意味や接続手順が案内されています。色の名前だけで判断せず、自分の機種のページで同じランプ名を探すのが確実です。

## まとめ

- まず電源ケーブルとコンセントを確認し、電源ランプから見る
- 回線側のランプが異常なら、ルーター設定より上流を確認する
- Wi-FiとLANはポートや機能ごとに別々に見る
- ランプの意味は機種ごとに違うため、必ず型番の説明書で照らす

回線そのものの選び方は[在宅ワークのためのインターネット回線](/sns-affiliate-loop/2026/12/09/iteration-068-home-internet-line/)、自宅ネットワーク全体の確認は[在宅ワークのネットワーク環境](/sns-affiliate-loop/2026/12/09/iteration-139-home-office-network/)も参考にしてください。

この記事にはアフィリエイト広告を含みます。

## 参考資料

- バッファロー「よくあるご質問」: [ページ](https://www.buffalo.jp/support/faq/) (確認日: 2026-12-15)
- TP-Link 日本「ルーターのWi-Fiが不安定な時はどうすればいいですか？」: [ページ](https://www.tp-link.com/jp/support/faq/722/) (確認日: 2026-12-15)
- Apple Support「Recommended settings for Wi-Fi routers and access points」: [ページ](https://support.apple.com/en-us/102766) (確認日: 2026-12-15)

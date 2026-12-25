---
layout: post
title: "名前解決ができないときの切り分け — DNSから順に確認する"
description: "名前解決ができないときに、IPアドレスでつながるか、DNSキャッシュ、DNSサーバーの設定、ルーター側の順で切り分ける手順を整理します。"
category: network
translation_key: dns-not-resolving
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52012.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

「サーバーが見つかりません」と表示されるのに、Wi-Fi自体はつながっていることがあります。このとき疑うのは、名前解決を担当するDNSです。IPアドレスで接続できるかどうかで切り分けると、原因の場所が見えてきます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="名前解決ができないときはIP接続、キャッシュ、DNS設定、ルーターの順に確認する">
<defs><marker id="arr52012" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. IPで接続確認</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. キャッシュ</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. DNS設定</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. ルーター側</text>
</svg>
<figcaption>名前で開けないときに、数字のまま開けるかで、DNSの問題かどうかが分かります。</figcaption>
</figure>

## IPアドレスでつながるか確認する

最初に、名前ではなくIPアドレスの数字で相手に届くかを見ます。Windowsではコマンドプロンプトで `ping` を使い、既定のゲートウェイやDNSサーバーへ応答があるかを確認します。`ipconfig` で現在のIPアドレスとDNSサーバーを確認するのが出発点です。数字でつながるのに名前で開けない場合は、回線やWi-Fiではなく、名前解決側の問題です。

## DNSキャッシュを消す

古い解決結果がキャッシュに残っていると、相手先のアドレスが変わった直後などに名前解決が失敗することがあります。Windowsでは `ipconfig /flushdns` でDNSクライアントキャッシュを消去できます。Microsoft Learnの `ipconfig` の解説にも、このオプションが記載されています。消したあとにもう一度ブラウザで開き直します。

## 名前で引いてみる

`nslookup` を使うと、指定した名前に対してDNSサーバーが何を返すかを確認できます。Microsoft Learnの `nslookup` の解説では、DNSサーバーへの問い合わせ方法が説明されています。名前が引けない、タイムアウトする、といった結果が返れば、DNSサーバー側の設定や応答の問題を疑います。Google Public DNSのトラブルシューティングでも、DNSへの問い合わせが届いているかを確認する手順が案内されています。

## DNSサーバーの設定とルーター側を見る

IPアドレスの取得が自動設定の場合、DNSサーバーもルーターから渡されるのが通常です。PC側で手動のDNS設定を入れている場合は、一時的に自動設定に戻して試します。どの機器でも名前解決ができない場合は、ルーター側のDNS設定や、ルーターの再起動で解消することがあります。設定を変更した直後から不調になった場合は、その変更を戻すことを優先します。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 名前だけ開けない | DNSキャッシュ・設定 | `ipconfig /flushdns`、自動設定に戻す |
| IPでも届かない | 回線・Wi-Fi | `ping` でゲートウェイへの応答 |
| 特定のサイトだけ開けない | 相手側の名前解決 | `nslookup` で引けるか確認 |
| 全機器で開けない | ルーター側 | DNS設定と再起動 |

## まとめ

- 名前で開けないときは、まずIPアドレスで届くかを確認する
- `ipconfig` で現在の設定を見て、キャッシュは `/flushdns` で消す
- `nslookup` でDNSサーバーの応答を確認する
- 全機器で起きる場合は、ルーター側の設定と再起動を確認する

回線そのものの確認は[自宅インターネット回線の選び方](/sns-affiliate-loop/2026/12/09/iteration-068-home-internet-line/)、家全体のネットワーク環境は[在宅ワークのホームオフィスネットワーク](/sns-affiliate-loop/2026/12/09/iteration-139-home-office-network/)も参考にしてください。

あわせて読みたい: [VPNに接続できないときの確認 — 回線・ログイン情報・アプリ設定・社内連絡の順に切り分ける](/sns-affiliate-loop/2026/12/15/vpn-connection-fails/)、[LANケーブルのランプがつかないときの確認 — 挿し込み・ポート・ケーブル・設定の順に見る](/sns-affiliate-loop/2026/12/15/lan-cable-link-light/)、[リモートデスクトップの遅延の切り分け — 回線・相手先PC・表示負荷・時間帯の順に見る](/sns-affiliate-loop/2026/12/15/remote-desktop-lag/), [IPv6でつながらないとき — 回線・ルーター・端末を切り分ける](/sns-affiliate-loop/2026/12/15/ipv6-connection-trouble/)、[5GHzのSSIDが見えないとき — 端末とルーターの両方を確認する](/sns-affiliate-loop/2026/12/15/wifi-5ghz-invisible/)

## 参考資料

- Microsoft Learn「ipconfig」: [ページ](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (確認日: 2026-12-15)
- Microsoft Learn「nslookup」: [ページ](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) (確認日: 2026-12-15)
- Google for Developers「Troubleshooting | Public DNS」: [ページ](https://developers.google.com/speed/public-dns/docs/troubleshooting) (確認日: 2026-12-15)

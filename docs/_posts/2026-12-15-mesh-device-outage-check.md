---
layout: post
title: "メッシュWi-Fi機器の障害かどうかを確かめる — 子機オフラインと回線停止を分ける手順"
description: "メッシュWi-Fiの子機がオフラインと表示されるときに、機器の故障か、置き場所・配線・回線やサービスの停止かを順に切り分ける確認手順を整理します。"
category: network
translation_key: mesh-device-outage-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52224.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%A1%E3%83%83%E3%82%B7%E3%83%A5Wi-Fi%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

メッシュWi-Fiで「子機がオフライン」「ネットワークにつながりません」と表示されると、まず機器の故障を疑いたくなります。しかし実際には、子機の電源や置き場所、親機との距離、回線事業者の停止、アプリ側のサービス停止など、原因はいくつかに分かれます。ここでは、1台だけか家全体かを見分けながら、機器の障害かどうかを確かめる順番を整理します。アプリの名称やメニューはメーカーごとに違うため、操作は利用中の機器の公式ヘルプに読み替えてください。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="メッシュWi-Fiの障害確認は、影響範囲、アプリの表示、配線と電源、再起動、回線とサービスの状況の順に進む">
<defs><marker id="arr-mesh-device-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 影響範囲</text>
<path d="M155 75H180" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-outage-check)"/>
<rect x="185" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="255" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. アプリ表示</text>
<path d="M330 75H355" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-outage-check)"/>
<rect x="360" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="430" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 配線・電源</text>
<path d="M505 75H530" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-outage-check)"/>
<rect x="535" y="45" width="120" height="60" rx="10" fill="#312e81"/>
<text x="595" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 再起動</text>
<path d="M660 75H685" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-outage-check)"/>
<rect x="690" y="45" width="100" height="60" rx="10" fill="#312e81"/>
<text x="740" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. 回線</text>
</svg>
<figcaption>子機から外側へ順に見ると、機器の故障と回線の停止を取り違えにくくなります。</figcaption>
</figure>

## まず「1台だけ」か「全部」か

メッシュWi-Fiは親機（ルーター）と子機（ポイント）で構成されます。症状の範囲によって、疑う場所が変わります。

| 症状 | 先に疑うもの | 最初にやること |
| --- | --- | --- |
| 子機1台だけオフライン | 子機の電源・距離・配線 | 子機を近づけ、電源を入れ直す |
| 家じゅうの機器がつながらない | 親機・モデム・回線 | 有線や別回線で比較する |
| アプリではオフライン、通信はできる | アプリ表示・設定 | 公式のメッシュテストを見る |
| 特定の端末だけつながらない | 端末側 | 別の端末で同じか試す |

「1台だけ」ならメッシュ全体の故障とは限らず、「全部」なら子機より親機か回線を先に見ます。

## アプリの「オフライン」表示だけで判断しない

アプリの表示は、機器そのものの故障とは限りません。公式ヘルプでは、メッシュテストでオフラインと表示される場合の確認や、インターネットにはつながっているのにアプリでオフラインと表示されるときの対処が案内されています。後者では、IPv6を一時的に無効にしたり、電源ケーブルで再起動したりする手順が示されています。設定を変える前に、現在の値と変えた日時をメモし、一度に一つだけ試します。

## 配線と電源を先に見る

- モデムと親機のWANポートが確実に差さっているか
- 子機の電源が入り、コンセントから抜けていないか
- 有線バックホールならLANケーブルの接続先が正しいか
- 子機が親機から離れすぎていないか

公式ヘルプでも、ケーブルの緩みや断線、電源の確認が最初の手順になっています。子機だけがオフラインなら、ルーターや別の子機に近づけて改善するかを試します。距離が原因なら、機器を買い替えても同じ症状が再発します。設置場所の考え方は[メッシュWi-Fiの導入前確認](/sns-affiliate-loop/2026/12/11/mesh-wifi-checklist/)も参考にしてください。

## 再起動は「モデム→親機→子機」の順で

公式ヘルプの手順では、すべてのネットワーク機器を電源から外し、ランプが消えたことを確認してから、モデムだけを先に入れ、起動を待ってから親機、その後に子機・追加ルーターの順で電源を入れます。再起動後はメッシュテストを行い、各ポイントが認識されるかを見ます。いきなり初期化（ファクトリーリセット）はせず、まず再起動と配線の確認までに留めます。

## 回線やサービスの停止と比べる

家じゅうの機器が同時にオフラインになったときは、メッシュ機器より外側の停止も疑います。

- スマートフォンをモバイル回線にして同じサイトが開けるか
- 回線事業者やプロバイダの障害情報が出ていないか
- メーカーのステータスページに障害が出ていないか
- 有線で親機につないでも同じ症状か

公式ヘルプでは、ISPの障害確認や、メーカーのサービス状況ダッシュボードの確認も案内されています。停止中は初期化やアカウントのリンク解除をせず、復旧を待つのが基本です。回線側の見分け方は[プロバイダ障害かどうかを確かめる手順](/sns-affiliate-loop/2026/12/15/iteration-161-network-provider-outage/)にまとめています。

## まとめ

- 子機1台だけなら、距離・電源・配線を先に確認する
- 全部なら、親機・モデム・回線・サービス停止の順に外側へ広げる
- アプリのオフライン表示だけで故障と断定せず、メッシュテストと公式状況ページを合わせて見る
- 再起動はモデム→親機→子機の順。設定変更は一つずつ記録する
- 初期化は最後の手段にし、停止中は行わない

## 参考資料

- Google「Google Nest Wifi Pro、Google Nest Wifi、Google Wifi のネットワークが動作しない」: [ページ](https://support.google.com/googlehome/answer/13151717?hl=ja) (確認日: 2026-12-15)
- Google「Nest Wifi または Google Wifi デバイスを再起動する」: [ページ](https://support.google.com/googlehome/answer/6272001?hl=ja) (確認日: 2026-12-15)
- Google「Google Home、Google Nest、および関連サービスの状況と停止を確認する」: [ページ](https://support.google.com/googlehome/answer/18909131?hl=ja) (確認日: 2026-12-15)

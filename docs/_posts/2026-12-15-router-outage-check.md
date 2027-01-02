---
redirect_from:
  - /2026/12/15/iteration-163-network-router-password/
  - /2026/12/15/mobile-router-replacement/
  - /2026/12/15/repeater-placement/
  - /2026/12/15/router-reboot-frequent/
  - /2026/12/15/vpn-connection-fails/
  - /2026/12/15/router-led-meanings/
layout: post
title: "ルーターの障害かどうかを確かめる — 回線・ルーター・端末を順に切り分ける"
description: "インターネットにつながらないときに、回線事業者の障害、ルーターの不調、端末側の問題を順に切り分ける確認手順を整理します。"
category: network
translation_key: router-outage-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52076.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%20Wi-Fi6%20%E3%83%A1%E3%83%83%E3%82%B7%E3%83%A5&tag=loopbg-22"
affiliate_advertiser: "Amazon（Wi-Fiルーター Wi-Fi6 メッシュ）"
---

**結論：**障害の原因がルーターの寿命なら、再起動では直りません。
**結論：つながらないときは、ルーターを疑う前に「回線側か端末側か」を切り分けます。** 事業者障害なら再起動しても変わらず、ルーター原因なら障害情報を待っても復旧しません。

インターネットが突然つながらなくなると、真っ先にルーターを疑いたくなります。しかし回線事業者の障害なら、ルーターを再起動しても交換しても変わりません。逆にルーターが原因なら、障害情報を待っても復旧しません。まず「回線側か、端末側か」を分けて確認します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="ルーターの障害を確かめるときは、症状の記録、ランプと管理画面、回線側の障害情報、直結での比較、再起動と相談の順に進む">
<defs><marker id="arr-router-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 症状を記録</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. ランプ・画面</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. 回線の障害情報</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 直結と比較</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 再起動・相談</text>
</svg>
<figcaption>回線側の可能性を先に消してから、ルーターと端末を疑うと遠回りが減ります。</figcaption>
</figure>

## まず症状を一文で記録する

切り分けの前に「いつから、どの端末で、何ができないか」をメモします。Webページが開けないのか、特定のアプリだけか、Wi-Fiにはつながっているのかで疑う場所が変わります。別の端末でも同じなら影響は広く、1台だけなら端末側の可能性が高いです。時刻も残します。

## ランプと管理画面で状態を見る

本体ランプは電源、回線側、LAN、Wi-Fiなどに分かれていることが一般的です。色や点灯・点滅の意味は機種ごとに違うため、見た目だけで故障と決めず取扱説明書と照らし合わせます。管理画面では、回線側の接続状態、IPアドレスの取得状況、ファームウェアの版を確認します。読み方は[ルーターのランプの意味を確認する記事](/sns-affiliate-loop/2026/12/15/router-outage-check/)で詳しく扱っています。

## 回線事業者・プロバイダの障害情報を見る

NTT東日本は、通信サービスの故障・障害・災害に関するお知らせを公式サイトで公開しています。契約している回線事業者とプロバイダの障害情報を同じ時間帯に確認してください。地域一括の障害やメンテナンス中なら、ルーターを触っても解決しません。停電や工事の影響も併せて見ます。

| 症状 | 先に疑う場所 | 確認のしかた |
| --- | --- | --- |
| 全端末でつながらない | 回線側・ルーター | 障害情報、ランプ、再起動 |
| 1台だけつながらない | 端末側 | 別端末で試す、端末のWi-Fi設定 |
| Wi-Fiは見えるが通信できない | ルーター〜回線 | 管理画面の接続状態 |
| 速度だけが出ない | 回線・電波・端末 | 直結との比較、測定条件をそろえる |

## 直結と比較して場所を絞る

可能なら、PCをルーターではなく回線終端装置（ONU・モデム）に直接つなぎ、同じサイトをルーター経由と比べます。TP-Linkも、ルーターを介す場合と介さない場合で同じ条件のダウンロードを比べる方法を案内しています。直結で改善するならルーター側、だめなら回線側やPC側が残ります。無線なら有線との違いも見ます。速度は[ルーターの速度が出ないときに確認すること](/sns-affiliate-loop/2026/12/15/fiber-line-slow-speed/)も参考になります。

## 再起動と配線を一つずつ確認する

再起動は、回線終端装置とルーターの電源を切り、少し待ってから回線終端装置、ルーターの順に入れ直すのが基本です。ケーブルは回線側とLAN側の差し込み先を間違えないようにします。TP-Linkも、再起動で速度が変わることがあると案内しています。何度も繰り返さず、1回ずつ結果を確認します。再起動後にIPアドレスを取得できない場合、DHCPの応答がない可能性があります。DHCPはアドレスを一定期間貸し出す仕組みで、応答がないと端末が期限切れまで古いアドレスを使い続けることがあります（RFC 2131）。

## それでも直らないときの相談先

回線側の障害がなく、直結でも改善せず、複数端末で同じ症状ならプロバイダまたは回線事業者へ相談します。直結では使えてルーター経由だけ不調なら、メーカーサポートが適切です。連絡前に型番、ファームウェアの版、発生時刻、ランプの状態、試した手順をまとめると説明が短く済みます。切断や再起動が頻発する場合は[ルーターの再接続や再起動が頻発するときの記事](/sns-affiliate-loop/2026/12/15/router-reconnects/)も確認してください。

## まとめ

- 最初に「回線側・ルーター・端末」のどこかを分け、症状と時刻を記録する
- ランプは機種ごとに意味が違うため、取扱説明書と管理画面で確認する
- 事業者の障害情報を見てから、直結との比較で原因の場所を絞る
- 再起動は一度ずつ結果を確かめ、直らなければ型番と経緯を添えて相談する

あわせて読みたい: [有線LANの障害かどうかを確かめる — ケーブル・ポート・回線を順に切り分ける](/sns-affiliate-loop/2026/12/15/wired-lan-outage-check/)、[光回線の障害かどうかを確かめる — ONUのランプと工事・故障情報で切り分ける](/sns-affiliate-loop/2026/12/15/fiber-line-outage-check/)、[VPNの障害かどうかを確かめる — 切り分けの順番と記録する項目](/sns-affiliate-loop/2026/12/15/vpn-outage-check/), [中継機の障害かどうかを確かめる — 親機・中継機・回線を順に切り分ける](/sns-affiliate-loop/2026/12/15/repeater-outage-check/)、[ONUの障害かどうかを確かめる — 電源・ランプ・ケーブルを順に点検する](/sns-affiliate-loop/2026/12/15/onu-outage-check/)、[メッシュWi-Fi機器の障害かどうかを確かめる — 子機オフラインと回線停止を分ける手順](/sns-affiliate-loop/2026/12/15/mesh-device-outage-check/)


## 統合した関連記事の要点

関連する記事の要点をここにまとめました。

### ルーターの管理パスワードを変える — 初期値から変更する手順と確認項目

- 管理パスワードを変える理由
- 変える前に控えておくこと
- 管理画面での変更手順
- パスワードの決め方

### モバイルルーターの機器を買い替える前に — 契約・バッテリー・設定の引き継ぎを確認する

- まず「契約」と「機器」を分けて考える
- 症状から、交換が必要かを見極める
- 新しい機器を選ぶときに確認すること
- 交換前に控えておく設定

### 中継機の置き場所を決める — 親機との距離・高さ・障害物を順に確認

- 中継機は「親機と使う部屋の間」に置く
- 高さと向きをそろえる
- 電波を吸うもの・反射するものを避ける
- 置き場所を変えたら、同じ条件で比べる

### ルーターの再起動が頻発するときの確認 — 電源と設置環境から見る

- 電源アダプタとコンセントを見る
- 設置場所の熱と通気を見る
- ファームウェアの状態を確認する
- 回線側と機器の切り分けをする

### VPNに接続できないときの確認 — 回線・ログイン情報・アプリ設定・社内連絡の順に切り分ける

- 自宅回線がつながっているかを見る
- ログイン情報と認証を確認する
- VPNアプリの設定を見る
- 接続先の案内を確認する

### ルーターのランプの意味を確認する — 電源・回線・Wi-Fi・LANの順に見る

- まず電源まわりを見る
- 回線側のランプで切り分ける
- Wi-FiとLANのランプを見る
- 症状と疑う場所

## 条件に合うものを探す（PR）

<!-- affiliate-cta-20270103 -->
この記事にはアフィリエイト広告を含みます。障害の原因がルーターの寿命なら、再起動では直りません。Wi-Fi 6対応で、部屋数が多い場合はメッシュ対応に絞って選ぶのが失敗回避です。

<a href="https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%20Wi-Fi6%20%E3%83%A1%E3%83%83%E3%82%B7%E3%83%A5&tag=loopbg-22" rel="sponsored nofollow noopener" target="_blank" data-affiliate="1" data-ad-name="article-cta-body">Wi-Fi 6・メッシュ対応で絞って見る →</a>

## あわせて読みたい

- [光回線の引っ越し手続き — 移転と新規・解約の選び方から開通確認まで](/sns-affiliate-loop/2026/12/15/fiber-line-moving/)

## 参考資料

- NTT東日本「故障・障害・災害について」: [ページ](https://www.ntt-east.co.jp/info/trouble.html) (確認日: 2026-12-15)
- TP-Link「ルーターの速度に関して」: [ページ](https://www.tp-link.com/jp/support/faq/690/) (確認日: 2026-12-15)
- RFC 2131「Dynamic Host Configuration Protocol」: [ページ](https://www.rfc-editor.org/rfc/rfc2131) (確認日: 2026-12-15)

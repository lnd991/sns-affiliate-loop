---
redirect_from:
  - /2026/12/15/router-slow-speed/
  - /2026/12/15/wifi-slow-speed/
  - /2026/12/15/dns-not-resolving/
  - /2026/12/15/vpn-slow-speed/
  - /2026/12/15/wifi-many-devices-check/
  - /2026/12/15/wifi-slow-at-night/
  - /2026/12/12/router-ipv6-mdns-checklist/
  - /2026/12/12/home-network-slow-troubleshooting/
  - /2026/12/15/wifi-dead-zone/
  - /2026/12/12/dns-settings-checklist/
  - /2026/12/12/secure-file-sharing-for-remote-work/
  - /2026/12/18/backup-internet-checklist/
layout: post
title: "光回線の速度が出ない｜原因の切り分けと対処"
description: "光回線の「最大1Gbps」は規格上の値で、実測は大きく下回ることもあります。測定条件をそろえ、時間帯・宅内の上限・契約の順に切り分ける確認手順を整理します。"
category: network
translation_key: fiber-line-slow-speed
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52090.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIGBC+FG2VSI+50+6MC8W1"
affiliate_advertiser: "GMOとくとくBB光 mini（速度・総額確認）"
---

**結論：**速度が出ない原因が回線側なら、設定を触っても直りません。

光回線に切り替えたのに、動画が止まる、会議の画面がぼやける。そんなとき、いきなりルーターや機器を買い替える前に、「実際にどこまで出ているのか」と「どこで詰まっているのか」を分けて確認します。光回線はベストエフォート型のサービスで、最大速度と実測値は同じではありません。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="光回線の速度が出ないときは、測定条件、時間帯、有線での測定、宅内の上限、契約と相談の順に確認する">
<defs><marker id="arr-fiber-line-slow-speed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 測定条件</text>
<path d="M150 75H166" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-slow-speed)"/>
<rect x="168" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="238" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. 時間帯</text>
<path d="M308 75H324" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-slow-speed)"/>
<rect x="326" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="396" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. 有線で測定</text>
<path d="M466 75H482" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-slow-speed)"/>
<rect x="484" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="554" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 宅内の上限</text>
<path d="M624 75H640" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-slow-speed)"/>
<rect x="642" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="712" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 契約と相談</text>
</svg>
<figcaption>速い順ではなく、測り方をそろえてから、宅内と回線のどちらが詰まっているかを絞ります。</figcaption>
</figure>

## 「最大1Gbps」は実効速度ではない

NTT東日本は、フレッツ 光ネクストはベストエフォート型のサービスで、最大概ね1Gbpsとは技術規格上の最大値であり、実効速度を示すものではないと案内しています。最低通信速度の保証もなく、実際の速度は利用環境やネットワーク、通信相手のサーバーの混雑などで大きく低下することがあります。「契約したのに半分以下」という結果も、故障と決めつけずに判断できます。

## 測定の条件をそろえる

同じ端末、同じ測定サイト、同じ時間帯で測ります。NTT東日本の「サービス情報サイト」では、端末からフレッツ網までの速度を確認できます。測定中はクラウド同期、OSの更新、動画の再生などを止め、1回で決めず数回測って幅を見ます。速度テストはMbps（メガビット毎秒）、ダウンロード表示はMB/s（メガバイト毎秒）のことが多く、TP-Linkは両者に8倍の差があると説明しています。比べる数字は単位をそろえてください。

## 時間帯を変えて測る

総務省の2021年度のモニター調査では、最大1Gbpsの固定ブロードバンドサービスの平均実測値は、規格上の最大速度に対して2〜3割程度でした。下り速度は4〜7時に最大、20〜24時に最小になる傾向も確認されています。夜だけ遅いなら、宅内の故障よりも回線や通信相手の混雑が候補になります。朝と夜、平日と休日で同じ測定をして、差が大きいかを見ます。

## 有線で測り、宅内の上限を確かめる

Wi-Fi経由の結果だけで回線を疑うと、原因を取り違えます。できるだけLANケーブルで直接つないで測ります。NTT東日本は、ルーター、ハブ、LANケーブル、LANカードのどれかが10BASE-Tまたは100BASE-TXだけなら、最大は10Mbpsか100Mbpsになると案内しています。ケーブルはカテゴリー5e以上のストレート、パソコンのLANポートは1000BASE-Tが目安です。USB変換アダプターを使う場合は、製品の規格も確認します。切り分けは[有線LANの速度が出ないときに確認すること](/sns-affiliate-loop/2026/12/15/wired-lan-slow-speed/)に、無線側は[Wi-Fiの速度が出ないときに確認すること](/sns-affiliate-loop/2026/12/15/fiber-line-slow-speed/)にまとめています。

## 契約と機器の設定を確認し、記録して相談する

宅内を有線で測っても遅い場合は、契約内容と回線側を確認します。プランの最大速度、プロバイダーの設定、二重ルーター、ファームウェアの更新状況を見直します。NTT東日本も更新を勧めています。TP-Linkは、実際のインターネット速度は契約の種類、接続方式、ルーターの性能、回線の混み具合、ケーブルの特性などに左右され、ルーターの機種によってNATの処理能力も異なると説明しています。

測定サイトを変えると数字が変わることもあるため、公式の測定を基準に、日時・有線か無線か・端末・結果をメモしてから問い合わせます。

## 症状から切り分ける

| 症状 | 疑う場所 | 次にすること |
| --- | --- | --- |
| 夜だけ遅い | 回線・相手先の混雑 | 朝と夜に同じ条件で測る |
| 1台だけ遅い | 端末・Wi-Fi | 有線や別端末で比べる |
| 有線でも遅い | 宅内の機器・ケーブル | リンク速度と規格を確認する |
| いつも遅い | 契約・回線 | プランを確認し、記録して相談する |

測定の準備は速度測定の導入前チェックリストも参考にしてください。

## まとめ

- 最大1Gbpsは規格上の値で、ベストエフォート。実効速度は保証されない
- 同じ端末・サイト・時間帯で測り、単位と裏の通信をそろえる
- 夜だけ遅いなら混雑を疑い、朝と夜で比べる
- Wi-Fiではなく有線で測り、機器やケーブルが100Mbps上限になっていないか見る
- それでも遅ければ、プラン・設定・ファームウェアを確認し、条件を記録して相談する


## 統合した関連記事の要点

関連する記事の要点をここにまとめました。

### ルーターの速度が出ないときに確認すること

- ルーターの「1200」はインターネットの速さではない
- リンク速度は「遅いほう」に合わせられる
- 有線の上限を確認する
- Wi-Fi側の設定を見直す

### Wi-Fiの速度が出ないときに確認すること — 測定条件から端末・電波・ルーターの順に切り分ける

- まず測り方をそろえる
- 有線と比べて遅い場所を分ける
- 電波の届き方と接続先を見る
- 端末側の状態を確認する

### 名前解決ができないときの切り分け — DNSから順に確認する

- IPアドレスでつながるか確認する
- DNSキャッシュを消す
- 名前で引いてみる
- DNSサーバーの設定とルーター側を見る

### VPNの速度が出ないときに確認すること — 測り方から接続先・プロトコル・MTUの順に切り分ける

- まず測り方をそろえる
- VPNのオンとオフで差を見る
- プロトコルとMTUを確認する
- 端末と回線の状態を確認する

### Wi-Fiの接続機器が増えてきたとき — 一覧と利用状況から順に確認する

- ルーターの接続機器一覧を見る
- 使っていない機器の接続を整理する
- 帯域と設置場所を見直す
- ルーター側の設定と更新を確認する

### 夜だけWi-Fiが遅く感じるとき — 同じ条件で確認する順序

- 時間帯と場所をそろえて比べる
- 端末がつながっているSSIDを見る
- 夜に重なる使い方を止めてみる
- 有線で比べる

### IPv6環境でmDNSを設定する前に確認するチェックリスト

- mDNSとは
- 必要になる場面
- マルチキャストの許可
- ファイアウォールとの関係

### 在宅ワークで回線が遅いときの切り分け手順

### Wi-Fiの届かない場所が生まれたときの対策 — 設置場所から順に確認する

- ルーターの設置場所を見る
- 障害物と周波数帯を確認する
- 中継機やメッシュ化を検討する
- 症状から切り分ける

### サイトが開かない・遅いときにDNS設定を確認する手順

- DNSを疑う症状の目安
- 現在のDNS設定を確認する
- ルーターとOS、どちらが優先されるか
- nslookupで比較する

### 機密ファイルの外部共有前に確認すること

- 共有前の確認
- 共有後の確認
- 取り返せない場合の最初の対応

### 回線の二重化の設計｜メインが落ちたときの確認6項目

- よくあるつまずき
- 選ぶときの確認事項
- 向いている人
- 導入後の確認

## 条件に合うものを探す（PR）

<!-- affiliate-cta-20270103 -->
この記事にはアフィリエイト広告を含みます。速度が出ない原因が回線側なら、設定を触っても直りません。乗り換えを考えるなら、月額だけでなく工事費込みの総額と提供エリアを先に確認するのが失敗回避です。

<a href="https://px.a8.net/svt/ejp?a8mat=4BIGBC+FG2VSI+50+6MC8W1" rel="sponsored nofollow noopener" target="_blank" data-affiliate="1" data-ad-name="article-cta-body">提供エリアと総額を確認する →</a>

## あわせて読みたい

- [有線LANの速度が出ないときに確認すること](/sns-affiliate-loop/2026/12/15/wired-lan-slow-speed/)
- [光回線の申し込みで損しない4点｜総額・工事・実速度](/sns-affiliate-loop/2026/12/09/iteration-068-home-internet-line/)
- [5GHzのSSIDが見えないとき — 端末とルーターの両方を確認する](/sns-affiliate-loop/2026/12/15/wifi-5ghz-invisible/)

## 参考資料

- NTT東日本「通信速度の改善ポイント」: [ページ](https://web113.ntt-east.co.jp/selfcheck/internet/speed.html) (確認日: 2026-12-15)
- NTT東日本「サービス情報サイト」: [ページ](https://flets.com/square/) (確認日: 2026-12-15)
- 総務省「インターネット接続サービスの品質の測定等に関すること」: [ページ](https://www.soumu.go.jp/menu_seisaku/ictseisaku/quality_measurement/02kiban04_04000347.html) (確認日: 2026-12-15)
- TP-Link「ルーターの速度に関して」: [ページ](https://www.tp-link.com/jp/support/faq/690/) (確認日: 2026-12-15)

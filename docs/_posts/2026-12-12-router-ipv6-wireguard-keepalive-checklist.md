---
layout: post
title: "WireGuardのPersistentKeepaliveを設定する前の確認チェックリスト"
description: "WireGuardのPersistentKeepaliveは、NATやファイアウォールの状態を保つための定期的な送信です。必要な場面、設定値の考え方、電池やデータへの影響、戻し方を確認します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1136.svg
translation_key: router-ipv6-wireguard-keepalive-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

WireGuardは、通信がないときにはパケットを送らないのが基本です。そのため、間にNATや状態を持つファイアウォールがあると、しばらく使わないうちに変換の記録が消え、外からつなぎ直せなくなることがあります。これを補うのが`PersistentKeepalive`です。まずは[WireGuardをIPv6で使う前の確認事項](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-checklist/)で設定全体を、[IPv6でNAT66を使う前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-nat66-checklist/)でNATの考え方を、[WireGuardで外出先から自宅につなぐ前の確認事項](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-roadwarrior-checklist/)で外出先からつなぐ構成の前提を押さえてください。

`PersistentKeepalive`は、指定した秒数の間、認証済みのパケットを送っていなければ、相手に小さなパケットを送り続ける設定です。相手が生きているかを監視する仕組みではなく、NATの対応表やファイアウォールの状態を期限切れにしにくくするためのもの、と理解しておきます。IPv6では各機器にグローバルアドレスが付き、NATを挟まない構成も多いため、必ずしも必要ではありません。必要になりやすいのは、片方がNATの内側にいて外側から接続を始めたい場合や、モバイル回線で接続先のアドレスが変わる場合です。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 接続の役割 | どちら側が接続を始め、どちらが待ち受けるか。NATの内側にいるのはどちらか |
| 必要な場面 | 放置後に切れる現象があるか。切れるのはNATの期限か、回線や端末の省電力か |
| 状態保持の時間 | ルーターや事業者側のNAT・ファイアウォールが、空いた通信を何秒保持するか |
| 設定値 | 0で無効、25秒が例としてよく挙がる。保持時間より短く、短すぎない値を自分で決める |
| 電池・データ | 常時接続する端末で、起床回数が増えることによる電池と通信量の増加を許容できるか |
| 戻し方 | 変更前の設定を保存し、値を戻す手順と、遠隔から戻せない場合の対処を決めておく |

## 設定後の確認

設定したら、`wg show`で最後のハンドシェイクと送受信のカウンタを見ます。通信していない状態でも転送量が少しずつ増えていれば、期待どおり送られていると判断できます。逆に、値を入れても放置後に切れる場合は、保持時間の見積もりが外れているか、原因がNATではなく端末の省電力にあるかもしれません。スマートフォンでは、画面を消してしばらく置いたときの電池の減りを、設定の前後で同じ条件にして比べます。

IPv6でNATを挟まない構成なら、値を入れなくてもつながるかを先に試します。不要なパケットを減らせるうえ、切れる原因の切り分けも簡単になります。

戻すときは、保存した設定の値を0に戻すか行を削除し、インターフェースを再読み込みします。再読み込み後に`wg show`で設定が消えていることを確かめ、放置後に切れる現象が元に戻るかどうかを記録します。遠隔から操作している場合は、戻した後に遠隔から戻せなくなる可能性を考え、現地での操作手段を用意してから変更します。

## まとめ

- PersistentKeepaliveはNATやファイアウォールの状態を保つための定期送信で、相手の生死を監視するものではない
- IPv6ではNATがない構成も多く、必要な場面（NATの内側から外へ、モバイル回線など）を先に見極める
- 設定値は保持時間と電池・データの影響を考えて決め、`wg show`で確認し、値を戻す手順を用意しておく

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)

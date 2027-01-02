---
layout: post
title: "WireGuardの事前共有鍵（PSK）を設定する前の確認事項"
description: "WireGuardの事前共有鍵を追加の保護として使う前に、役割、両端で同じ値を使うこと、生成と保管、受け渡し、元に戻す手順を確認します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1143.svg
translation_key: router-ipv6-wireguard-preshared-key-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

WireGuardは公開鍵と秘密鍵で通信を暗号化するVPNです。事前共有鍵（PSK）は任意で足せる32バイトの鍵で、なくても通信できますが、入れておくと鍵のやり取りにもう一段の保護を重ねられます。基本の設定は[WireGuardをIPv6で使う前の確認事項](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-checklist/)で整理しています。PSKの保管は[パスワード管理アプリの導入前確認](/sns-affiliate-loop/2026/12/12/password-manager-checklist/)の考え方が参考になります。

PSKは補助的な保護で、両端の値が揃って初めて機能します。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 役割 | 補助的な保護だと理解し、公開鍵の設定の後に追加する |
| 位置づけ | 相手ごとの項目で、複数の相手に同じ値を使い回さない |
| 両端の一致 | 2台の両方に同じ値を設定する。片方だけ違うと通信できない |
| 生成 | 信頼できる端末で生成し、手入力せずコピーで渡す |
| 保管と交換 | 権限を絞ったファイルやパスワード管理アプリに置き、チャットに貼らない |
| 戻し方 | 変更前の設定を控え、両端から削除して戻せるようにする |

## 設定後の確認

つないだら状態表示（`wg show` など）で、相手ごとの最終ハンドシェイクの時刻が更新されるかを見ます。更新されず通信も通らない場合は、両端の値が同じか、相手の項目にあるかを確認します。1文字の違いでも接続は成立しないため、コピーの取り違えを疑います。

値を変えるときは両端で同時に切り替えます。片方だけ先に変えると、その間はつながりません。古い値は相手側からも消します。元に戻すときは、両端からPSKの行を外して再読み込みします。変更前の設定を残せば、入れ間違いでつながらない場合もすぐ戻せます。PSKは秘密鍵と同じ扱いで、画面共有に写らないよう注意します。

## まとめ

- PSKは公開鍵を補う追加の保護で、両端で同じ値を使って初めて機能する
- 生成は信頼できる端末で、保管は限られた場所、受け渡しは安全な経路に限る
- 変更前の設定を控え、切り替えは両端で同時に行い、不要な値は破棄する

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)

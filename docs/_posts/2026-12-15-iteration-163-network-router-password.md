---
layout: post
title: "ルーターの管理パスワードを変える — 初期値から変更する手順と確認項目"
description: "ルーターの管理画面にログインし、管理用パスワードを初期値から変更する手順を整理します。変更前に控える項目、パスワードの決め方、変更後の確認、入れなくなったときの備えまで解説します。"
category: network
translation_key: iteration-163-network-router-password
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51019.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

ルーターの管理画面は、Wi-Fiやファームウェアなど自宅ネットワークの設定をまとめて変える入口です。初期パスワードのままにすると、説明書や本体シールの値を使って第三者に設定を変えられるおそれがあります。ここでは、変更前の準備から変更後の確認までを整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="管理パスワード変更は、情報の確認、ログイン、変更、再ログインと保管の順に行う">
<defs><marker id="arr163" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 情報を控える</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr163)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. ログイン</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr163)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. パスワード変更</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr163)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 再ログイン・保管</text>
</svg>
<figcaption>変更は「控える→ログイン→変更→再ログイン」の順で行い、最後に新しいパスワードを保管します。</figcaption>
</figure>

## 管理パスワードを変える理由

管理画面にログインできると、Wi-Fiのパスワード、外部接続、DNS、ファームウェアなど家庭内ネットワークの設定をほぼ自由に変えられます。初期のユーザー名とパスワードは取扱説明書や本体シールに載っており、同じ機種なら推測できます。

総務省の家庭Wi-Fi利用者向け案内では、推測されにくいパスワードにすること、ルーターの設定を定期的に確認することがポイントに挙げられています。IPAの「ネット接続製品の安全な選定・利用ガイド」も、アカウント設定がある製品は購入後すぐ変更するよう示しています。Wi-Fiのパスワードと管理用パスワードは役割が違うため、別の値にしておきます。Wi-Fi側の変更は[Wi-Fiパスワード変更前後の確認チェックリスト](/sns-affiliate-loop/2026/12/12/wifi-password-change-checklist/)、日々の設定は[自宅Wi-Fiのセキュリティを設定する記事](/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/)も参考になります。

## 変える前に控えておくこと

作業前に次の項目をメモします。変更中にWi-Fiが切れても続けられるよう、できれば有線LANのPCを使います。

| 控えておくもの | 理由 |
| --- | --- |
| 管理画面のアドレス | 192.168.0.1 などのIPアドレスや、メーカーが用意するURL。説明書やシールに記載がある |
| 現在のユーザー名とパスワード | ログインに必要。変更後に戻せるよう、新しい値と区別して残す |
| Wi-FiのSSIDとパスワード | 管理用パスワードとは別物。変更後につながらないときの確認に使う |
| 設定のバックアップ | 書き出し機能があれば、変更前に保存しておく |
| リセットボタンの位置 | 入れなくなったときに初期化するための最終手段 |

設定のバックアップはルーター本体ではなく、PCやクラウドに置きます。管理画面の初期設定は[ルーターの管理画面で初期設定を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-admin-settings-checklist/)にまとめています。

## 管理画面での変更手順

画面の名称や配置は機種で異なります。以下は一般的な流れなので、実際の表示やメーカーのサポートページに合わせて読み替えてください。

1. LANケーブルまたは安定したWi-FiでPCをルーターにつなぐ。
2. ブラウザで管理画面のアドレスを開く。
3. 現在のユーザー名とパスワードでログインする。
4. 「管理者パスワード」「ログインパスワード」「システム管理」などの項目を開く。
5. 新しいパスワードを決め、確認欄にも同じ値を入力して保存する。
6. 自動的にログアウトされるので、新しいパスワードで再ログインする。

保存後は数十秒ほど反映を待ちます。画面が開かなくなっても電源を切らないようにします。

## パスワードの決め方

IPAはパスワードを「できるだけ長く」「複雑で」「使い回さない」ものにすることを勧めています。これは管理用パスワードにも当てはまります。

- 12文字以上を目安に、長いほど推測されにくい。
- 他サービスやWi-Fiのパスワードと同じにしない。
- admin、password、誕生日、住所など、すぐ推測される語を避ける。
- パスワード管理アプリに保存し、紙に書く場合は鍵のかかる場所に置く。

まず初期値を変えることを優先し、漏えいの疑いがあるときにも変更します。家族で管理する場合は、共有する人と方法も決めておきます。

## 変更後の確認と、入れなくなったとき

変更したら、新しいパスワードで再ログインできるかを確認します。Wi-FiのSSIDとパスワードが変わっていないこと（管理用だけ変えた場合）も見ておきます。バックアップは新しい状態で取り直し、パスワードを保管場所に保存します。

入れなくなったときは、まず大文字・小文字、全角・半角、入力モードを確認します。それでもだめなら初期値を試し、最終手段がリセットボタンによる初期化です。初期化するとWi-Fiを含むすべての設定が初期値に戻り、再接続と設定のやり直しが必要になります。バックアップがあってもログインできなければ復元できないことがあるため、実行前に説明書で手順を確認します。

## まとめ

- 管理画面のパスワードは初期値から変え、Wi-Fiのパスワードとは別にする
- 変更前に管理画面のアドレス、ログイン情報、Wi-Fi設定、バックアップ、リセットボタンの位置を控える
- 変更後は再ログインを確認し、バックアップと保管をやり直す。入れないときは初期化の影響を理解してから実行する

## 参考資料

- 総務省「無線LAN（Wi-Fi）の安全な利用（セキュリティ確保）について」: [ページ](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (確認日: 2026-12-15)
- IPA「不正ログイン対策特集ページ」: [ページ](https://www.ipa.go.jp/security/anshin/measures/account_security.html) (確認日: 2026-12-15)
- IPA「ネット接続製品の安全な選定・利用ガイド -詳細版-」: [ページ](https://www.ipa.go.jp/security/guide/vuln/forconsumer.html) (確認日: 2026-12-15)

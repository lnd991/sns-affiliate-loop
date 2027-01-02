---
layout: post
title: "光回線のセキュリティ｜ONUと接続情報を順に点検"
description: "光回線のセキュリティは、線そのものよりONU以降の宅内機器・接続情報・契約の管理で差がつきます。確認する順番と見落としやすい点をまとめます。"
category: network
translation_key: fiber-line-security-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52095.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIGBC+FG2VSI+50+6MC8W1"
affiliate_advertiser: "GMOとくとくBB"
---

「光回線のセキュリティ」というと線そのものを心配しがちですが、日常で点検できるのはONU（光回線終端装置）から先の宅内機器、接続情報、契約まわりです。光回線は1本のファイバーを複数の家庭で共有するPON（受動光網）方式が主流で、ITU-T G.984シリーズはその一つであるGPONの仕様を定めています。共有された線であるほど、自宅側の入口とアカウントを自分で管理する必要があります。ここでは、上から順に確認する項目を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="光回線のセキュリティ確認は、範囲の切り分け、ONUと配線、接続情報、契約、解約時の整理の順に進める">
<defs><marker id="arr-fiber-line-security-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="78" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 範囲の切り分け</text>
<path d="M150 75H164" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-security-check)"/>
<rect x="166" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="236" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. ONUと配線</text>
<path d="M308 75H322" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-security-check)"/>
<rect x="324" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="394" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 接続情報</text>
<path d="M466 75H480" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-security-check)"/>
<rect x="482" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="552" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 契約とサポート</text>
<path d="M624 75H638" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-security-check)"/>
<rect x="640" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="710" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. 解約時の整理</text>
</svg>
<figcaption>機器の設定から始めず、まず何を確認するかを分けてから順に進めます。</figcaption>
</figure>

## 確認する範囲を分ける

光回線とひと口に言っても、見る場所は4つに分かれます。どこで何が守られるのかを分けておくと、変更してよい設定と、事業者に確認すべき設定を混同しません。

| 範囲 | 見るもの | 見落としやすい点 |
| --- | --- | --- |
| 線とONU | 設置場所、ランプ、宅内配線 | 共用部からONUまでの経路を知らないまま |
| 接続情報 | 接続ID・パスワード、マイページ | 開通時の書類を捨ててしまう |
| 契約・サポート | オプション、リモートサポート | 使っていないサービスを放置 |
| 解約・引っ越し | 機器返却、メール、固定IP | 旧契約のメールアドレスが残る |

## ONUと宅内配線を点検する

ONUは光ファイバーを受ける事業者のレンタル機器で、その先にホームゲートウェイやルーターが続きます。ランプ表示は故障の切り分けに使われ、意味は型番ごとにNTT東日本・西日本のサポート情報で確認できます。セキュリティの観点では、誰でも抜き差しできる場所に置かれていないか、使っていないLANポートにケーブルが残っていないか、中継機器がむやみに増えていないかを見ます。机まわりの配線と接続機器の確認は[有線LANのセキュリティ確認](/sns-affiliate-loop/2026/12/15/wired-lan-security-check/)で詳しく扱っています。

## 接続ID・パスワードとマイページを管理する

開通時に届く接続情報は、回線を使うための鍵です。家族の誰でも見られる場所に貼らず、パスワード管理のルールに沿って保管します。マイページでは契約内容の確認や各種手続きができるため、ログイン情報も同じように扱います。心当たりのない通知やログイン履歴があれば、パスワードを変更し、サポート窓口に相談します。ホームゲートウェイのWi-Fiパスワードは初期値から変更し、管理画面の設定は[ルーターのセキュリティ確認](/sns-affiliate-loop/2026/12/15/router-security-check/)の順番で点検します。

## 契約とサポートの範囲を見直す

回線事業者の設備だけで対策が完結することはありません。プロバイダのオプション（固定IP、メール、セキュリティサービス）、リモートサポート、レンタル機器の内容を一覧にして、使っているものと使っていないものを分けます。遠隔操作を伴うサポートは、利用のたびに目的と操作内容を確認し、終わったらツールを終了します。総務省のテレワークセキュリティガイドラインやIPAの注意事項も、回線だけでなく端末やアカウントを含めた対策を求めています。

## 引っ越し・解約時に残るものを消す

引っ越しや乗り換えでは、回線の手続きだけでなく、旧プロバイダのメールアドレス、固定IP、リモートサポート、マイページのアカウントも整理します。レンタル機器は返却方法を確認し、返却前に設定や保存データを消去します。順序を誤ると一時的に通信できなくなるため、[光回線の乗り換えと事務手続き](/sns-affiliate-loop/2026/12/09/iteration-082-home-office-line-switch/)のチェックリストを参考に、新しい回線の開通を確認してから旧契約を完了させます。

## まとめ

- 線そのものより、ONU・宅内機器・接続情報・契約を分けて確認する
- ONUの設置場所と配線、使っていないポートを最初に見る
- 接続IDとマイページのパスワードを管理し、初期値のままにしない
- リモートサポートと不要なオプションを把握し、利用時は同意を確認する
- 引っ越し・解約時は機器返却とアカウントの整理まで行う

## あわせて読みたい

- [ONUの障害かどうかを確かめる — 電源・ランプ・ケーブルを順に点検する](/sns-affiliate-loop/2026/12/15/onu-outage-check/)
- [VPNの設定を見直す — 接続先・認証・通信範囲・名前解決を順に点検する](/sns-affiliate-loop/2026/12/15/vpn-settings-review/)
- [光回線がつながらない｜ONUランプで障害を切り分ける](/sns-affiliate-loop/2026/12/15/fiber-line-outage-check/)

## 参考資料

- ITU-T「G.984.1: Gigabit-capable passive optical networks (GPON): General characteristics」: [ページ](https://www.itu.int/rec/T-REC-G.984.1/en) (確認日: 2026-12-15)
- NTT西日本「設定・トラブルサポート」: [ページ](https://flets-w.com/user/support/) (確認日: 2026-12-15)
- IPA「テレワークを行う際のセキュリティ上の注意事項」: [ページ](https://www.ipa.go.jp/security/anshin/measures/telework.html) (確認日: 2026-12-15)
- 総務省「テレワークにおけるセキュリティ確保」: [ページ](https://www.soumu.go.jp/main_sosiki/cybersecurity/telework/) (確認日: 2026-12-15)

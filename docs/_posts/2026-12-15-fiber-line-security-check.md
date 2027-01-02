---
redirect_from:
  - /2026/12/15/wired-lan-security-check/
  - /2026/12/15/onu-security-check/
  - /2026/12/15/repeater-security-check/
  - /2026/12/15/wifi-security-check/
  - /2026/12/15/router-security-check/
  - /2026/12/15/repeater-settings-review/
  - /2026/12/15/vpn-security-check/
  - /2026/12/15/internet-contract-renewal-check/
  - /2026/12/09/iteration-073-home-wifi-security/
  - /2026/12/09/iteration-116-home-office-network-security/
  - /2026/12/09/iteration-075-home-office-security/
  - /2026/12/25/year-end-network-power-security-check/
  - /2026/12/18/router-firmware-checklist/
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

ONUは光ファイバーを受ける事業者のレンタル機器で、その先にホームゲートウェイやルーターが続きます。ランプ表示は故障の切り分けに使われ、意味は型番ごとにNTT東日本・西日本のサポート情報で確認できます。セキュリティの観点では、誰でも抜き差しできる場所に置かれていないか、使っていないLANポートにケーブルが残っていないか、中継機器がむやみに増えていないかを見ます。机まわりの配線と接続機器の確認は[有線LANのセキュリティ確認](/sns-affiliate-loop/2026/12/15/fiber-line-security-check/)で詳しく扱っています。

## 接続ID・パスワードとマイページを管理する

開通時に届く接続情報は、回線を使うための鍵です。家族の誰でも見られる場所に貼らず、パスワード管理のルールに沿って保管します。マイページでは契約内容の確認や各種手続きができるため、ログイン情報も同じように扱います。心当たりのない通知やログイン履歴があれば、パスワードを変更し、サポート窓口に相談します。ホームゲートウェイのWi-Fiパスワードは初期値から変更し、管理画面の設定は[ルーターのセキュリティ確認](/sns-affiliate-loop/2026/12/15/fiber-line-security-check/)の順番で点検します。

## 契約とサポートの範囲を見直す

回線事業者の設備だけで対策が完結することはありません。プロバイダのオプション（固定IP、メール、セキュリティサービス）、リモートサポート、レンタル機器の内容を一覧にして、使っているものと使っていないものを分けます。遠隔操作を伴うサポートは、利用のたびに目的と操作内容を確認し、終わったらツールを終了します。総務省のテレワークセキュリティガイドラインやIPAの注意事項も、回線だけでなく端末やアカウントを含めた対策を求めています。

## 引っ越し・解約時に残るものを消す

引っ越しや乗り換えでは、回線の手続きだけでなく、旧プロバイダのメールアドレス、固定IP、リモートサポート、マイページのアカウントも整理します。レンタル機器は返却方法を確認し、返却前に設定や保存データを消去します。順序を誤ると一時的に通信できなくなるため、[光回線の乗り換えと事務手続き](/sns-affiliate-loop/2026/12/15/fiber-line-moving/)のチェックリストを参考に、新しい回線の開通を確認してから旧契約を完了させます。

## まとめ

- 線そのものより、ONU・宅内機器・接続情報・契約を分けて確認する
- ONUの設置場所と配線、使っていないポートを最初に見る
- 接続IDとマイページのパスワードを管理し、初期値のままにしない
- リモートサポートと不要なオプションを把握し、利用時は同意を確認する
- 引っ越し・解約時は機器返却とアカウントの整理まで行う


## 統合した関連記事の要点

関連する記事の要点をここにまとめました。

### 有線LANのセキュリティ確認 — 差し込み口・接続機器・設定を順に点検する

- 差し込み口と配線から確認する
- 接続機器とルーターの入口を点検する
- 仕事用と私用を分ける
- PC側の共有設定と接続を確認する

### ONUのセキュリティ確認 — 設置場所・設定画面・接続情報を順に点検する

- ONU・ホームゲートウェイ・ルーターの役割を分ける
- 設置場所と配線を確認する
- 設定画面の入口を固める
- 接続情報とランプを記録する

### Wi-Fi中継機のセキュリティ確認 — 管理画面・暗号化・動作モードを順に点検する

- 中継機は「もう一台の入口」として見る
- 管理画面のパスワードと不要な機能
- 暗号化を親機とそろえる
- 動作モードと二重ルーターを確認する

### Wi-Fiのセキュリティを確認する手順 — ルーター設定を一つずつ点検する

- 確認する前に準備する
- 暗号化方式を確認する
- パスワードは2種類ある
- 使っていない機能をオフにする

### ルーターのセキュリティ確認 — 管理画面・Wi-Fi・外部公開・接続機器を順に点検する

- 記録してから、優先順位を決める
- 管理画面の入口を固める
- Wi-Fiの暗号化とパスワードを確認する
- 外から入られる設定を閉じる

### 中継機の設定を見直す — 接続状態・SSID・併用の注意を順に確認

- 見直す前に、今の設定を書き出す
- 親機との接続状態を確認する
- SSIDと暗号化の設定をそろえる
- メッシュ機能との併用はメーカーの制限事項を見る

### VPNのセキュリティ確認 — 守れる範囲・認証・通信の漏れ・更新を順に点検する

- VPNが守る範囲を先に押さえる
- 提供元と接続先を確認する
- 認証を点検する
- 通信が漏れていないか確認する

### 回線契約の更新時期を確認するとき — 契約書面とマイページから順に見る

- 契約書面で期間と更新条件を見る
- マイページで現在の契約内容と照合する
- 更新しない場合の連絡期限をメモする
- 更新前に見直す材料をそろえる

### 自宅Wi-Fiのセキュリティを設定する — 5つの対策ポイント

- 自宅Wi-Fi利用者向けの対策
- 複数端末を運用する場合の確認
- 公衆Wi-Fiを利用するとき
- 設定を確認する手順

### 在宅ワークのネットワークセキュリティ — VPNと自宅回線の守り方

- 自宅ネットワークのセキュリティ対策
- VPNの活用
- 業務データ保護
- 自宅ネットワークの見直し

### 在宅ワークの情報セキュリティ対策 — 身につける最低限の対策

- 一般利用者向けの最低限の対策
- 情報とデータを守るための対策
- テレワーク端末としての基本
- 対策を点検する順序

### 年末年始の回線・電源・セキュリティ点検リスト — 誰もいない時期のトラブル予防

- 回線・ルーターの点検
- 電源・ケーブルの点検
- セキュリティの点検
- 予備回線の確認

### ルーターのファームウェア更新｜セキュリティと確認6項目

- よくあるつまずき
- 選ぶときの確認事項
- 向いている人
- 導入後の確認

## あわせて読みたい

- [ONUの障害かどうかを確かめる — 電源・ランプ・ケーブルを順に点検する](/sns-affiliate-loop/2026/12/15/onu-outage-check/)
- [VPNの設定を見直す — 接続先・認証・通信範囲・名前解決を順に点検する](/sns-affiliate-loop/2026/12/15/vpn-settings-review/)
- [光回線がつながらない｜ONUランプで障害を切り分ける](/sns-affiliate-loop/2026/12/15/fiber-line-outage-check/)

## 参考資料

- ITU-T「G.984.1: Gigabit-capable passive optical networks (GPON): General characteristics」: [ページ](https://www.itu.int/rec/T-REC-G.984.1/en) (確認日: 2026-12-15)
- NTT西日本「設定・トラブルサポート」: [ページ](https://flets-w.com/user/support/) (確認日: 2026-12-15)
- IPA「テレワークを行う際のセキュリティ上の注意事項」: [ページ](https://www.ipa.go.jp/security/anshin/measures/telework.html) (確認日: 2026-12-15)
- 総務省「テレワークにおけるセキュリティ確保」: [ページ](https://www.soumu.go.jp/main_sosiki/cybersecurity/telework/) (確認日: 2026-12-15)

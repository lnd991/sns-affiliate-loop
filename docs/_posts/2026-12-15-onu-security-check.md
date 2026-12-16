---
layout: post
title: "ONUのセキュリティ確認 — 設置場所・設定画面・接続情報を順に点検する"
description: "ONU（回線終端装置）は事業者が用意する機器で、ルーターのようになんでも自分で設定するものではありません。ONU・ホームゲートウェイ・自前ルーターの役割を分け、触れる場所、管理画面の入口、接続情報の順に確認する手順を整理します。"
category: network
translation_key: onu-security-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52228.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIGBC+FG2VSI+50+6MC8W1"
affiliate_advertiser: "GMOとくとくBB"
---

ONU（回線終端装置）は、光ファイバーを家の中のネットワークにつなぐ入口の機器です。NTT西日本の開通ガイドでは、ONUは回線の設置に合わせて事業者が用意し、契約内容によってONU単体かホームゲートウェイ一体型かなど構成が異なると案内されています。ルーターのようになんでも自分で設定する機器ではありませんが、「触れられる場所」「設定画面」「接続情報」を分けて確認すれば、変えてよいものと事業者に任せるものを取り違えません。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="ONUのセキュリティ確認は、機器の把握、設置と配線、設定画面、接続情報、記録と返却の順に進める">
<defs><marker id="arr-onu-security-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="78" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 機器の把握</text>
<path d="M150 75H164" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-onu-security-check)"/>
<rect x="166" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="236" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 設置と配線</text>
<path d="M308 75H322" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-onu-security-check)"/>
<rect x="324" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="394" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 設定画面</text>
<path d="M466 75H480" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-onu-security-check)"/>
<rect x="482" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="552" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 接続情報</text>
<path d="M624 75H638" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-onu-security-check)"/>
<rect x="640" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="710" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. 記録と返却</text>
</svg>
<figcaption>機器を把握してから、物理的な入口、設定画面、接続情報の順に確認します。</figcaption>
</figure>

## ONU・ホームゲートウェイ・ルーターの役割を分ける

「ONUの設定」と呼んでいる画面が、実際にはホームゲートウェイや自前ルーターの設定であることがあります。機器ごとの役割を分けます。

| 機器 | 主な役割 | 自分で見る点 |
| --- | --- | --- |
| ONU | 光ファイバーの終端 | 設置場所、LANポート、ランプ |
| ホームゲートウェイ | プロバイダ接続とWi-Fi | 管理画面のパスワード、SSID、接続情報 |
| 自前ルーター | 家庭内LANとWi-Fi | 管理画面、外部公開、接続機器 |

ONU本体の設定は事業者が管理します。

## 設置場所と配線を確認する

ONUやホームゲートウェイは、誰でもケーブルを抜き差しできる場所に置かないようにします。光ファイバーの引き込みから機器までの経路を把握し、使っていないLANポートにケーブルが残っていないかも見ます。配線を無理に引っ張らないようにします。ランプの色や点滅の意味は機種ごとに異なるため、取扱説明書で確認します。机まわりの配線と接続機器は[有線LANのセキュリティ確認](/sns-affiliate-loop/2026/12/15/wired-lan-security-check/)で詳しく扱っています。

## 設定画面の入口を固める

NTT西日本の案内では、ホームゲートウェイの設定画面はブラウザーで `192.168.1.1` を開き、初回にお客さま自身でパスワードを設定します。パスワードはメモして保管し、Wi-Fiの暗号化キーとは別の推測されにくいものにします。SSIDと暗号化キーは本体ラベルに記載されています。変更したら家族が分かる場所に整理します。Wi-FiはWPA2またはWPA3を選び、第三者に推測されにくい長いパスワードにします（総務省）。ファームウェアは機種ごとにサポートページで確認でき、更新があれば適用します。項目ごとの見方は[ルーターのセキュリティ確認](/sns-affiliate-loop/2026/12/15/router-security-check/)も参考になります。

## 接続情報とランプを記録する

プロバイダの接続アカウントやパスワードは開通時の書類に記載されています。誰でも見られる場所に貼らず、他のパスワードと同様に管理します。接続できないときは、ホームゲートウェイのPPPランプが緑または橙で点灯しているかを確認します。点灯していないときは、接続情報の入力ミスか回線側の状態を疑います。分からないままリセットボタンを長押しすると設定が初期化されることがあるため、まず設定ガイドとサポート窓口を確認します。

## 使わない機能と返却時の整理

リモートサポートや、使っていないポート転送など、外部から入る経路は、目的を説明できるものだけを残します。引っ越しや解約のときはレンタル機器を返却し、その前にホームゲートウェイを初期化して、パスワードや接続情報の控えも整理します。回線・契約・解約の全体像は[光回線のセキュリティ確認](/sns-affiliate-loop/2026/12/15/fiber-line-security-check/)で扱っています。

## まとめ

- ONUは事業者が用意する機器が多く、設定画面がホームゲートウェイか自前ルーターかを見分ける
- 誰でも触れる場所を避け、使わないLANポートと配線を点検する
- 管理画面のパスワード、Wi-Fiの暗号化方式、ファームウェアを確認する
- 接続情報の管理とPPPランプでの切り分けを行い、返却前には初期化する

この記事にはアフィリエイト広告を含みます。

## 参考資料

- NTT西日本「インターネット開通前のお客さま向け 開通工事・設定ガイド」: [ページ](https://www.ntt-west.co.jp/collabo/setting/new/) (確認日: 2026-12-15)
- NTT西日本「ホームゲートウェイ 無線LANカード（情報機器）サポート情報」: [ページ](https://flets-w.com/user/support/service/hgw/) (確認日: 2026-12-15)
- 総務省「無線LAN（Wi-Fi）の安全な利用（セキュリティ確保）について」: [ページ](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (確認日: 2026-12-15)
- IPA「テレワークを行う際のセキュリティ上の注意事項」: [ページ](https://www.ipa.go.jp/security/anshin/measures/telework.html) (確認日: 2026-12-15)

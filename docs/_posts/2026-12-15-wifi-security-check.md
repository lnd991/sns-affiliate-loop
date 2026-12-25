---
layout: post
title: "Wi-Fiのセキュリティを確認する手順 — ルーター設定を一つずつ点検する"
description: "自宅のWi-Fiで、暗号化方式・2種類のパスワード・不要な機能・ファームウェア・接続機器を、管理画面で順に点検する手順を整理します。"
category: network
translation_key: wifi-security-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52092.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

自宅のWi-Fiは、一度設定したまま何年も触らないことが多いものです。暗号化方式やパスワード、ルーターの機能が初期設定のまま安全とは限りません。在宅ワークの前に、管理画面で順に点検します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Wi-Fiのセキュリティ確認は、暗号化方式、パスワード、不要な機能、更新、接続機器の順に進める">
<defs><marker id="arr-wifi-security-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 暗号化</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-security-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. パスワード</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-security-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. 不要な機能</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-security-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 更新</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-security-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 接続機器</text>
</svg>
<figcaption>上から順に、変更は一つずつ進めます。</figcaption>
</figure>

## 確認する前に準備する

まず、管理画面に入る情報を用意します。本体のラベルや説明書に、アドレス（例: 192.168.0.1）と初期のユーザー名・パスワードがあります。変える前に、現在のSSID、暗号化方式、パスワードが初期値かをメモします。変更は一度に一つにして、接続が切れたら元へ戻せるようにします。項目名は機種で異なります。基本の5つの対策は[自宅Wi-Fiのセキュリティ設定の記事](/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/)にまとめています。

点検する項目は次のとおりです。

| 点検項目 | 望ましい状態 | 判断の目安 |
| --- | --- | --- |
| 暗号化方式 | WPA3（非対応ならWPA2） | WEP・WPAのみなら更新か買い替え |
| ネットワークのパスワード | 推測されにくい固有のもの | 初期値・名前入りは変更 |
| 管理者パスワード | 初期値から変更済み | 未変更なら最優先 |
| WPS・UPnP・リモート管理 | 使わないならオフ | 説明書で必要性を確認 |
| ファームウェア | 最新の版 | 更新通知とサポート期間を確認 |

## 暗号化方式を確認する

最初に見るのは暗号化方式です。総務省はWPA2またはWPA3を選び、WEPは使わないよう案内しています。WEPは解読されやすく、安全とは言えません。Wi-Fi Allianceによれば、WPA3はWi-Fi CERTIFIED機器で必須で、WPA3-Personalはパスワード推測への保護を強め、Protected Management Frames（PMF）も必須です。FTCもWPA3 Personalを最良とし、だめならWPA2 Personalでよいとしています。WPAとWEPしかない古い機種は、更新か買い替えを検討します。

## パスワードは2種類ある

次に、パスワードを2つ確認します。端末をWi-Fiにつなぐネットワークのパスワードと、管理画面にログインする管理者パスワードです。FTCは、どちらも初期値のままにせず、名前・住所・ブランド名など推測されやすい語を使わないよう勧めています。SSIDに自分の名前や機種名があれば、これも変更します。ネットワーク側を変えると各端末で再入力が必要です。管理者側は忘れると困るので、安全な場所に記録します。

## 使っていない機能をオフにする

ルーターには攻撃面を広げる機能もあります。FTCは、WPS、UPnP、外部からのリモート管理を、必要でなければ無効にするよう挙げています。WPSはボタンで接続できる代わりに、パスワードなしの接続を許します。UPnPは設定を便利にする一方、意図しない穴を開けることがあります。機種で名前が異なるため、オフにする前に説明書で影響を確認し、ファイアウォールは有効のままにします。

## ファームウェアとサポート期間を確認する

ファームウェアは、不具合や脆弱性の修正を含みます。総務省は、サポート期限内のルーターを使い、最新にするよう案内しています。管理画面やメーカーのサポートページで版を確認し、新しければ更新します。更新中は接続が切れるため、余裕のあるときに行います。プロバイダーから借りている機器は、提供元の更新方針を確認します（FTC）。

## 接続機器とゲストネットワークを点検する

最後に、接続機器一覧を見ます。説明できる機器だけなら問題ありません。心当たりのない機器があれば、パスワードを変更し、一覧から消えるか再確認します。来客用や家電用に、別のゲストネットワークを用意すると、万一の被害を分けられます（FTC）。外出先なら[VPN利用前のチェックリスト](/sns-affiliate-loop/2026/12/11/vpn-for-remote-work-checklist/)、在宅ワーク全体の対策は[情報セキュリティ対策の記事](/sns-affiliate-loop/2026/12/09/iteration-075-home-office-security/)が参考になります。総務省も定期的な確認を勧めています。

## まとめ

- 変更は一度に一つ、現在の設定をメモしてから進める
- 暗号化方式はWPA2以上、できればWPA3を選ぶ
- 2つのパスワードを初期値から変え、不要な機能と更新も見直す

## 参考資料

- 総務省「無線LAN（Wi-Fi）の安全な利用（セキュリティ確保）について」: [ページ](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (確認日: 2026-12-15)
- Wi-Fi Alliance「Security」: [ページ](https://www.wi-fi.org/discover-wi-fi/security) (確認日: 2026-12-15)
- 米国連邦取引委員会（FTC）「How To Secure Your Home Wi-Fi Network」: [ページ](https://consumer.ftc.gov/articles/how-secure-your-home-wi-fi-network) (確認日: 2026-12-15)

---
layout: post
title: "ルーターのセキュリティ確認 — 管理画面・Wi-Fi・外部公開・接続機器を順に点検する"
description: "ルーターのセキュリティを確認するとき、管理画面のパスワード、ファームウェア、Wi-Fiの暗号化、リモート管理やUPnP、接続機器の一覧をどの順で見るかを整理します。"
category: network
translation_key: router-security-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52091.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

ルーターは、自宅のPCもスマートフォンもスマート家電も通る「入口」です。設置したときの設定のまま何年も使っていると、管理画面のパスワードが初期値のままだったり、昔のゲーム機のために開けたポートが残っていたりします。セキュリティ確認は、全部を一度に変える作業ではなく、影響の大きい項目から順に「今どうなっているか」を見て、必要なものだけ変える作業です。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="ルーターのセキュリティ確認は記録、管理画面、Wi-Fi、外部公開、接続機器の順に進める">
<defs><marker id="arr-router-security-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="78" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 記録</text>
<path d="M153 75H183" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-security-check)"/>
<rect x="188" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="258" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 管理画面</text>
<path d="M333 75H363" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-security-check)"/>
<rect x="368" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="438" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Wi-Fi</text>
<path d="M513 75H543" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-security-check)"/>
<rect x="548" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="618" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 外部公開</text>
<path d="M693 75H723" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-security-check)"/>
<rect x="728" y="45" width="64" height="60" rx="10" fill="#312e81"/>
<text x="760" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. 機器</text>
</svg>
<figcaption>先に現状を記録し、入口・電波・外部公開・接続機器の順に確認します。</figcaption>
</figure>

## 記録してから、優先順位を決める

管理画面にログインしたら、変更の前に、Wi-Fiの設定、管理画面のログイン方式、ポート開放、接続機器の一覧などをスクリーンショットか設定の書き出しで残します。「変えた日付・理由・元の値」をメモしておけば、つながらなくなったときに戻す判断が早くなります。作業は、設定変更の途中で接続が切れにくい有線LANのPCから行います。管理画面への入り方は[ルーターの管理画面で初期設定を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-admin-settings-checklist/)にまとめています。

## 管理画面の入口を固める

最初に見るのは、管理画面にログインするためのパスワードです。機器の初期パスワードのままなら、Wi-Fiにつながる人なら誰でも設定を変えられてしまいます。推測されにくい長いパスワードに変え、Wi-Fiのパスワードとは別のものにします。次にファームウェアを確認し、自動更新があれば有効にします。あわせて、メーカーのサポートページで型番のサポート終了予定を見ておくと、設定を見直すより買い替えを先に考えたほうがよい機器かどうかが分かります。

## Wi-Fiの暗号化とパスワードを確認する

Wi-Fiの暗号化は、WPA3 Personal を第一候補にし、古い端末がある場合は WPA2/WPA3 Transitional を選びます。WEPやTKIP、「暗号化なし」の設定が残っていないかを確認します。Appleのサポートページも、WPA3 Personal か WPA2/WPA3 Transitional を推奨し、WEP・TKIP・オープンな設定を避けるよう案内しています。パスワードは、家族や来客に教えてもよいWi-Fi用と、管理画面用を分け、どちらも長く推測されにくいものにします。

## 外から入られる設定を閉じる

次は、インターネット側から家の中に入る経路です。外出先から操作する予定がなければ、リモート管理はオフにします。UPnPは、ゲーム機やアプリが自動でポートを開ける仕組みなので、使っていない機器があるならオフも選択肢になります。手動で開けたポートは、何のために開けたか説明できるかで判断します。

| 項目 | 危ない状態の例 | 確認後の判断 |
| --- | --- | --- |
| 管理画面 | 初期パスワードのまま | すぐに変更し、Wi-Fiとは別にする |
| ファームウェア | 更新が止まっている | 自動更新を有効に。サポート終了なら買い替えも検討 |
| Wi-Fi暗号化 | WEP・TKIP・暗号化なし | WPA2以降にし、古い端末側を替える |
| リモート管理 | 使わないのに有効 | オフにする |
| UPnP・ポート開放 | 説明できない設定が残る | 使っていないものから閉じる |

## 接続機器の一覧と、見覚えのない機器

管理画面の接続一覧を、家にある端末と突き合わせます。名前が型番や「unknown」でも、台数と接続時間で見当がつきます。心当たりのない機器があれば、まずWi-Fiのパスワードを変更し、その後で機器の特定を進めます。MACアドレスのフィルターは、アドレスを偽装できるため、暗号化の代わりにはなりません。点検の全体像は[自宅Wi-Fiのセキュリティ点検を始める前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/wifi-security-audit-checklist/)、管理パスワードの変更手順は[ルーターの管理パスワードを変える](/sns-affiliate-loop/2026/12/15/iteration-163-network-router-password/)も参考にしてください。

## まとめ

- 変更の前に、画面と設定を記録する
- 管理画面のパスワード、ファームウェア、サポート期間を先に見る
- Wi-FiはWPA2以降の暗号化と、長いパスワードにする
- リモート管理・UPnP・ポート開放は、説明できないものを閉じる
- 接続機器の一覧を照合し、半年に一度の確認を習慣にする

あわせて読みたい: [Wi-Fiの接続機器が増えてきたとき — 一覧と利用状況から順に確認する](/sns-affiliate-loop/2026/12/15/wifi-many-devices-check/)

## 参考資料

- 総務省「無線LAN（Wi-Fi）の安全な利用（セキュリティ確保）について」: [ページ](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (確認日: 2026-12-15)
- Apple Support「Recommended settings for Wi-Fi routers and access points」: [ページ](https://support.apple.com/en-us/102766) (確認日: 2026-12-15)

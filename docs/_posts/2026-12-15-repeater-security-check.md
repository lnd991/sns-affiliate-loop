---
published: false
layout: post
title: "Wi-Fi中継機のセキュリティ確認 — 管理画面・暗号化・動作モードを順に点検する"
description: "Wi-Fi中継機は手軽に電波を延ばせる一方、管理画面や暗号化が設定時のままになりがちです。中継機ならではの確認点を、管理画面、暗号化、動作モード、SSIDの見せ方と更新の順に整理します。"
category: network
translation_key: repeater-security-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52229.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E4%B8%AD%E7%B6%99%E6%A9%9F&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Wi-Fi中継機は、親機の電波が届きにくい部屋を手軽に補える機器です。ただ、ルーター本体だけを点検し、中継機は設定したときのまま、という家庭は少なくありません。中継機もネットワークに入る「もう一台の入口」であり、独自の管理画面を持ちます。ここでは中継機ならではの確認点を、影響の大きい順に整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="中継機のセキュリティ確認は、管理画面、暗号化、動作モード、SSID、更新の順に進める">
<defs><marker id="arr-repeater-security-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="27" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="92" y="82" text-anchor="middle" fill="#ffffff" font-size="13">1. 管理画面</text>
<path d="M160 75H178" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-security-check)"/>
<rect x="181" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="246" y="82" text-anchor="middle" fill="#ffffff" font-size="13">2. 暗号化</text>
<path d="M314 75H332" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-security-check)"/>
<rect x="335" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="400" y="82" text-anchor="middle" fill="#ffffff" font-size="13">3. 動作モード</text>
<path d="M468 75H486" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-security-check)"/>
<rect x="489" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="554" y="82" text-anchor="middle" fill="#ffffff" font-size="13">4. SSID</text>
<path d="M622 75H640" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-security-check)"/>
<rect x="643" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="708" y="82" text-anchor="middle" fill="#ffffff" font-size="13">5. 更新</text>
</svg>
<figcaption>中継機も一台の機器として、入口・暗号化・モード・SSID・更新の順に確認します。</figcaption>
</figure>

## 中継機は「もう一台の入口」として見る

中継機は親機と端末の間で通信を中継するため、端末から見ると親機と同じネットワークの入口になります。FTCは、家庭のWi-Fiでは管理画面のパスワードを初期値から変え、Wi-Fi用と管理用の2つを分けることを勧めています。この考え方は中継機にもそのまま当てはまります。中継機の管理画面は専用のアドレスやアプリから開くことが多く、設定後は触らないため、初期パスワードが残りやすい場所です。

## 管理画面のパスワードと不要な機能

まず管理画面にログインし、次の項目を見ます。管理者パスワードが初期値のままでないか、Wi-Fiのパスワードと使い回していないか、WPSや外部からのリモート管理が有効のままでないか、です。FTCはWPS・UPnP・リモート管理を、必要なければオフにするよう挙げています。中継機はWPSボタンで親機と接続する機種もあるため、接続が済んだ後に無効にできるか説明書で確認します。項目名は機種で異なるので、変える前に現在値をメモします。

## 暗号化を親機とそろえる

次に暗号化です。中継機は親機の電波を延ばすだけに見えても、端末とは中継機自身が暗号化してやり取りします。総務省は家庭のWi-FiでWPA2またはWPA3を選び、WEPを使わないよう案内しています。AppleはWPA3 Personalを第一候補とし、古い端末との互換性が必要ならWPA2/WPA3 Transitionalを選ぶよう案内しています。Wi-Fi Allianceによれば、WPA3はWi-Fi CERTIFIED機器で必須で、Protected Management Frames（PMF）も必須です。親機がWPA3なのに中継機だけWPA2、あるいは中継機が別名のSSIDを出している場合は、両方の設定を確認します。

## 動作モードと二重ルーターを確認する

中継機には、親機のSSIDをそのまま延ばす中継モード、有線でつないでアクセスポイントとして動かすモード、ルーターとして動くモードがあります。モードを取り違えると、DHCPサーバーやNATが二重になることがあります。Appleは、ネットワークにDHCPサーバーは1台だけにし、NATもルーター1台だけ有効にするよう案内しています。二重ルーターになると、端末によってつながらない、管理画面が見つからないといった症状が出ます。中継機側が「ルーターモード」になっていないか、DHCPが意図せず有効になっていないかを確認します。ゲストネットワークを延ばしている場合は、来客用が自宅の機器と分離されているかも見ておきます。

## SSIDの見せ方とファームウェアを見直す

最後に、SSIDの見せ方と更新です。SSIDを隠す設定は検出を防げず、Appleも非推奨としているため、暗号化で守るのが基本です。MACアドレスによる接続制限も、アドレスは偽装できるため暗号化の代わりにはなりません（Apple）。ファームウェアは総務省も更新を挙げており、Appleは自動更新を有効にするよう勧めています。サポートが終わった機種は買い替えも検討します。置き場所や親機との接続状態は、セキュリティとは別に[中継機の設定を見直す記事](/sns-affiliate-loop/2026/12/15/fiber-line-security-check/)で扱っています。

関連して、[Wi-Fiのセキュリティを確認する手順](/sns-affiliate-loop/2026/12/15/fiber-line-security-check/)、[ルーターのセキュリティ確認](/sns-affiliate-loop/2026/12/15/fiber-line-security-check/)も参考にしてください。

## まとめ

- 中継機も管理画面を持つ「もう一台の入口」として点検する
- 管理用とWi-Fi用のパスワードを分け、WPSやリモート管理を見直す
- 暗号化を親機とそろえ、WEPや暗号化なしを残さない
- 動作モードの取り違えによる二重ルーター・二重DHCPを確認する
- SSIDの見せ方とファームウェア、サポート期間を定期的に見直す

## 参考資料

- 総務省「無線LAN（Wi-Fi）の安全な利用（セキュリティ確保）について」: [ページ](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (確認日: 2026-12-15)
- 米国連邦取引委員会（FTC）「How To Secure Your Home Wi-Fi Network」: [ページ](https://consumer.ftc.gov/articles/how-secure-your-home-wi-fi-network) (確認日: 2026-12-15)
- Wi-Fi Alliance「Security」: [ページ](https://www.wi-fi.org/discover-wi-fi/security) (確認日: 2026-12-15)
- Apple Support「Recommended settings for Wi-Fi routers and access points」: [ページ](https://support.apple.com/en-us/102766) (確認日: 2026-12-15)

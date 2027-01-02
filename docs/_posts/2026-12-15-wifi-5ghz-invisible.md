---
layout: post
title: "5GHzのSSIDが見えない、端末が対応していないだけかも？"
description: "5GHzのSSIDが端末の一覧に出ないときに、端末の対応、SSIDの名前と設定、ルーター側の無線設定、距離と再起動の順で確認する手順を整理します。"
category: network
translation_key: wifi-5ghz-invisible
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54022.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E5%AD%90%E6%A9%9F%20USB%205GHz%E5%AF%BE%E5%BF%9C%20Wi-Fi6&tag=loopbg-22"
affiliate_advertiser: "Amazon（Wi-Fi子機・USB・5GHz対応）"
---

2.4GHzのSSIDは見えるのに、5GHzのSSIDだけ一覧に出てこないことがあります。端末側が5GHzに対応していない、ルーター側で5GHzのSSIDが無効になっている、名前の付け方が区別しにくい、といった理由が考えられます。端末とルーターの両方から順に確認します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="5GHzのSSIDが見えないときは端末の対応、SSIDの表示、ルーターの無線設定、距離と再起動の順に確認する">
<defs><marker id="arr54022" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 端末の対応</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54022)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. SSIDの表示</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54022)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. ルーターの設定</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54022)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 距離と再起動</text>
</svg>
<figcaption>見えないのは端末側か、ルーター側かを先に分けると、設定を変える場所が間違えにくくなります。</figcaption>
</figure>

## 端末が5GHzに対応しているかを見る

最初に、その端末自体が5GHzのWi-Fiに対応しているかを確認します。古い端末や一部の機器は2.4GHzのみの場合があります。別の新しい端末で5GHzのSSIDが見えるかも試します。ほかの端末でも見えない場合は、ルーター側を疑います。端末の取扱説明書やメーカーの製品ページで、対応する無線の種類を確認できます。

## 見えているSSIDの名前を確認する

一覧に出ているSSIDが、2.4GHzと5GHzで同じ名前になっていないかを見ます。同じ名前の場合、端末は自動で接続先を切り替えるため、5GHzのSSIDが別には表示されません。ルーターの設定画面で、2.4GHz用と5GHz用に別名が付けられているか、1つのSSIDに統合する設定になっていないかを確認します。Appleの推奨設定でも、帯域ごとに名前を分ける構成が案内されています。

## ルーター側の無線設定を見る

ルーターの管理画面で、5GHzの無線が有効になっているか、SSIDの放送がオンになっているかを確認します。ゲスト用Wi-Fiや子機機能など、別のSSIDだけが有効な設定になっていないかも見ます。設定を変更した直後であれば、反映に時間がかかる場合もあります。ファームウェアが古い場合は、メーカー案内に従って更新します。

## 距離を近づけて再確認する

端末をルーターの近くに移動して、一覧を更新します。遠くの部屋からは見つけにくくても、近くでは見える場合は、設置場所や中継の検討対象になります。一覧の更新は、Wi-Fiのオンとオフを切り替えたり、端末を再起動したりしてもう一度見ます。Microsoftの案内でも、ネットワーク一覧の更新と、ルーターへの接近を試す手順が示されています。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| ほかの端末では見える | 端末の対応 | 端末の仕様とWi-Fi設定 |
| 近くでは見える | 設置場所と距離 | 障害物と置き場所 |
| どの端末でも見えない | ルーターの設定 | 5GHz無線の有効・無効 |
| 同じ名前で1つだけ見える | SSIDの統合設定 | 帯域ごとの名前分け |

SSID名やパスワードを変更した場合は、つながっている端末でネットワークを一度削除してから再参加します。直らない場合は、型番ごとの案内をメーカーのサポートで確認します。

## まとめ

- 端末が5GHzに対応しているか、別端末でも見えるかを比べる
- 2.4GHzと5GHzで同じSSID名になっていないかを見る
- ルーター側で5GHzの無線が有効かを確認する
- 近くに寄せて一覧を更新し、必要に応じて再起動する

設定全体の見直しは[ルーター設定の見直し](/sns-affiliate-loop/2026/12/15/router-settings-review/)、届きにくさはメッシュWi-Fiの確認リスト、自宅Wi-Fiの安全設定は[自宅Wi-Fiのセキュリティ](/sns-affiliate-loop/2026/12/15/fiber-line-security-check/)も参考にしてください。


## 条件に合うものを探す（PR）

<!-- affiliate-cta-20270102 -->
この記事にはアフィリエイト広告を含みます。5GHzのSSIDが見えない原因が端末側の非対応なら、ルーターを替えても直りません。5GHz対応のUSB Wi-Fi子機を足すほうが安く済む場合があります。

<a href="https://www.amazon.co.jp/s?k=Wi-Fi%E5%AD%90%E6%A9%9F%20USB%205GHz%E5%AF%BE%E5%BF%9C%20Wi-Fi6&tag=loopbg-22" rel="sponsored nofollow noopener" target="_blank" data-affiliate="1" data-ad-name="article-cta-body">5GHz対応のWi-Fi子機を見る →</a>

## あわせて読みたい

- [IPv6でつながらない、回線かルーターか端末か](/sns-affiliate-loop/2026/12/15/ipv6-connection-trouble/)
- [ルーターの障害かどうかを確かめる — 回線・ルーター・端末を順に切り分ける](/sns-affiliate-loop/2026/12/15/router-outage-check/)
- [光回線の速度が出ない｜原因の切り分けと対処](/sns-affiliate-loop/2026/12/15/fiber-line-slow-speed/)

## 参考資料

- Microsoft サポート「Fix Wi-Fi connection issues in Windows」: [ページ](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (確認日: 2026-12-15)
- Apple Support「Recommended settings for Wi-Fi routers and access points」: [ページ](https://support.apple.com/en-us/102766) (確認日: 2026-12-15)
- バッファロー「よくあるご質問」: [ページ](https://www.buffalo.jp/support/faq/) (確認日: 2026-12-15)

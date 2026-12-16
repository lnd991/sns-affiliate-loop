---
layout: post
title: "スマホのWi-Fi自動接続を切るときの確認 — 保存済みネットワークと設定から見る"
description: "スマホのWi-Fi自動接続を切るときに、保存済みネットワークを確認すること、自動接続をオフにするか削除するか、自宅Wi-Fiの扱い、切った後の接続確認を順に整理します。"
category: network
translation_key: smartphone-wifi-auto-connect-off
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-55010.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

外出先や駅前で、心当たりのないWi-Fiに勝手につながっていたことがあります。自動接続は、端末に保存されたネットワークを順に試す仕組みのため、保存済みの一覧を見直すことが近道です。総務省も、自宅以外のWi-Fiを使う場面では接続先を確認するよう案内しています。保存済みネットワークの確認から、削除と設定の順に整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="自動接続を切るときは保存済みネットワーク、自動接続の設定、削除、自宅Wi-Fiの確認の順に見る">
<defs><marker id="arr55010" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 保存済みを確認</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55010)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 自動接続を切る</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55010)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 不要分を削除</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55010)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. つながり方を確認</text>
</svg>
<figcaption>まず保存済みの一覧を見て、切る対象を決めます。</figcaption>
</figure>

## 保存済みネットワークを確認する

iPhoneでは「設定」→「Wi-Fi」で接続中のネットワークと保存済みの一覧を見ます。Androidでは「設定」→「ネットワークとインターネット」→「インターネット」からWi-Fiの設定を開きます。メニューの名前は機種やOSのバージョンで異なります。心当たりのないSSID、似た名前の重複、出張先や旧宅のネットワークが残っていないかを見ます。総務省のWi-Fi案内では、家庭用と公衆用の両方で、接続先や暗号化の確認が挙げられています。自宅のSSIDが外出先の同名ネットワークと重なる場合は、特に注意して見分けます。

## 自動接続を切るか、削除するか決める

iPhoneでは、ネットワークの詳細画面で「自動接続」をオフにすると、保存したまま自動接続だけを止められます。Androidでも、ネットワークごとの詳細で自動接続のトグルをオフにできる機種が多くなっています。もう一度使う予定があるネットワークは自動接続だけを切り、使わないネットワークは削除します。MicrosoftのWindows向け案内でも、問題のあるネットワークは一度削除(Forget)してからつなぎ直す手順が示されています。削除したネットワークは、次に使うときに選んでパスワードを入れ直す形になります。

## 自宅Wi-Fiの扱いを決める

自宅のネットワークまで自動接続を切ると、帰宅のたびに手動でつなぐ手間が増えます。自宅でだけ使うスマホなら、自宅の自動接続はオンのまま、外出先でよく使うネットワークだけを切るか削除するのが現実的です。逆に、同じSSIDの公衆Wi-Fiが多い場所へ行く場合は、自宅分も含めて自動接続の対象を見直します。ルーター側の設定は、Appleの推奨設定のように暗号化方式などを見るもので、スマホの自動接続そのものを止めるものではありません。端末側の保存済み一覧を先に整理します。

## 切った後に接続の様子を確認する

設定を変えたら、自宅でWi-Fiに接続できるか、外出先でモバイルデータ通信に戻ったときに通信量が増えていないかを確認します。公共のWi-Fiを使うときは、自動接続を切った分、公式の案内にあるSSIDかどうかを先に確かめてから接続します。職場のネットワークなど、業務で使う接続は削除前に管理者へ確認します。つながらなくなった自宅Wi-Fiは、ルーターの電源やパスワードを確認し、必要なら保存済みネットワークを削除して入れ直します。

## 状況から判断する

| 状況 | 判断 | 確認すること |
| --- | --- | --- |
| 心当たりのないSSIDが残っている | 削除する | 使った場所と時期 |
| 外出先でよく使うネットワーク | 自動接続だけオフ | 詳細画面の自動接続設定 |
| 自宅だけ使うスマホ | 自宅は自動接続のまま | 保存済み一覧の整理 |
| 同名の公衆Wi-Fiが多い | 切るか削除を検討 | 公式案内のSSIDか |

## まとめ

- 最初に保存済みネットワークの一覧を見て、心当たりのないSSIDを探す
- 使う予定があるものは自動接続をオフにし、使わないものは削除する
- 自宅Wi-Fiは必要に応じて自動接続のままにし、外出先の分だけ見直す
- 変更後は自宅接続とモバイルデータ通信の様子を確認する

夜間に遅くなるときは[夜にWi-Fiが遅いときの確認](/sns-affiliate-loop/2026/12/15/wifi-slow-at-night/)、外出先での注意は[公共Wi-Fiを使うときの確認](/sns-affiliate-loop/2026/12/15/public-wifi-caution-check/)も参考にしてください。

あわせて読みたい: [スマホのWi-Fi設定を見直す — 保存ネットワーク・自動接続・プライベートアドレス](/sns-affiliate-loop/2026/12/15/smartphone-wifi-settings-review/)

この記事にはアフィリエイト広告を含みます。

## 参考資料

- 総務省「無線LAN(Wi-Fi)の安全な利用(セキュリティ確保)について」: [ページ](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (確認日: 2026-12-15)
- Apple Support「Recommended settings for Wi-Fi routers and access points」: [ページ](https://support.apple.com/en-us/102766) (確認日: 2026-12-15)
- Microsoft サポート「Fix Wi-Fi connection issues in Windows」: [ページ](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (確認日: 2026-12-15)

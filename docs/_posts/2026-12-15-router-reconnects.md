---
layout: post
title: "Wi-Fiが何度も切れる、再接続と再起動はどう違う？"
description: "Wi-Fiが頻繁に切れて再接続されるときに、端末の省電力設定、電波とチャンネル、IPアドレスの取得、ルーターの設定とファームウェアの順で確認する手順を整理します。"
category: network
translation_key: router-reconnects
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52101.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%20Wi-Fi6%20%E3%83%A1%E3%83%83%E3%82%B7%E3%83%A5&tag=loopbg-22"
affiliate_advertiser: "Amazon（Wi-Fiルーター Wi-Fi6 メッシュ）"
---

**結論：**再接続が頻発する原因がルーターの処理能力不足なら、設定では直りません。

Wi-Fiが数分おきに切れてはつながり直すと、Web会議やオンライン作業が途中で止まります。ルーターのランプが消えて点き直すなら「再起動」、ランプが点いたまま端末だけが切れるなら「再接続」で、疑う場所が違います。負担の少ない順に切り分ける手順を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Wi-Fiの再接続が頻発するときは端末の設定、電波と干渉、IPアドレス、ルーター本体の順に確認する">
<defs><marker id="arrRouterReconnects" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 端末の設定</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 電波・干渉</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. IPアドレス</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. ルーター本体</text>
</svg>
<figcaption>再接続が頻発するときは、端末側から順に確認し、家中の端末で起きる場合はルーター本体を見ます。</figcaption>
</figure>

## 「再接続」と「再起動」を分ける

まず現象がどちらかを確認します。再起動はランプが一度消え、点き直すまで数十秒から数分かかります。再接続はランプが点いたままWi-Fiアイコンだけが切れ、数秒後に再びつながります。Microsoftのサポートでは、信号バーが上下に動いている間は接続処理中と説明されています。再接続なら、電源や熱より先に端末とIPアドレスを確認します。再起動側の確認は[ルーターの再起動が頻発するときの確認](/sns-affiliate-loop/2026/12/15/router-outage-check/)にまとめています。

## 端末の省電力設定を確認する

WindowsのノートPCなどでは、省電力のためにWi-Fiアダプターが一定時間で切れ、使うたびに再接続することがあります。Microsoftのサポートは次の2点を挙げています。デバイスマネージャーのWi-Fiアダプターのプロパティで「省電力のためにこのデバイスをオフにする」のチェックを外すこと。電源オプションの「ワイヤレスアダプターの設定」を最大パフォーマンスにすること。あわせてドライバーを最新にすると、切れ方の変化を比べやすくなります。

## 電波とチャンネルを見直す

次に電波です。Appleは、各バンドのSSIDを1つの名前に統一し、チャンネルは自動、2.4GHz帯の幅は20MHzにする設定を推奨しています。2.4GHz帯は電子レンジやBluetooth機器と干渉しやすく、近所のルーターと同じチャンネルになることもあります。Microsoftも干渉を減らすチャンネル変更の方法を案内しています。距離や壁、金属製の家具も影響するため、置き場所の確認は[Wi-Fiの届かない場所への対策](/sns-affiliate-loop/2026/12/15/fiber-line-slow-speed/)も参考にしてください。

## IPアドレスが取れているか確認する

切断のたびに「インターネットなし」になる場合は、IPアドレスの取得を疑います。Windowsではコマンドプロンプトで `ipconfig` を実行し、IPv4アドレスが 169.254.x.x になっていないかを見ます。Microsoftのサポートによると、これはルーターからIPアドレスを取得できなかった状態で、DHCPが有効か確認が必要です。`ipconfig /release` と `ipconfig /renew` で取り直し、直らなければルーターのDHCP設定を見ます。DHCPサーバーが複数あるとアドレスが重複して不安定になるため、Appleは1台だけにすることを勧めています。リース（貸し出し期間）も、切れる間隔と関係します。RFC 2131では、端末が延長を要求し、アドレスが正しくないとサーバーが拒否応答を返し、端末が設定を取り直す流れが定義されています。

## ルーターの設定とファームウェアを確認する

最後にルーター側です。総務省の自宅Wi-Fi向けガイドラインが挙げるのは5点です。WPA2/WPA3での暗号化、推測されにくいパスワード、サポート期限内の機器、最新ファームウェア、設定の定期確認です。Appleもファームウェアの自動更新と、WPA3（未対応機器があればWPA2/WPA3の移行モード）を推奨しています。設定を変えたら、各端末でネットワークを削除してから再参加すると反映されます。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 一定の時間ごとに切れる | 端末の省電力 | アダプターの電源管理、電源プラン |
| 特定の部屋や時間帯で切れる | 電波・干渉 | チャンネル、2.4GHzの幅、距離 |
| 切れた後「インターネットなし」 | IPアドレス | 169.254.x.x、releaseとrenew |
| 家中の端末が同時に切れる | ルーター本体 | ファームウェア、ランプ、接続台数 |

## まとめ

- ランプが点き直すなら再起動、点いたままなら再接続として分ける
- 端末のWi-Fiアダプターの省電力設定とドライバーを先に確認する
- チャンネルと2.4GHzの幅、SSIDの統一を見直す
- IPアドレスが取れているかを確認し、DHCPの重複とリースを調べる
- それでも続くなら、ファームウェアと暗号化の設定を最新にする

自宅Wi-Fi全体の設定は[自宅Wi-Fiのセキュリティ設定](/sns-affiliate-loop/2026/12/15/fiber-line-security-check/)も参考にしてください。

あわせて読みたい: [夜だけWi-Fiが遅く感じるとき — 同じ条件で確認する順序](/sns-affiliate-loop/2026/12/15/fiber-line-slow-speed/)

## 条件に合うものを探す（PR）

<!-- affiliate-cta-20270103 -->
この記事にはアフィリエイト広告を含みます。再接続が頻発する原因がルーターの処理能力不足なら、設定では直りません。Wi-Fi 6対応に絞って選ぶのが失敗回避です。

<a href="https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%20Wi-Fi6%20%E3%83%A1%E3%83%83%E3%82%B7%E3%83%A5&tag=loopbg-22" rel="sponsored nofollow noopener" target="_blank" data-affiliate="1" data-ad-name="article-cta-body">Wi-Fi 6対応で絞って見る →</a>

## 参考資料

- Microsoft サポート「Fix Wi-Fi connection issues in Windows」: [ページ](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (確認日: 2026-12-15)
- Apple Support「Recommended settings for Wi-Fi routers and access points」: [ページ](https://support.apple.com/en-us/102766) (確認日: 2026-12-15)
- 総務省「無線LAN（Wi-Fi）の安全な利用（セキュリティ確保）について」: [ページ](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (確認日: 2026-12-15)
- IETF RFC 2131「Dynamic Host Configuration Protocol」: [ページ](https://www.rfc-editor.org/rfc/rfc2131) (確認日: 2026-12-15)

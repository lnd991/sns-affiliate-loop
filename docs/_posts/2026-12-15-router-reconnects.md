---
layout: post
title: "Wi-Fiの再接続が頻発するときの切り分け手順"
description: "Wi-Fiが頻繁に切れて再接続されるときに、端末の省電力設定、電波とチャンネル、IPアドレスの取得、ルーターの設定とファームウェアの順で確認する手順を整理します。"
category: network
translation_key: router-reconnects
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52101.svg
---

Wi-Fiが数分おきに切れてはつながり直す、という状態が続くと、Web会議やオンライン作業が途中で止まります。ルーターのランプが消えて点き直しているなら「再起動」ですが、ランプは点いたままなのに端末だけが切断される場合は「再接続」で、疑う場所が異なります。ここでは、再接続が頻発するときに、負担の少ない順に切り分ける手順を整理します。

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

まず現象がどちらかを確認します。再起動は、ルーターやモデムのランプが一度消えて、点き直すまで数十秒から数分かかります。再接続は、ランプが点いたまま端末のWi-Fiアイコンだけが切れ、数秒後に再びつながります。Microsoftのサポートでは、Wi-Fiアイコンの信号バーが上下に動いている間は接続処理中と説明されています。切り分けの起点が違うため、再接続の場合は電源や熱より先に、端末とIPアドレスの確認から始めます。再起動側の確認は[ルーターの再起動が頻発するときの確認](/sns-affiliate-loop/2026/12/15/router-reboot-frequent/)にまとめています。

## 端末の省電力設定を確認する

WindowsのノートPCなどでは、省電力のためにWi-Fiアダプターが一定時間使われないと切られ、使うたびに再接続することがあります。Microsoftのサポートは、デバイスマネージャーのWi-Fiアダプターのプロパティで「省電力のためにこのデバイスをオフにする」のチェックを外すこと、電源オプションの「ワイヤレスアダプターの設定」を最大パフォーマンスにすることが挙げられています。あわせてアダプターのドライバーを最新にしておくと、切れ方の変化を比べやすくなります。

## 電波とチャンネルを見直す

次に電波の状態です。Appleの推奨設定では、各バンドのSSIDを1つの名前に統一すること、チャンネルは自動、2.4GHz帯のチャンネル幅は20MHzにすることが挙げられています。2.4GHz帯は電子レンジやBluetooth機器と干渉しやすく、近所のルーターが同じチャンネルを使っていることもあります。Microsoftのサポートも、干渉を減らすためにルーターのチャンネルを変更する方法を案内しています。ルーターとの距離や壁、金属製の家具も影響するため、置き場所の確認は[Wi-Fiの届かない場所への対策](/sns-affiliate-loop/2026/12/15/wifi-dead-zone/)も参考にしてください。

## IPアドレスが取れているか確認する

切断のたびに「インターネットなし」になる場合は、IPアドレスの取得を疑います。Windowsではコマンドプロンプトで `ipconfig` を実行し、IPv4アドレスが 169.254.x.x になっていないかを見ます。Microsoftのサポートによると、この表示はルーターからIPアドレスを取得できなかった状態で、DHCPが有効かどうかの確認が必要です。`ipconfig /release` と `ipconfig /renew` で取り直し、直らなければルーターのDHCP設定を見ます。DHCPサーバーがネットワーク内に複数あるとアドレスが重複して接続が不安定になるため、Appleは1台だけにすることを勧めています。またDHCPのリース（IPアドレスの貸し出し期間）は、切れる間隔と関係することがあります。RFC 2131では、端末がリースの延長を要求し、アドレスが正しくないとサーバーが拒否応答を返すと端末が設定を取り直す流れが定義されています。

## ルーターの設定とファームウェアを確認する

最後にルーター側です。総務省の自宅Wi-Fi利用者向けガイドラインは、WPA2またはWPA3での暗号化、推測されにくいパスワード、サポート期限内の機器、最新ファームウェア、設定の定期的な確認の5点を挙げています。Appleもファームウェアの自動更新や、WPA3（対応していない機器があればWPA2/WPA3の移行モード）を推奨しています。設定を変えたときは、各端末でいったんネットワークを削除してから再参加すると、新しい設定が反映されます。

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

自宅Wi-Fi全体の設定は[自宅Wi-Fiのセキュリティ設定](/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/)も参考にしてください。

あわせて読みたい: [夜だけWi-Fiが遅く感じるとき — 同じ条件で確認する順序](/sns-affiliate-loop/2026/12/15/wifi-slow-at-night/), [Wi-Fiの接続機器が増えてきたとき — 一覧と利用状況から順に確認する](/sns-affiliate-loop/2026/12/15/wifi-many-devices-check/)

## 参考資料

- Microsoft サポート「Fix Wi-Fi connection issues in Windows」: [ページ](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (確認日: 2026-12-15)
- Apple Support「Recommended settings for Wi-Fi routers and access points」: [ページ](https://support.apple.com/en-us/102766) (確認日: 2026-12-15)
- 総務省「無線LAN（Wi-Fi）の安全な利用（セキュリティ確保）について」: [ページ](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (確認日: 2026-12-15)
- IETF RFC 2131「Dynamic Host Configuration Protocol」: [ページ](https://www.rfc-editor.org/rfc/rfc2131) (確認日: 2026-12-15)

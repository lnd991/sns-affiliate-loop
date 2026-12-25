---
layout: post
title: "IPアドレスが取得できないときの切り分け手順"
description: "169.254で始まるアドレスが付いたときに、接続・ルーターのDHCP・端末設定の順で確認し、原因を絞り込む手順をまとめます。"
category: network
translation_key: iteration-162-network-ip-not-assigned
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51018.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

在宅ワーク中にWeb会議へ入ろうとしたら「インターネットなし」と表示され、接続情報を見ると169.254.で始まるアドレスが付いていた、ということがあります。Microsoftのサポート情報でも、169.254.x.xは「WindowsがルーターからIPアドレスを取得できなかった」ことを示すと説明されています。機器を買い替える前に、確認する順序を決めておくと、原因の切り分けが早くなります。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="IPアドレスを取得できないときは、表示、接続、DHCP、端末設定の順に確認する">
<defs><marker id="arr162" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 表示を確認</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr162)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 接続を確認</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr162)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. DHCPを確認</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr162)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 端末を切り分け</text>
</svg>
<figcaption>表示を確認したら、接続、ルーターのDHCP、端末と順に進み、問題が見つかった段階で止めます。</figcaption>
</figure>

## 169.254で始まるアドレスは「未取得」のサイン

169.254/16は、DHCPからアドレスをもらえない端末が、同じリンク内だけで通信できるように自分へ割り当てる「リンクローカルアドレス」です（RFC 3927）。同じネットワークにつながっている機器同士の限られた通信には使えますが、ルーターを越えた通信には向かないため、インターネットには出られません。つまりこのアドレスは故障の証明ではなく、「アドレスを配る側から返事が来ていない」というサインです。DHCPは端末の要求にサーバーが応答してアドレスなどを渡す仕組みなので（RFC 2131）、まずはそのやり取りが届いているかを確認します。

## まず端末の表示と接続を確認する

- Wi-Fiなら、意図したSSIDにつながっているか（隣の部屋のSSIDやゲスト用でないか）
- 有線なら、ケーブルがPCとルーターのLANポートに挿さっているか、リンクのランプが点いているか
- 機内モードやWi-Fiのオフ、つなぎっぱなしのVPNが残っていないか

Windowsでは、コマンドプロンプトで `ipconfig` を実行し、使っている接続の「IPv4 アドレス」と「デフォルト ゲートウェイ」を見ます。169.254で始まり、ゲートウェイが空なら、アドレスを受け取れていません。

## ルーター側のDHCPを確認する

ルーターの管理画面にログインし、DHCPサーバー機能が有効か、払い出し範囲が設定されているか、接続台数の上限に達していないかを確認します。機器に固定アドレスを手で設定した心当たりがある場合は、アドレスの重複も疑います。設計の考え方は[自宅ネットワークのIPアドレスを設計する前の確認](/sns-affiliate-loop/2026/12/12/home-network-ip-planning-checklist/)、特定の機器を固定したいときは[DHCPの固定割り当て（予約）を設定する前の確認](/sns-affiliate-loop/2026/12/12/router-dhcp-reservation-checklist/)にまとめています。管理画面の入り方が分からない場合は[ルーターの管理画面で初期設定を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-admin-settings-checklist/)も参考にしてください。

## 端末側かネットワーク側かを切り分ける

| 症状 | 疑う場所 |
| --- | --- |
| 169.254で始まり、ゲートウェイが空 | DHCPから未取得。接続とルーターのDHCP |
| 別の端末ではつながる | 端末側の設定やドライバー |
| どの端末でも169.254になる | ルーターか上位の回線機器 |
| 有線ではつながる | Wi-Fi部分（電波、パスワード、帯域） |

同じWi-Fiに別のスマートフォンやPCをつないで比べると、切り分けやすくなります。別の端末では普通に使えるなら端末側、すべての端末で169.254になるならルーターか回線側の可能性が高いです。

## 再取得とリセットは戻せる状態で行う

Windowsでは、管理者権限のコマンドプロンプトで `ipconfig /release` に続けて `ipconfig /renew` を実行すると、アドレスの取り直しを試せます（Microsoft）。改善しない場合の `netsh winsock reset` や `netsh int ip reset`、ネットワークのリセットは設定を初期化する操作なので、VPNや共有の設定を控えてから最後に行います。ルーターの再起動（電源を抜いて30秒ほど待ってから入れ直す）は、設定を消さずに試せる基本の操作です。

## まとめ

- 169.254で始まるアドレスは、DHCPからアドレスをもらえていないサイン
- 接続（SSID・ケーブル）、ルーターのDHCP、端末の順に確認する
- 別端末や有線で試して、端末側か回線側かを切り分ける
- リセットは設定が初期化されるため、控えてから最後に行う

あわせて読みたい: [名前解決ができないときの切り分け — DNSから順に確認する](/sns-affiliate-loop/2026/12/15/dns-not-resolving/)、[夜に回線が遅くなるときの切り分け — 有線とWi-Fiを比べる](/sns-affiliate-loop/2026/12/15/evening-internet-slow/), [IPアドレスの競合が疑われるときの確認 — 同じ番号が重なっていないか見る](/sns-affiliate-loop/2026/12/15/ip-address-conflict/), [モバイルルーターの再接続が頻発するときの切り分け手順](/sns-affiliate-loop/2026/12/15/mobile-router-reconnects/)

## 参考資料

- Microsoft Support「Fix Wi-Fi connection issues in Windows」: [ページ](https://support.microsoft.com/en-us/windows/fix-wi-fi-connection-issues-in-windows-9424a1f7-6a3b-65a6-4d78-7f07eee84d2c) (確認日: 2026-12-15)
- RFC 3927「Dynamic Configuration of IPv4 Link-Local Addresses」: [ページ](https://www.rfc-editor.org/rfc/rfc3927) (確認日: 2026-12-15)
- RFC 2131「Dynamic Host Configuration Protocol」: [ページ](https://www.rfc-editor.org/rfc/rfc2131) (確認日: 2026-12-15)

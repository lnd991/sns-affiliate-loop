---
layout: post
title: "IPアドレスの競合が疑われるときの確認 — 同じ番号が重なっていないか見る"
description: "接続が急に切れる、IPアドレスの競合という表示が出る場合に、自宅ネットワーク内で同じIPアドレスが重なっていないか、DHCPの割り当てと固定設定を見直す手順を整理します。"
category: network
translation_key: ip-address-conflict
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53012.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

「IPアドレスの競合」という表示は、ネットワーク内に同じIPアドレスを使っている機器がもう1台あることを知らせています。すぐに設定を書き換える前に、どの機器がその番号を持っているかを確認し、固定設定と自動割り当ての重なりを解消します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="IPアドレスの競合は表示、割り当て、固定設定、再起動の順に確認する">
<defs><marker id="arr53012" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 表示を見る</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53012)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 割り当て</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53012)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 固定設定</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53012)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 再接続</text>
</svg>
<figcaption>番号の重なりが原因なら、重なっている機器を見つけることが先決です。</figcaption>
</figure>

## 表示と自分のIPアドレスを確認する

競合の表示が出たら、まずその機器で現在使っているIPアドレスを確認します。Windowsならネットワーク設定から接続中のネットワークを開き、IPv4アドレスの欄を見ます。表示に具体的な番号が書かれていればメモしておきます。Macではネットワーク設定の詳細からTCP/IPの項目で確認できます。競合相手は、表示された番号と同じアドレスを持つ別の機器です。

## ルーターの割り当て一覧を見る

次にルーターの管理画面で、接続中の機器と割り当てられているIPアドレスの一覧を確認します。同じ番号が2つの機器に割り当てられている、あるいは固定で使っている番号をDHCPの自動割り当て範囲に含めてしまっている、といった重なりが見えます。プリンターやネットワーク対応機器に固定設定を入れている場合は、特にこの重なりが起きやすいです。

## 固定設定を見直す

重なりが見つかったら、固定設定を入れている機器側の番号を、自動割り当ての範囲外に移すか、ルーター側で機器ごとにアドレスを予約する方法に切り替えます。設定を変える前に、その機器が何のために固定番号を使っているかを確認しておきます。変更後は機器を再起動し、ネットワークへの再接続を待ちます。MicrosoftのWi-Fi接続の案内でも、ネットワーク設定の確認と再接続が基本手順になっています。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 競合の表示が出て切れる | 番号の重なり | 自分のIPアドレスと表示をメモする |
| 特定の機器だけつながらない | 固定設定 | その機器のIPアドレス設定 |
| 新しい機器を足してから起きた | DHCP範囲 | ルーターの割り当て一覧 |
| 表示が消えない | 古い割り当て | 機器とルーターの再起動 |

## まとめ

- 表示と自分のIPアドレスを確認してから対処する
- ルーターの割り当て一覧で同じ番号の重なりを探す
- 固定設定は自動割り当ての範囲外か、アドレス予約に寄せる
- 設定を変えたら機器を再起動して再接続を確認する

自宅ネットワーク全体の点検は[在宅ワークのネットワーク環境](/sns-affiliate-loop/2026/12/09/iteration-139-home-office-network/)、Wi-Fiの安全な使い方は[自宅Wi-Fiのセキュリティ](/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/)も参考にしてください。

## 参考資料

- Microsoft サポート「Fix Wi-Fi connection issues in Windows」: [ページ](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Fix Ethernet connection problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-ethernet-connection-problems-in-windows) (確認日: 2026-12-15)
- Apple「MacのTCP/IP設定を変更する」: [ページ](https://support.apple.com/ja-jp/guide/mac-help/change-tcpip-settings-on-mac-mchlp2628/mac) (確認日: 2026-12-15)

---
layout: post
title: "VPN障害か回線か、切り分けで迷わない順番"
description: "VPNが使えないときに、提供元の障害なのか自宅回線や端末の問題なのかを、VPNなしの確認、別端末・別回線での比較、公式の障害情報、記録して問い合わせる順に切り分ける手順を整理します。"
category: network
translation_key: vpn-outage-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52079.svg
affiliate: false
---

VPNが突然つながらなくなると、設定を変えたくなります。しかし先に「障害かどうか」を確かめれば、触る必要のない箇所を変えずに済みます。材料は、VPNなしの回線、別の端末や回線での再現、提供元や勤務先の障害情報の3つです。仕事用のVPNは、所属組織の案内を最優先にします。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="VPNの障害かどうかは、VPNなしの回線、別端末と別回線、公式の障害情報、記録と連絡の順に確かめる">
<defs><marker id="arrvpnoutage" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="165" height="60" rx="10" fill="#312e81"/>
<text x="92" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. VPNなしの回線</text>
<path d="M180 75H210" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrvpnoutage)"/>
<rect x="215" y="45" width="165" height="60" rx="10" fill="#312e81"/>
<text x="297" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 他端末・他回線</text>
<path d="M385 75H415" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrvpnoutage)"/>
<rect x="420" y="45" width="165" height="60" rx="10" fill="#312e81"/>
<text x="502" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 公式の障害情報</text>
<path d="M590 75H620" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrvpnoutage)"/>
<rect x="625" y="45" width="165" height="60" rx="10" fill="#312e81"/>
<text x="707" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 記録して連絡</text>
</svg>
<figcaption>再現する条件が広いほど、疑う場所はVPN側に近づきます。</figcaption>
</figure>

## まずVPNなしで回線を確かめる

VPNはインターネット回線の上に作る接続です。最初に、Wi-Fiまたは有線がつながっているか、VPNを切った状態で普通のWebサイトが開けるかを見ます。開けないなら、VPNより前の回線が原因です。コマンドプロンプトで `ipconfig` を実行し、既定ゲートウェイに `ping` が通るかを確かめます（Microsoft）。ルーターには届くのにインターネットに出られない場合は、モデムやプロバイダー側の問題が疑われます。可能なら別の端末から障害情報を見ます。回線そのものの選び方は[在宅ワークのためのインターネット回線](/sns-affiliate-loop/2026/12/09/iteration-068-home-internet-line/)も参考にしてください。

接続できているかは、状態表示でも確認します。WindowsではVPN設定画面の接続名の下に「Connected」と出るか、タスクバーに青い盾のアイコンが出ていれば接続済みです（Microsoft）。

## 症状を分けて疑う場所を絞る

ひとくちに「つながらない」といっても、原因の層は違います。症状ごとに、先に見る場所を分けます。

| 症状 | 先に疑う場所 | 見ること |
| --- | --- | --- |
| つながらず認証エラーが出る | アカウント・証明書 | エラー文（OpenVPNのAUTH_FAILEDなど）、パスワードや証明書の期限 |
| VPNを切ると速い | VPNの経路・設定 | VPNオンとオフで同じ作業を比べる |
| しばらく使うと切れる | 通信の維持・NAT | アプリのログ、NAT越しならキープアライブ |
| VPNなしでもサイトが開けない | 自宅回線 | ルーターへのping、別端末での確認 |
| 社内サイトだけ開けない | 通信範囲・DNS | 分割トンネリングの設定、社内からの案内 |

認証エラーは障害ではなく、入力や証明書の問題のこともあります。OpenVPNのAUTH_FAILEDは、サーバーが認証の失敗を検知したときのメッセージです。まずエラー文をそのまま残し、[VPNに接続できないときの切り分け](/sns-affiliate-loop/2026/12/15/router-outage-check/)で層を分けます。速度の症状は[VPNの速度が出ないときに確認すること](/sns-affiliate-loop/2026/12/15/fiber-line-slow-speed/)が参考になります。

## 別の端末・別の回線で同じか見る

スマートフォンのテザリングなど、別の回線で同じVPNを試します。同じ症状が出れば、端末よりVPN側（提供元、接続先、アカウント）の可能性が高まります。1台だけなら、端末側の設定やOSの更新を疑います。時間帯も記録し、朝だけ、特定の場所だけなど、共通する条件を探します。

## 提供元・勤務先の障害情報を見る

個人で契約しているVPNなら、提供元の公式サイトやステータスページを確認します。会社のVPNなら、社内のお知らせやヘルプデスクが正しい情報源です。SNSの投稿は参考程度にして、公式の情報と混ぜないようにします。

再接続を繰り返しても、待ち時間が短くなるわけではありません。OpenVPNのマニュアルでは、再接続の間隔は既定1秒です。同じ接続先に5回失敗するごとに倍になり、最大300秒まで延びます。何度も操作せず、ログを見ながら待ちます。NATやファイアウォール越しで切れやすい場合は、WireGuardの案内にあるキープアライブ（目安は25秒）が手がかりになります。

## 記録して問い合わせる

問い合わせる前に、次をメモすると話が早くなります。

- 発生した日時と、今も続いているか
- 表示されたエラー文（画面の写真でもよい）
- VPNアプリ名、OSとアプリのバージョン
- VPNなしで回線が使えるか、別の端末・回線で再現するか
- 試した操作（再起動、再接続など）とその結果

問い合わせる間にも、避けた方がよい操作があります。会社から配布された接続先や認証方式を自己判断で変える、セキュリティソフトを止めたまま使う、未承認の別ルートで社内にアクセスする、一度に複数の設定を変える、の4つです。パスワードや秘密鍵、社内のネットワーク情報は、管理者が指定した方法以外では送りません。

## まとめ

- VPNなしで回線が使えるかを最初に見る
- 別の端末・回線で再現するかで、端末側かVPN側かを分ける
- 公式の障害情報を確認し、会社のVPNは管理者の案内に従う
- エラー文と試した手順を記録し、設定の変更は一度に一つにする

## あわせて読みたい

- [中継機の障害か回線か、親機から順に切り分ける](/sns-affiliate-loop/2026/12/15/repeater-outage-check/)
- [ルーターの障害かどうかを確かめる — 回線・ルーター・端末を順に切り分ける](/sns-affiliate-loop/2026/12/15/router-outage-check/)
- [有線LANがつながらない、ケーブルか回線か順に切り分ける](/sns-affiliate-loop/2026/12/15/wired-lan-outage-check/)

## 参考資料

- Microsoft サポート「Fix Wi-Fi connection issues in Windows」: [ページ](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Connect to a VPN in Windows」: [ページ](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/connect-to-a-vpn-in-windows) (確認日: 2026-12-15)
- WireGuard「Quick Start」: [ページ](https://www.wireguard.com/quickstart/) (確認日: 2026-12-15)
- OpenVPN「OpenVPN 2.6 Manual」: [ページ](https://openvpn.net/community-resources/reference-manual-for-openvpn-2-6/) (確認日: 2026-12-15)

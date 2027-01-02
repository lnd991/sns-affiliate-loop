---
layout: post
title: "ルーター設定を変える前に、元に戻せる記録を残す"
description: "ルーターの設定を変える前に、元に戻せる状態を作っておく手順を、現状の記録、設定ファイルの保存、変更を一つに絞る方法、つながらないときの戻し方の順に整理します。"
category: network
translation_key: router-rollback
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52103.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

ルーターの設定変更は、うまくいけば数分で終わりますが、つながらなくなると作業が止まります。在宅ワークではWeb会議もファイルのやり取りもルーター1台に乗るため、戻せる状態を先に作ることが変更より大事です。変更前の記録、バックアップ、変更の進め方、戻し方の順に整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="ルーターの設定は記録、バックアップ、一つだけ変更、動作確認、戻すか確定の順に進める">
<defs><marker id="arr-router-rollback" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 記録</text>
<path d="M155 75H165" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-rollback)"/>
<rect x="170" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="240" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. バックアップ</text>
<path d="M315 75H325" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-rollback)"/>
<rect x="330" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="400" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. 一つだけ変更</text>
<path d="M475 75H485" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-rollback)"/>
<rect x="490" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="560" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 動作確認</text>
<path d="M635 75H645" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-rollback)"/>
<rect x="650" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="720" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 戻す・確定</text>
</svg>
<figcaption>変更の前に記録とバックアップを残し、一度に一つの変更だけを試して、問題があれば直前の状態に戻します。</figcaption>
</figure>

## 変更する前に「元の状態」を記録する

管理画面にログインしたら、SSID、暗号化方式とパスワード、DHCP、固定IP、ポート開放、リモート管理など、これから触る画面をスクリーンショットで残します。値は「項目名・元の値・変えた日付・理由」でメモすると、戻すときに探す手間が減ります。画面の名称は機種ごとに違うため、説明書の用語とあわせて控えます。見直す優先順位は[ルーターの設定を見直す記事](/sns-affiliate-loop/2026/12/15/router-settings-review/)が参考になります。Appleのサポートページも、設定を変える前に既存の設定をバックアップし、必要なら復元できるようにすることを勧めています。

## 設定ファイルを書き出して別の場所に置く

管理画面に「バックアップ」「設定の保存」「エクスポート」があれば、現在の設定をファイルに書き出します。名称は機種で異なるので、説明書で確認します。ファイルにはWi-Fiや管理画面のパスワードが含まれることが多いため、共有フォルダに置かず、暗号化した場所かパスワード管理アプリで保管します。ファイル名に日付とファームウェアの版を入れて世代を区別します。復元は同じ機種・系統のファームウェアでないと受け付けない場合があるため、更新の前後で分けて保存します。確認項目はルーター設定のバックアップ前チェックリストにまとまっています。書き出せない項目は、注意書きを読んでメモで補います。

## 変更は一度に一つ、戻しやすい順で

複数の項目を同時に変えると、つながらなくなったときに原因が分かりません。変更は一度に一つだけ行い、そのたびに接続を確認します。自分が切られにくい有線LANのPCから作業します。順番は影響の小さい項目からで、DNSやポート開放から始め、SSIDや暗号化方式は最後にします。これらを変えると端末の接続が切れ、戻すにも端末を触る必要が出るためです。

| 変更する項目 | 起きやすい影響 | 戻す準備 |
| --- | --- | --- |
| DNS・ポート開放 | 特定のサイトやアプリだけつながらない | 元の値をメモ |
| 管理画面のパスワード | ログインできなくなる | 新しい値をすぐ保管 |
| SSID・暗号化方式 | 全端末が切断される | 有線PCと元の値を手元に |
| ファームウェア更新 | 設定の初期化・再起動 | 更新前のファイルを保存 |

## つながらなくなったときの戻し方

まず、有線LANで管理画面に入れるかを試します。入れれば、書き出した設定ファイルを復元するか、記録した元の値に戻します。入れない場合は、ルーターの電源を入れ直し、それでもだめなら説明書の手順で初期化し、メモを見ながら再設定します。初期化すると設定は消えるので、バックアップファイルとメモが最後の戻し先です。端末側は、Appleの案内にあるように、以前のネットワークを削除してから接続し直すと新しい設定が反映されます。「確認が取れなければ元に戻す」考え方は、ネットワーク機器の設定プロトコル（NETCONF）でも、候補の設定・確定・失敗時のロールバックとして定義されています（RFC 6241）。Wi-Fi側の設定を変えた場合は[Wi-Fiの設定を見直す記事](/sns-affiliate-loop/2026/12/15/wifi-settings-review/)も参考にしてください。

## 戻せたかを確認する

1. 管理画面にログインでき、パスワードが想定どおりか
2. PCとスマートフォンがWi-Fiにつながるか
3. Web会議と動画が使えるか
4. 戻したかった項目（ポート開放など）が元の値か
5. ファームウェアの版が変わっていないか

つながらない端末が残る場合は、電源を入れ直すだけでなく、ネットワークを忘れて再参加させます。総務省の家庭向けガイドラインも、設定の定期的な確認を挙げています。戻したあとも記録を更新します。

## まとめ

- 変更の前に、画面の記録と設定ファイルの両方を残す
- 設定ファイルは暗号化した別の場所へ、日付と版つきで保存する
- 変更は一度に一つ、影響の小さい項目から進める
- つながらないときは有線で入り直し、復元か初期化と再設定に備える
- 戻したあとも接続と設定を確認し、記録を更新する

## あわせて読みたい

- [Wi-Fi設定を変える前に、元に戻せる控えは取れている？](/sns-affiliate-loop/2026/12/15/wifi-rollback/)
- [有線LAN設定、元に戻せないと困る3つの控え](/sns-affiliate-loop/2026/12/15/wired-lan-rollback/)
- [ルーター設定の見直し、残す設定と消す設定を分ける理由](/sns-affiliate-loop/2026/12/15/router-settings-review/)

## 参考資料

- Apple Support「Recommended settings for Wi-Fi routers and access points」: [ページ](https://support.apple.com/en-us/102766) (確認日: 2026-12-15)
- 総務省「無線LAN（Wi-Fi）の安全な利用（セキュリティ確保）について」: [ページ](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (確認日: 2026-12-15)
- IETF RFC 6241「Network Configuration Protocol (NETCONF)」: [ページ](https://www.rfc-editor.org/rfc/rfc6241) (確認日: 2026-12-15)

---
layout: post
title: "有線LAN設定、元に戻せないと困る3つの控え"
description: "有線LANの設定を変える前に控えておく項目と、DHCP・メトリック・MTUなどを元の値に戻すときの注意点と順序を整理します。"
category: network
translation_key: wired-lan-rollback
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52105.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=LAN%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

有線LANの設定は、一度変えると「前はどうだったか」を思い出せなくなりがちです。特にPC側のアダプター設定は、DHCPの有効・無効、固定IP、メトリック、省電力など、画面の奥に散らばっています。在宅ワーク中に接続が怪しくなって戻したくても、元の値が分からなければ戻せません。ここでは、有線LANの設定を変える前に控えておく項目と、切り戻しの順序を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="有線LANの切り戻しは、控える、一つ変更、確認、戻す、記録の順に進める">
<defs><marker id="arr-wired-lan-rollback" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="78" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 控える</text>
<path d="M153 75H183" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-rollback)"/>
<rect x="188" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="258" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 一つ変更</text>
<path d="M333 75H363" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-rollback)"/>
<rect x="368" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="438" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 確認</text>
<path d="M513 75H543" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-rollback)"/>
<rect x="548" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="618" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 戻す</text>
<path d="M693 75H723" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-rollback)"/>
<rect x="728" y="45" width="64" height="60" rx="10" fill="#312e81"/>
<text x="760" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. 記録</text>
</svg>
<figcaption>変更も切り戻しも一度に一つ。控えた値と結果を残すところまでを1回の作業とします。</figcaption>
</figure>

## 戻す対象を3つに分ける

有線LANの「設定」は、戻す場所が3つに分かれます。PCのアダプター設定（IPの取得方法、メトリック、MTU、省電力）、アダプターのドライバー、ルーター側のLAN設定です。どこを変えたかを意識しないと、PCだけ戻しても直らないことがあります。ルーター側の切り戻しは[ルーターの設定を元に戻す記事](/sns-affiliate-loop/2026/12/15/router-rollback/)で扱っています。

## 変更前に控える項目

PowerShellを使うと、画面のスクリーンショットより値を写し間違えにくくなります。まずは今の状態をそのまま残します。

| 項目 | 控えるコマンド例 | 戻すときの注意 |
| --- | --- | --- |
| アダプター名・状態・リンク速度 | `Get-NetAdapter` | 状態がUpか、速度が落ちていないかを比べる |
| IPアドレス・DNS・DHCP状態 | `Get-NetIPConfiguration -Detailed` | 固定か自動かを見分ける |
| DHCP・メトリック・MTU | `Get-NetIPInterface` | メトリックが自動計算かどうかも控える |

Microsoftのドキュメントでも、Get-NetAdapterはアダプターの基本プロパティ、Get-NetIPConfigurationの`-Detailed`はDHCPの状態を含む詳細、Get-NetIPInterfaceはDHCPやメトリックを含むインターフェースの設定を取得すると説明されています。出力はテキストファイルに保存し、「変更した日付・理由・元の値」を添えておきます。

## 戻すときの注意点

値を戻すのは`Set-NetIPInterface`でもできますが、いくつか落とし穴があります。第一に、パラメーターを指定せずに実行すると、コンピューター上のすべてのIPインターフェースのプロパティを設定してしまうと公式ドキュメントに明記されています。対象は`-InterfaceIndex`や`-InterfaceAlias`で必ず絞り込みます。

第二に、メトリックを固定すると、自動計算（AutomaticMetric）が自動的に無効になります。元が自動だった場合は、数値を元に戻すだけでなく`-AutomaticMetric Enabled`まで戻します。

第三に、DHCPの切り替えは再起動をまたいで保存され、アクティブなポリシーストアにだけ保持されます。戻す場所を間違えないよう、`-Dhcp Enabled`で自動取得に戻したかをGet-NetIPInterfaceで確認します。

実行前には`-WhatIf`を付けると、変更せずに「何が変わるか」だけを確認できます。慌てて実行する前に、この一手間を挟みます。変更項目の整理は[有線LANの設定を見直す記事](/sns-affiliate-loop/2026/12/15/wired-lan-settings-review/)も参考になります。

## 切り戻しの順序

戻すときは、影響の小さいものから一つずつ進めます。変更した値の一覧と現状を照らし合わせ、`-WhatIf`で確認し、一つだけ適用します。そのつどGet-NetIPConfigurationとGet-NetIPInterfaceで結果を見て、改善しなければ次の項目へ移ります。ドライバーを更新した場合は、設定より先にデバイスマネージャーでバージョンを控え、戻せるかどうかを確認します。

## 戻したあとに確認すること

接続が戻ったら、IPアドレスが取得できているか、DNSが引けるか、リンク速度が元通りかを確認し、記録を更新します。「戻した日付・戻した値・結果」を残しておけば、次に同じ症状が出たときに同じ回り道をしなくて済みます。ケーブルやポートが原因の場合は、[リンクランプの切り分け記事](/sns-affiliate-loop/2026/12/15/lan-cable-link-light/)も参考になります。

## まとめ

- 有線LANは「PCの設定・ドライバー・ルーター」の3層に分けて戻す
- 変更前にGet-NetAdapter、Get-NetIPConfiguration -Detailed、Get-NetIPInterfaceで控える
- Set-NetIPInterfaceは対象を絞り、-WhatIfで確認してから実行する
- メトリックを戻すときはAutomaticMetricの状態も戻す
- 戻した値と結果を記録し、次の切り分けに使う

## あわせて読みたい

- [Wi-Fi設定を変える前に、元に戻せる控えは取れている？](/sns-affiliate-loop/2026/12/15/wifi-rollback/)
- [ルーター設定を変える前に、元に戻せる記録を残す](/sns-affiliate-loop/2026/12/15/router-rollback/)
- [有線LANが遅いとき、リンク速度と省電力のどちらを見る？](/sns-affiliate-loop/2026/12/15/wired-lan-settings-review/)

## 参考資料

- Microsoft Learn「Get-NetAdapter」: [ページ](https://learn.microsoft.com/en-us/powershell/module/netadapter/get-netadapter) (確認日: 2026-12-15)
- Microsoft Learn「Get-NetIPConfiguration」: [ページ](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-netipconfiguration) (確認日: 2026-12-15)
- Microsoft Learn「Get-NetIPInterface」: [ページ](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-netipinterface) (確認日: 2026-12-15)
- Microsoft Learn「Set-NetIPInterface」: [ページ](https://learn.microsoft.com/en-us/powershell/module/nettcpip/set-netipinterface) (確認日: 2026-12-15)

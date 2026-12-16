---
layout: post
title: "PCの時計がずれたとき — 自動設定とタイムゾーンから順に確認する"
description: "PCの時計がずれたときに、時刻とタイムゾーンの自動設定、今すぐ同期、手動設定との切り替え、再起動後のずれ方の順で確認する手順を整理します。"
category: device
translation_key: pc-time-drift
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54005.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

PCの時計がずれると、会議の予定やファイルの更新時刻、証明書の確認に影響します。大きくずれた場合は設定が手動になっていることが多く、少しずつずれる場合は同期できていない可能性があります。設定から順に確認します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="PCの時計がずれたときは自動設定、タイムゾーン、今すぐ同期、手動設定との切り替えの順に確認する">
<defs><marker id="arr54005" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 自動設定</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54005)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. タイムゾーン</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54005)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 今すぐ同期</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54005)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 手動設定との切り替え</text>
</svg>
<figcaption>自動設定がオンかどうかが、まず見るべき点です。</figcaption>
</figure>

## 時刻とタイムゾーンの自動設定を見る

最初に「設定」→「時刻と言語」→「日時」で、「時刻を自動的に設定する」と「タイムゾーンを自動的に設定する」がオンか見ます。Microsoftのサポートも、これらの設定をオンにすると時刻とタイムゾーンが自動で調整されると説明しています。位置情報を許可していない環境ではタイムゾーンの自動設定が効かない場合があるため、その場合はタイムゾーンを手動で現在の地域に合わせます。

## タイムゾーンが合っているか見る

時刻だけが決まった時間ずれている場合は、タイムゾーンの選択ミスを疑います。日本で使っているのに別の地域のタイムゾーンが選ばれていると、表示が大きくずれます。夏時間のある地域のタイムゾーンを選んでいると、時期によって差が出ることもあります。Microsoftは夏時間の設定についても案内しており、自動調整の扱いはタイムゾーンによって変わります。覚えがない場合は、いったん自動設定をオンにして表示を見直します。

## 今すぐ同期を試す

自動設定がオンでもずれが残る場合は、「今すぐ同期する」で時刻サーバーと合わせ直します。同期に失敗する場合は、ネットワークにつながっているか、社内ネットワークの制限がないかを見ます。自宅の回線なら再起動や回線の再接続で直ることがあります。同期時刻の表示も確認し、直近で同期できているかを見ます。

## 手動設定と再起動後のずれ方を見る

自動設定を一度オフにして正しい時刻を手入力し、その後にオンへ戻すと、設定がリフレッシュされることがあります。電源を切るたびに大きくずれる場合は、設定の問題ではなく本体側で時刻を保持できていない可能性があります。その場合は時刻を合わせ直しても繰り返すため、メーカーのサポートに「電源オフでどれくらいずれるか」を伝えて相談します。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| ずっと同じだけずれている | タイムゾーン | 自動設定と地域の選択 |
| 少しずつずれていく | 同期 | 今すぐ同期と最終同期時刻 |
| 手入力しても戻る | 自動設定の状態 | オフで合わせ直してからオン |
| 電源オフで大きくずれる | 本体側の保持 | メーカーに症状を伝える |

## まとめ

- 時刻とタイムゾーンの自動設定がオンか確認する
- タイムゾーンの選択と夏時間の扱いを見直す
- 「今すぐ同期する」で合わせ直し、失敗時は回線も見る
- 電源オフで大きくずれる場合は本体側をメーカーに相談する

PCの日常点検は[在宅ワークPCのメンテナンス](/sns-affiliate-loop/2026/12/09/iteration-079-home-office-pc-maintenance/)、電源まわりの不具合は[PCがスリープから復帰しないとき](/sns-affiliate-loop/2026/12/15/pc-sleep-wake-fail/)も参考にしてください。

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft サポート「Set time, date, and time zone settings in Windows」: [ページ](https://support.microsoft.com/en-us/windows/experience/personalization/set-time-date-and-time-zone-settings-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「KB914387: How to configure daylight saving time for Microsoft Windows operating systems」: [ページ](https://support.microsoft.com/en-us/servicing/os/windows-server/2020/08/kb914387-how-to-configure-daylight-saving-time-for-microsoft-windows-operating-systems) (確認日: 2026-12-15)

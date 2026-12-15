---
layout: post
title: "Wi-Fiが時々切れるときの切り分け — 影響範囲から原因を絞る手順"
description: "Wi-Fiが時々切れるときに、1台だけか全部か、電波か回線か、ルーターか端末かを順に切り分ける確認手順を整理します。"
category: device
translation_key: iteration-147-device-wifi-drops
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51003.svg
---

Wi-Fiが時々切れる、会議中だけ途切れる、特定の部屋で遅い。原因はひとつとは限らないため、買い替える前に「どの範囲で起きているか」を狭めます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Wi-Fiが切れるときは症状の記録、影響範囲、電波か回線か、機器の順に切り分ける">
<defs><marker id="arr147" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 症状を記録</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr147)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 影響範囲</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr147)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 電波か回線か</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr147)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 機器を確認</text>
</svg>
</figure>

## 症状を記録する

切り分けは記録から始めます。次の項目をメモすると、サポートへの相談にも使えます。

- 切れた時刻と、続いた時間
- 1台だけか、家のすべての機器か
- 有線LANでも切れるか

切れる直前に何をしたか、他の機器でも同時に切れたかを書いておくと、再現しやすくなります。

## 1台だけか、全部かで分ける

| 症状 | 疑う場所 | 確認のしかた |
| --- | --- | --- |
| ノートPCだけ切れる | 端末の設定・省電力 | 同じ部屋のスマホでも切れるか |
| 全部の機器が切れる | ルーター・回線 | 有線でも切れるか、ランプを見る |
| 特定の部屋だけ切れる | 電波の届き方 | ルーターに近づいて再現するか試す |

1台なら端末、全部ならルーターか回線を先に疑います。部屋差が大きいときは[Wi-Fiの2.4GHzと5GHzを使い分けるチェックリスト](/sns-affiliate-loop/2026/12/13/wifi-24ghz-5ghz-checklist/)も参考になります。

## 電波か、回線かを分ける

1. ルーター本体のランプと管理画面を見る
2. ルーターまでと外部への通信を別々に試す
3. 有線LANで同じ症状が出るか見る
4. 別の機器でも同時に切れるか確認する

有線でも切れるなら回線上流、無線だけなら電波か端末側の可能性が高いです。電子レンジやIH調理器は高周波を利用する設備で、切れる時間と使用が重なるなら、少し離して試すと判断材料になります。

## ルーター側を確認する

- 電源を抜いて数十秒待ち、再起動する
- ファームウェアを最新にする(総務省も更新と定期確認を勧めている)
- ルーターがサポート期限内か確認する
- 床や金属棚、電子レンジの近くを避け、見通しのよい高い場所に置く

型番ごとの情報は、メーカーの[お客様サポート](https://www.buffalo.jp/support/)から探せます。

## 端末側を確認する

- 端末を再起動する
- OSとWi-Fiドライバーを更新する
- 省電力のためにWi-Fiが切れる設定になっていないか確認する

暗号化はWPA2またはWPA3にします。詳しくは[自宅Wi-Fiのセキュリティを設定する記事](/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/)を参照してください。

## それでも直らないとき

1. 有線やモバイル回線に切り替えて作業を止めない
2. 回線事業者の障害情報を見る([光回線を申し込む前に確認する4点](/sns-affiliate-loop/2026/12/09/iteration-068-home-internet-line/))
3. 症状の記録を添えて、サポートに相談する

## まとめ

- 症状は時刻・範囲・有線の有無と記録する
- 1台だけなら端末、全部ならルーターか回線を先に疑う
- 無線だけか、有線でも切れるかで電波と回線を分ける
- ファームウェア・設置場所・省電力設定を順に確認する

## 参考資料

- 総務省「無線LAN（Wi-Fi）の安全な利用（セキュリティ確保）について」: [ページ](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (確認日: 2026-12-15)
- 総務省 電波利用ポータル「高周波利用設備の概要」: [ページ](https://www.tele.soumu.go.jp/j/ele/koshuha/index.htm) (確認日: 2026-12-15)
- バッファロー「お客様サポート」: [ページ](https://www.buffalo.jp/support/) (確認日: 2026-12-15)

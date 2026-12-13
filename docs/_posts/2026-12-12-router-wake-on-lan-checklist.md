---
layout: post
title: Wake-on-LANを使う前の確認チェックリスト
description: Wake-on-LANでPCを遠隔起動する前に、BIOS/UEFIとOS側の設定、MACアドレスの調べ方、ルーターの通過設定、同一ネットワーク内か外部からの起動か、セキュリティと戻し方を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-931.svg
translation_key: router-wake-on-lan-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 料金プランを比較する →
head_cta_variant: variant_c
---




離れた場所からデスクトップPCを起動したい、宅内のNASに外出先から接続したい、という場面で使われるのがWake-on-LAN（WoL）です。WoLは、起動したい機器のMACアドレスを含む「マジックパケット」を送り、機器側が受け取って電源を入れる仕組みです。PC側とネットワーク側の両方で条件がそろう必要があり、片方だけでは動かないことがあります。ルーターの入口は[管理画面の初期設定](/sns-affiliate-loop/2026/12/12/router-admin-settings-checklist/)、IPの固定は[DHCP予約](/sns-affiliate-loop/2026/12/12/router-dhcp-reservation-checklist/)、外部公開の範囲は[自宅ネットワークの安全設定](/sns-affiliate-loop/2026/12/12/home-network-security-checklist/)を先に確認すると判断しやすくなります。

マジックパケットは、`FF`を6バイト並べたあとにMACアドレスを16回繰り返した形で、通常はUDPのポート9（または7）で送ります。送る側は一方的に送るだけで、起動したかは返ってきません。送信と起動は別に確認します。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| PC側の対応 | BIOS/UEFIにWake on LAN相当の項目があるか。有線LANか、WoWLAN対応か |
| MACアドレス | 有線LAN側のMACアドレスを`ipconfig /all`や`getmac /v`で控えたか。有線でつなぐ前提か |
| 起動する状態 | スリープ（S3）、休止、電源オフ（S5）のどれから起動するか。高速スタートアップが有効でないか |
| ルーター側 | 同一ネットワーク内か外部からか。外部ならポート転送（UDP 9など）か内蔵のWoL機能か。IPは固定されているか |
| 起動する範囲 | 家の中の別端末からか、外出先からか、VPN経由か。外部から届く必要が本当にあるか |
| セキュリティと戻し方 | WoLに認証がないことを理解しているか。転送を開けっぱなしにしないか。変更前の設定を記録したか |

## 設定後の確認

PC側は、BIOS/UEFIで該当項目を有効にし、Windowsではデバイスマネージャーでネットワークアダプターのプロパティを開きます。詳細設定の「Wake on Magic Packet」を有効にし、パターン一致による起動は誤起動を避けるためオフにします。電源の管理タブで、スタンバイ解除を許可する項目も確認します。高速スタートアップが有効だと電源オフが休止として扱われ、S5からの起動が効かないことがあるため、一度オフにして試すと切り分けやすくなります。項目名は機種や版で異なるため、読み替えてください。

MACアドレスは有線アダプターのものを控えます。`ipconfig /all`の「物理アドレス」や`getmac /v`で確認でき、ハイフン区切りとコロン区切りの違いに注意し、送信ツールの形式に合わせます。

テストは同一LAN内の別端末から送ります。スリープ、休止、電源オフを別々に試し、起動できる状態を記録します。同一ネットワーク内なら、通常はポート転送なしでブロードキャスト宛てに届きます。

外出先から起動する場合は、ルーターのポート転送でUDP 9をPCの固定IPへ向けます。IPが変わると届かないため、DHCP予約で固定します。ただしWoLに認証はなく、開放すると誰でもマジックパケットを送れます。可能ならVPN経由にし、ルーターにWoL機能があれば転送を開けずに済みます。使わないときは無効に戻します。

戻し方は場所ごとに用意します。BIOS/UEFI、アダプターの詳細設定と電源の管理、高速スタートアップ、ポート転送、DHCP予約の順に元の値を記録しておけば元に戻せます。ポート転送は忘れやすいので、開放した日付と目的をメモします。

## まとめ

- PC側のBIOS/UEFIとアダプター設定、起動する状態を先に整理する
- 有線LANのMACアドレスを正しい表記で控え、同一ネットワーク内で試してから外部からの起動を検討する
- 外部からの起動はVPNやルーター内蔵機能を優先し、転送を開ける場合は固定IPと戻し方を用意する

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)

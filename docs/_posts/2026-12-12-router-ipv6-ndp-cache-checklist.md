---
layout: post
title: "IPv6のNDPキャッシュを確認するチェックリスト"
description: "IPv6の近隣探索（NDP）とキャッシュの役割を整理し、Windows・macOS・Linuxでの表示コマンド、古い項目の見分け方、クリアの影響と戻し方を確認します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1048.svg
translation_key: router-ipv6-ndp-cache-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

IPv6の通信は、宛先のIPv6アドレスから実際のMACアドレスを引く「近隣探索（NDP）」と、その結果を一時的に覚えるキャッシュに支えられています。つながらない、特定の機器だけ届かない、といったときにキャッシュを見ると、原因が端末側かルーター側かの手がかりになります。IPv6設定の全体は[ルーターのIPv6設定を変える前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-settings-checklist/)、ルーター広告の扱いは[IPv6ルーター広告（RA）を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-radvd-checklist/)、不調時の切り分けは[自宅ネットワークの不調時の切り分け前チェックリスト](/sns-affiliate-loop/2026/12/12/home-network-troubleshooting-checklist/)で整理しています。

NDPは、IPv4でいうARPとルーター発見をまとめた仕組みです。ルーター探索（RS/RA）、アドレス解決（NS/NA）、重複アドレス検出、経路のリダイレクトをICMPv6で行います。キャッシュ（近隣テーブル）には、IPv6アドレス、対応するMACアドレス、使っているインターフェース、応答を最後に確認してからの状態が並びます。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| キャッシュの役割 | IPv6アドレスとMACアドレスの対応、インターフェース、状態と残り時間を持つ一時的な表 |
| 表示コマンド | Windowsは netsh interface ipv6 show neighbors、macOSは ndp -an、Linuxは ip -6 neigh show |
| エントリの状態 | REACHABLE・STALE・DELAY・PROBE・INCOMPLETE・FAILED の意味 |
| 古い項目の見分け方 | 状態、MACアドレス、インターフェース、実際に機器がつながっているか |
| クリアの影響 | 再問い合わせによる数秒の遅れ、通信の一時的な途切れ、設定は変わらないこと |
| 戻し方 | 自動で再登録されること、ゲートウェイへのping、Wi-Fi再接続、再起動 |

### 表示コマンド

Windowsは管理者権限で `netsh interface ipv6 show neighbors` を実行し、インターフェースを絞るときは `netsh interface ipv6 show neighbors <番号>` を使います。macOSは `ndp -an` でアドレス、MACアドレス、状態、残り時間を一覧でき、Linuxは `ip -6 neigh show`（`ip -6 neigh` でも可）で見ます。ルーターなら管理画面の「IPv6近隣テーブル」「NDPテーブル」などの項目です。

### 古い項目の見分け方

状態が REACHABLE なら最近応答を確認できた項目、STALE は値は残っているが再確認が必要な項目、DELAY と PROBE は確認中の項目です。INCOMPLETE はアドレスは分かるがMACアドレスが未解決、FAILED は応答が得られなかった状態を表します。残り時間が短い、MACアドレスが機器の表示と違う、使っていないインターフェースに並んでいる、といった場合は古い可能性があります。時間だけで判断せず、機器の電源や接続、ルーター側の一覧と突き合わせます。

### クリアの影響

項目を消しても、IPv6アドレスや設定そのものは変わりません。次に通信するときに再問い合わせが起きるため、数秒の遅れや、通信が一瞬途切れることがあります。機器を交換してMACアドレスが変わった、同じアドレスが別の機器に移った、といったときに古い対応を消すと改善することがあります。逆に、原因がケーブルやWi-Fi、回線にある場合は、消しても症状は変わりません。

## 確認後の対応

1. 確認前に、状態とMACアドレス、インターフェースをスクリーンショットかメモに残す。
2. 消す前に、対象の機器が本当につながっているかをルーターの一覧やランプで確かめる。
3. Windowsは `netsh interface ipv6 delete neighbors <インターフェース番号> <IPv6アドレス>`、Linuxは `ip -6 neigh del <IPv6アドレス> dev <インターフェース>` で個別に消す。全部消すより、怪しい項目から消す。
4. ルーター側でキャッシュをクリアできる機種もあるが、影響が広いので家族の利用時間を避ける。
5. 消したあとは、ゲートウェイへ `ping -6`（Windowsは `ping -6 <アドレス>`、macOS・Linuxは `ping6`）を送り、Wi-Fiのつなぎ直しや再起動で再登録させる。
6. 通信を確認し、改善しなければ設定を変える前に元の状態を記録して切り分けを戻す。

関連する記事として、[IPv6の「Neighbor Unreachable」を調べるときのチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-neighbor-unreachable-checklist/)も合わせて確認できます。

## まとめ

- NDPキャッシュはIPv6アドレスとMACアドレスの対応を状態付きで持つ一時的な表。コマンドと管理画面で確認できる
- 古い項目は残り時間だけでなく、状態（STALE・FAILEDなど）、MACアドレス、接続の実態で見分ける
- クリアは設定を変えず、再問い合わせの分だけ一時的な遅れが出る。個別に消し、pingや再接続で再登録させ、改善しなければ別の原因を調べる

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)

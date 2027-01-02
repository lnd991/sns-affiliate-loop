---
layout: post
title: "ブルースクリーンが出たら、まず何を記録する？"
description: "ブルースクリーン（停止コードエラー）が出たときに、画面の情報・イベントログ・ダンプファイルを残して原因の切り分けに使う手順を整理します。"
category: device
translation_key: iteration-151-device-bsod-record
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51007.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

ブルースクリーンは、Windows が安全に動作を続けられないと判断したときに処理を止める「バグチェック（停止コードエラー）」の画面です。多くは再起動で普段の操作に戻れますが、同じ停止コードで繰り返す場合は、原因を絞るための記録が役立ちます。ここでは、画面が出た直後から残しておきたい情報と、その保管場所・使い方を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="ブルースクリーンが出たら、画面を撮影し、停止コードを控え、ダンプとログを保存してから検索や相談に進む">
<defs><marker id="arr151" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 画面を撮影</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 停止コード</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. ダンプとログ</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 検索・相談</text>
</svg>
<figcaption>再起動する前に画面を撮り、停止コードを控え、ダンプとログを保存してから検索や相談に進みます。</figcaption>
</figure>

## まず画面の情報を控える

停止コードの画面には、下部に `PAGE_FAULT_IN_NONPAGED_AREA` や `MEMORY_MANAGEMENT` のような停止コードと、実行中だったモジュール名が表示されることがあります。画面はスマートフォンで撮影するだけでも十分です。あわせて、発生日時や直前の操作をメモしておくと、後の切り分けに使えます。

- 停止コード（英字のコード名と、`0x...` 形式の番号）
- 表示されていればモジュール名（`〜.sys` など）
- 発生日時と、その直前にした操作（更新、機器の抜き差し、ソフトのインストール）
- 再起動後に同じ症状が続くか、一度で戻ったか

なお、Windows 11 の 24H2 以降では停止時の画面が黒くなるなど、色や表示はバージョンによって異なると Microsoft は説明しています。見た目が違っても、停止コードとして扱いは同じです。

## 自動再起動を止めてダンプを残す

停止後に PC がすぐ再起動すると、画面を確認する間がありません。まず「詳細なシステム設定」を開き、**システムのプロパティ → 詳細設定 → 起動と回復 → 設定** と進み、**デバッグ情報の書き込み** を **自動メモリダンプ** にします。Microsoft の手順では、設定後に再起動して反映させます。

ダンプファイルの保存先は種類によって決まっています。

| ダンプの種類 | 保存先 |
| --- | --- |
| 小メモリダンプ（256KB） | `%SystemRoot%\Minidump` |
| カーネルメモリダンプ | `%SystemRoot%\MEMORY.DMP` |
| 完全メモリダンプ | `%SystemRoot%\MEMORY.DMP` |
| 自動メモリダンプ | `%SystemRoot%\MEMORY.DMP` |

ダンプは原因調査の材料になりますが、容量を使います。ディスクの空きが少ない場合は、先に PCの空き容量の記事 のような整理を済ませておくと安心です。

## イベントログで発生日時を確認する

再起動後は、イベントビューアーの「Windows ログ → システム」を開き、停止が起きた日時の前後に出ている重大なエラーを確認します。Microsoft もトラブルシューティングの最初の手順として、イベントログ上の停止コードの確認を挙げています。画面を撮り損ねた場合でも、ここから停止コードの手がかりが得られることがあります。

## 再発したときに切り分ける順番

記録がそろったら、Microsoft が挙げる基本手順に沿って切り分けます。

1. 直前に追加したハードウェアがあれば外して再起動する
2. 起動できない場合はセーフモードで立ち上げる
3. デバイスマネージャーで「!」の付いた機器を確認し、ドライバーを更新する
4. ディスクの空き容量を確保する（Microsoft は 10〜15% を目安に挙げています）
5. Windows Update を適用する
6. 改善しなければ、システムの復元など回復オプションを使う

Microsoft の分析では、停止エラーの原因はサードパーティ製ドライバーが約 70%、ハードウェアが約 10%、Microsoft のコードが約 5%、残り約 15% はメモリの破損で解析できないものとされています。つまり、記録から必ず原因が特定できるとは限りません。更新の確認は [在宅ワークのPCメンテナンスの記事](/sns-affiliate-loop/2026/12/09/iteration-079-home-office-pc-maintenance/) も参考になります。

## 記録メモのテンプレート

次の項目をメモにまとめておくと、検索やサポートへの相談がスムーズになります。

- 発生日時と、そのときに使っていたソフト
- 停止コードとモジュール名（画面の写真があれば添える）
- 直前の操作（更新、周辺機器の接続、設定変更）
- ダンプファイルの名前と保存先
- 試した対処と、その後の症状

電源の落ち方や再起動のしかたが不自然な場合は、電源や配線の確認も並行して行います。[在宅ワークの電源と配線の記事](/sns-affiliate-loop/2026/12/09/iteration-083-home-office-power/) に確認項目をまとめています。また、作業データを守るために、症状が落ち着いているうちに [バックアップの記事](/sns-affiliate-loop/2026/12/09/iteration-081-home-office-backup/) の手順で退避しておくと安全です。

## まとめ

- 停止コードの画面は、日時・直前の操作とあわせて撮影して控える
- 自動再起動を止め、`MEMORY.DMP` や `Minidump` のダンプを残す
- イベントログと記録メモをそろえてから、ドライバー・ハードウェア・空き容量の順に切り分ける

## あわせて読みたい

- [契約書の間違い、100,000円か110,000円か](/sns-affiliate-loop/2026/12/15/contract-mistake/)
- [読書記録は項目5つに絞る、1冊1枚のメモ術](/sns-affiliate-loop/2026/12/15/reading-record/)
- [動画講座の記録、章ごとに3行でまとめる復習メモ](/sns-affiliate-loop/2026/12/15/video-course-record/)

## 参考資料

- Microsoft サポート「Troubleshooting Windows unexpected restarts and stop code errors」: [ページ](https://support.microsoft.com/windows/resolving-blue-screen-errors-in-windows-60b01860-58f2-be66-7516-5c45a66ae3c6) (確認日: 2026-12-15)
- Microsoft Learn「Stop code error or bug check troubleshooting - Windows Client」: [ページ](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/stop-code-error-troubleshooting) (確認日: 2026-12-15)
- Microsoft Learn「Bug Check Code Reference - Windows drivers」: [ページ](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/bug-check-code-reference2) (確認日: 2026-12-15)

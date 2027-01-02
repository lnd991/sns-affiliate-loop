---
redirect_from:
  - /2026/12/15/usb-memory-before-disposal/
  - /2026/12/09/iteration-103-home-office-drawer-organization/
layout: post
title: "外付けSSDを手放す前のデータ整理 — 移す・確かめる・消すの順に進める"
description: "売却・譲渡・処分のどれでも使えるよう、外付けSSDの中身を棚卸しし、同期やバックアップから切り離し、コピーを検証してから消去する手順を整理します。"
category: device
translation_key: external-ssd-before-disposal
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52024.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E5%A4%96%E4%BB%98%E3%81%91SSD%201TB%20USB-C%20%E9%AB%98%E9%80%9F&tag=loopbg-22"
affiliate_advertiser: "Amazon（外付けSSD 1TB USB-C 高速）"
---

**結論：**データの移し替えは速度が遅いと途中で止めたくなります。
**結論：外付けSSDを手放す順序は「移す・確かめる・消す」です。** SSDは上書き消去の効き方がHDDと違うため、手放し方に合わせて消し方を選ぶ必要があります。

外付けSSDは写真や作業データ、バックアップなど、役割が重なりやすい機器です。売却、譲渡、廃棄、返却と手放し方はさまざまですが、順序は「移す・確かめる・消す」で同じです。残すべきでないものが残っていないことを確かめてから手放します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="外付けSSDを手放す前の確認は棚卸し、切り離し、コピー、検証、消去の順に進める">
<defs><marker id="arr-extssd-disposal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 棚卸し</text>
<path d="M155 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-extssd-disposal)"/>
<rect x="172" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="242" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 切り離し</text>
<path d="M317 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-extssd-disposal)"/>
<rect x="334" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="404" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. コピー</text>
<path d="M479 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-extssd-disposal)"/>
<rect x="496" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="566" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 検証</text>
<path d="M641 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-extssd-disposal)"/>
<rect x="658" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="728" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. 消去</text>
</svg>
<figcaption>消す作業は最後です。移したデータを確かめるまで、元のドライブはそのまま残します。</figcaption>
</figure>

## 手放し方で必要な対策は変わる

自分が保管し続けるのか、他人の手に渡るのかで対策は変わります。ドライブが正常に動けばソフトウェアで消去できますが、認識されない、書き込めない状態では別の手段が必要です。

| 手放し方 | 気をつけること | 最低限の作業 |
| --- | --- | --- |
| 自分で保管 | 中身が不明になる | 目録とラベル |
| 譲渡 | 他人の目に触れる | 移行と初期化 |
| 売却・下取り | 読まれる可能性 | 消去と動作確認 |
| 廃棄・回収 | 故障時は消去不可 | 窓口に相談 |
| レンタル返却 | 契約上の条件 | 消去記録の保存 |

移行先を用意するときは、外付けSSDの導入前確認も参考にしてください。

## まず中身を棚卸しする

中身を一覧にし、一覧は手放すドライブとは別の場所に保存します。ごみ箱（$RECYCLE.BIN）、System Volume Information、macOSの.Trashなど、普段見えない場所も確認します。ごみ箱に入れただけのファイルは残っています。Windowsを使っていたなら、Windows.oldやアプリのキャッシュも見ます。顧客データ、確定申告の書類、パスワードの控えが混ざっていないかも確認します。

## 同期・バックアップから切り離す

クラウド同期やバックアップのアプリは、外付けドライブを同期元や保存先にしていることがあります。消す前に設定から外し、アプリを終了します。動かしたまま消去すると、空になったフォルダの状態がクラウド側に反映されるおそれがあります。バックアップ先を消せば、元データの控えまで失います。

## コピーは検証までで一人前

コピー先は、手放すドライブとは別の物理デバイスにします。

- フォルダ構成を保ったままコピーする
- 長いパス名のファイルはコピーに失敗することがある。エラー表示を閉じずに確認する
- コピー後にファイル数と合計サイズを比べる
- 請求書、写真、動画などをいくつか実際に開く
- 重要なデータは2か所に置く（[在宅ワークのPCバックアップ](/sns-affiliate-loop/2026/12/15/external-hdd-before-disposal/)）

差分があれば、消す前に止めます。

## SSDの消し方

クイックフォーマットは索引を消すだけで、データ領域は残ります。SSDは書き込み位置を分散する仕組みがあるため、上書き系のツールでは全領域に届かないことがあります。NISTのガイドライン（SP 800-88）は、媒体の消去を「ある努力量に対してデータへのアクセスを不可能にすること」と定義し、暗号学的消去やセキュア消去を方式として挙げています。

- 暗号化していた場合: パーティションを削除し、回復キーも破棄する
- 正常に動く場合: メーカーの管理ツールやサポートページの消去機能を、接続先を確認して使う
- Windowsの場合: diskpartで対象ディスクを選び、cleanでパーティションと書式情報を削除してから、新しいパーティションを作ってフォーマットする。管理者権限が必要で、ディスク番号を間違えると別のドライブを消す
- 故障時: メーカーの回収窓口やデータ消去サービスに相談する
- 消した後は再接続し、中身が空であることを確認する

BitLocker To Goは、USBメモリ、SDカード、外付けハードディスクなどのリムーバブルドライブを暗号化できる仕組みで、Microsoftは廃棄・再利用時のデータ保護に役立つと説明しています。

## 手放した後に残す記録

日付、型番・シリアル番号、消去方法、結果の画面を残します。顧客データが入っていた場合は、契約や保管期間の条件を確認し、必要なら報告します。台帳、端末登録、パスワード管理の項目、ケースのラベルも更新します。廃棄の全体像は[在宅ワークの情報の安全な廃棄と共有解除](/sns-affiliate-loop/2026/12/21/used-pc-for-remote-work/)にまとまっています。

## まとめ

- 順序は「移す・確かめる・消す」
- 目録と、隠しフォルダ・ごみ箱の確認から始める
- 同期・バックアップの設定を外してから消去する
- コピーは件数・容量・開けるかで検証し、消去方法は暗号化キーの破棄も含めて選ぶ

あわせて読みたい: [外付けHDDを手放す前のデータ整理 — バックアップを確かめてから消す](/sns-affiliate-loop/2026/12/15/external-hdd-before-disposal/)


## 統合した関連記事の要点

関連する記事の要点をここにまとめました。

### USBメモリを手放す前のデータ整理 — 退避・確認・消去の順に進める

- まず中身を棚卸しする
- 必要なデータを退避し、戻せることを確認する
- 消し方の強さを選ぶ
- Windowsで消去する手順の例

### デスクの引き出し整理 — 使用頻度で決める収納のルール

- 整理の手順
- 引き出しごとの役割
- 収納道具の使い分け
- 維持するためのルール

## 条件に合うものを探す（PR）

<!-- affiliate-cta-20270103 -->
この記事にはアフィリエイト広告を含みます。データの移し替えは速度が遅いと途中で止めたくなります。USB-C接続で高速な外付けSSDに絞ると、退避が確実に終わります。

<a href="https://www.amazon.co.jp/s?k=%E5%A4%96%E4%BB%98%E3%81%91SSD%201TB%20USB-C%20%E9%AB%98%E9%80%9F&tag=loopbg-22" rel="sponsored nofollow noopener" target="_blank" data-affiliate="1" data-ad-name="article-cta-body">高速な外付けSSDを見る →</a>

## あわせて読みたい

- [外付けHDDを手放す前のデータ整理 — バックアップを確かめてから消す](/sns-affiliate-loop/2026/12/15/external-hdd-before-disposal/)

## 参考資料

- NIST「SP 800-88 Rev. 2, Guidelines for Media Sanitization」: [ページ](https://csrc.nist.gov/pubs/sp/800/88/r2/final) (確認日: 2026-12-15)
- Microsoft Learn「diskpart」: [ページ](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/diskpart) (確認日: 2026-12-15)
- Microsoft Learn「BitLocker によるデバイスの暗号化」: [ページ](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/data-protection/bitlocker/) (確認日: 2026-12-15)

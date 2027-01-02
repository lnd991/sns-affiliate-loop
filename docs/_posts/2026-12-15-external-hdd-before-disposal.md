---
redirect_from:
  - /2026/12/25/year-end-pc-backup-storage/
  - /2026/12/09/iteration-081-home-office-backup/
  - /2026/12/17/smartphone-keyboard-accessory-checklist/
layout: post
title: "外付けHDDを手放す前のデータ整理 — バックアップを確かめてから消す"
description: "売却・譲渡・廃棄の前に、外付けHDDの中身を棚卸しし、バックアップや同期から切り離し、退避と健康状態の確認を済ませてから消去する手順を整理します。"
category: device
translation_key: external-hdd-before-disposal
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52205.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E5%A4%96%E4%BB%98%E3%81%91HDD%204TB%20USB3.2%20%E3%83%90%E3%83%83%E3%82%AF%E3%82%A2%E3%83%83%E3%83%97&tag=loopbg-22"
affiliate_advertiser: "Amazon（外付けHDD 4TB USB3.2 バックアップ）"
---

**結論：**手放す前のデータ退避は、容量不足で途中で止まるのが失敗です。
**結論：外付けHDDを手放す順序は「棚卸し→切り離し→退避→健康確認→消去か破壊」です。** 先に消すと、唯一の控えを自分で消してしまうことがあります。

外付けHDDは、買い替えや引っ越しのたびに増えていきます。バックアップの保存先や写真の原本など、役割が重なったまま何年も置かれがちです。中身を確かめずに初期化すると、唯一の控えを自分で消してしまうことがあります。HDDは機械式の媒体です。順序は、棚卸し、切り離し、退避、健康確認、消去か破壊です。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="手放す前の確認手順">
<defs><marker id="arrExternalHddBeforeDisposal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 棚卸し</text>
<path d="M155 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrExternalHddBeforeDisposal)"/>
<rect x="172" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="242" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 切り離し</text>
<path d="M317 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrExternalHddBeforeDisposal)"/>
<rect x="334" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="404" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 退避</text>
<path d="M479 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrExternalHddBeforeDisposal)"/>
<rect x="496" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="566" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 健康確認</text>
<path d="M641 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrExternalHddBeforeDisposal)"/>
<rect x="658" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="728" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. 消去か破壊</text>
</svg>
<figcaption>消す作業は最後です。</figcaption>
</figure>

## 外付けHDDには「唯一の控え」が残りやすい

バックアップの保存先や古いPCのデータの置き場だったHDDには、家族の写真、確定申告の書類、仕事の納品物、NASから抜いた円盤が混ざっていることもあります。中身を一覧にし、一覧は手放すドライブとは別の場所に保存します。隠しファイルを表示し、ごみ箱や複数のパーティションも確認します。

## バックアップ・同期・NASから切り離す

バックアップアプリや同期、NASのジョブが、そのドライブを保存先にしていることがあります。消す前に設定を外し、アプリを終了します。動かしたまま消すと、空の状態が同期先に反映されるおそれがあります。暗号化している場合は、回復キーを先に確認します。BitLocker To Goは、USBメモリや外付けハードディスクなどのリムーバブルドライブを暗号化できる仕組みです（Microsoft）。

## 退避は「開けるか」まで確認する

残すデータは、手放すドライブとは別の物理ドライブにコピーします。コピー後にファイル数と合計サイズを比べ、代表的なファイルをいくつか実際に開きます。長いパス名のファイルは失敗することがあるため、エラー表示を確認します。重要なデータは2か所に置きます（[在宅ワークのPCバックアップと復旧](/sns-affiliate-loop/2026/12/15/external-hdd-before-disposal/)）。ここまで終わるまで、元のドライブは消しません。

## 消せる状態かどうかを先に判断する

異音がする、認識しない、書き込めない場合は、ソフトウェアでの消去はあきらめます。電源を入れ続けず、メーカーの回収窓口やデータ消去サービスに相談します。正常に動く場合も、読み書きできない領域には上書きが届かない可能性があります。SMARTの数値はツールで解釈が異なるため、数値だけで安全と断定しません。

## 消し方を目的から選ぶ

「削除」と「消去」は別物です。

| 方法 | 何が起きるか | 向く場面 |
| --- | --- | --- |
| 削除・クイックフォーマット | 管理情報が消える。中身の上書きはしない | 自分で使い続ける前の整理 |
| 上書き | 全セクターを0で埋め、必要なら繰り返す | 譲渡・売却・廃棄の前 |
| 暗号化してキーを破棄 | 中身を読めなくする | 消去時間を短くしたいとき |
| 物理破壊・回収 | 円盤そのものを壊す | 故障時、完全性を優先するとき |
| 業者への委託 | 消去証明書が残る | 業務データ、台数が多いとき |

Microsoftのドキュメントでは、format の /Q はファイルテーブルとルートディレクトリを削除するだけで、/P は全セクターを0で埋めたうえで指定回数だけ乱数で上書きします。/Q を付けると /P は無視されます。diskpart の clean は、選択したディスクからパーティションや書式情報をすべて削除します。NISTは媒体サニタイズを、想定される努力の水準で対象データにアクセスできなくする処理と位置づけています。

## Windowsで上書きする手順の例

管理者権限のコマンドプロンプトで、ドライブ文字と容量を確認します。

```
format X: /P:1
```

X は手放すHDDのドライブ文字です。容量が大きいと何時間もかかるため、スリープ設定を確認し、途中で抜かないようにします。diskpart を使う場合は、list disk で容量を確かめ、select disk で対象を選んでから clean を実行します。番号を間違えると別のディスクを消します。作業後は日付、型番、方法、結果の画面を記録し、ケースのラベルも更新します。自治体の回収区分は居住地の案内を確認してください。

## まとめ

- 手放す前に「棚卸し → 切り離し → 退避 → 健康確認 → 消去」の順で進める
- バックアップの保存先だったHDDは、切り離してから消す
- 異音や認識不良があるときは消去せず、回収や専門窓口に相談する

あわせて読みたい: [外付けSSDを手放す前のデータ整理](/sns-affiliate-loop/2026/12/15/external-ssd-before-disposal/)、[在宅ワークの情報の安全な廃棄と共有解除](/sns-affiliate-loop/2026/12/21/used-pc-for-remote-work/)


## 統合した関連記事の要点

関連する記事の要点をここにまとめました。

### 年末にPCのバックアップとストレージを整理する — 休暇明けの故障に備える

- バックアップ状況を確認する
- ストレージの空き容量を確保する
- 作業フォルダの棚卸し
- バックアップ復元の簡易確認

### 在宅ワークのPCバックアップと復旧 — データを守り、急なトラブルに備える

- バックアップの種類と目的
- 設定の手順
- トラブル時の復旧手順

### スマホ＋外付けキーボードの作業環境 — 購入前の確認事項

- 接続方式の選び方
- 購入前の確認事項
- 向いている人
- 導入後の確認

## 条件に合うものを探す（PR）

<!-- affiliate-cta-20270103 -->
この記事にはアフィリエイト広告を含みます。手放す前のデータ退避は、容量不足で途中で止まるのが失敗です。退避先として容量に余裕のある外付けHDDを確認しておきましょう。

<a href="https://www.amazon.co.jp/s?k=%E5%A4%96%E4%BB%98%E3%81%91HDD%204TB%20USB3.2%20%E3%83%90%E3%83%83%E3%82%AF%E3%82%A2%E3%83%83%E3%83%97&tag=loopbg-22" rel="sponsored nofollow noopener" target="_blank" data-affiliate="1" data-ad-name="article-cta-body">大容量の外付けHDDを見る →</a>

## あわせて読みたい

- [外付けSSDを手放す前のデータ整理 — 移す・確かめる・消すの順に進める](/sns-affiliate-loop/2026/12/15/external-ssd-before-disposal/)

## 参考資料

- NIST「SP 800-88 Rev. 2 Guidelines for Media Sanitization」: [ページ](https://csrc.nist.gov/pubs/sp/800/88/r2/final) (確認日: 2026-12-15)
- Microsoft Learn「format」: [ページ](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/format) (確認日: 2026-12-15)
- Microsoft Learn「diskpart」: [ページ](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/diskpart) (確認日: 2026-12-15)
- Microsoft Learn「BitLocker によるデバイスの暗号化」: [ページ](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/data-protection/bitlocker/) (確認日: 2026-12-15)

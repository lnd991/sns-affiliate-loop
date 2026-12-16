---
layout: post
title: "USBメモリを手放す前のデータ整理 — 退避・確認・消去の順に進める"
description: "USBメモリを処分・譲渡する前に、中身の棚卸し、必要データの退避と復元確認、消去方法の選び方を順に整理します。"
category: device
translation_key: usb-memory-before-disposal
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56006.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB%E3%83%A1%E3%83%A2%E3%83%AA&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

USBメモリは小さく、引き出しの奥に何本もたまりがちです。仕事のPDFや請求書、パスワードの控えなど、中身を覚えていないまま手放すと、あとで困るのは自分です。どの場合も「中身を知る → 残すものを取り出す → 消す」の順で進めます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="USBメモリを手放す前は中身の棚卸し、必要分の退避、戻せるか確認、消去の順に進める">
<defs><marker id="arrUsbMemoryBeforeDisposal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 中身の棚卸し</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrUsbMemoryBeforeDisposal)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 必要分を退避</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrUsbMemoryBeforeDisposal)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 戻せるか確認</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrUsbMemoryBeforeDisposal)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 消去して手放す</text>
</svg>
<figcaption>手放す前に「見る・残す・確かめる・消す」の4段階で整理します。</figcaption>
</figure>

## まず中身を棚卸しする

エクスプローラーでUSBメモリを開き、フォルダ構成と更新日時を見ます。隠しファイルも表示すると見落としが減ります。ファイル名だけで判断せず、古い版や同名で拡張子違いのファイル、バックアップのZIPも確認します。出所の分からない .exe は開かず、セキュリティソフトで確認します。

## 必要なデータを退避し、戻せることを確認する

残すデータは、PCの作業フォルダとバックアップ先の2か所にコピーします。コピー後にファイル数と合計サイズを比べ、代表的なファイルを開いて読めることを確認します。失敗しやすいのは、フォルダの一部だけを移した、ZIPのパスワードを控えていない、拡張子の表示がオフで種類を見誤った、といった場合です。PC側のバックアップの考え方は[在宅ワークのPCバックアップと復旧](/sns-affiliate-loop/2026/12/09/iteration-081-home-office-backup/)で整理しています。

## 消し方の強さを選ぶ

「削除」と「消去」は別物です。手放す目的に合わせて、次の表から選びます。

| 方法 | 何が起きるか | 向く場面 |
| --- | --- | --- |
| 削除 | 一覧から見えなくなる | 一時的な整理。手放す前の最終手段にはしない |
| クイックフォーマット | ファイルの管理情報を消す。中身の上書きはしない | 中身が残ってもよい再利用 |
| 上書きフォーマット | セクターを0で埋め、必要なら繰り返し上書きする | 譲渡・売却・廃棄の前 |
| 暗号化 | 中身を読みにくくする | ふだんの保護。消去の代わりにはならない |
| 物理破壊 | 媒体そのものを壊す | 故障して消去できない場合 |

NISTは媒体サニタイズを、想定される努力の水準で対象データにアクセスできなくする処理と位置づけています。Microsoftのドキュメントでは、/Q はファイルテーブルとルートディレクトリを削除するだけで、上書きは /P で行います。手放す前は上書きか物理破壊を検討します。USBメモリはWindowsの「デバイス暗号化」の対象外なので、暗号化するならBitLocker To Goを使いますが、暗号化は消去の代わりにはなりません。

## Windowsで消去する手順の例

管理者権限のコマンドプロンプトを使います。まずエクスプローラーでドライブ文字と容量を確認し、USBメモリ以外のドライブを消さないようにします。見えない場合は[USB機器が認識しないときの切り分け](/sns-affiliate-loop/2026/12/15/usb-device-not-recognized/)を先に確認します。

```
format X: /P:1
```

X はUSBメモリのドライブ文字です。/P は全セクターを0で埋めたうえで、指定回数だけ別の乱数で上書きします。Microsoftのドキュメントでは、/Q（クイック）を付けると /P は無視されます。diskpart の clean は、選択したディスクのパーティションやフォーマットをすべて削除します。list disk で容量を確かめ、select disk で対象を選んでから実行してください。作業後は抜き差しし直し、空になったことを確認します。

読み書きできないほど故障している場合は、消去よりも物理破壊や回収を検討し、けがをしない方法を選びます。自治体の回収区分は地域で異なるため、居住地の案内を確認してください。会社の機器や業務データは、自分で処分せず会社の手順に従います。

## 手放す前のチェックリスト

- 中身を一覧し、隠しファイルも確認した
- 必要データを2か所に退避し、開いて読めることを確認した
- パスワード付きファイルはパスワードも管理した
- クイックフォーマットだけで終わらせていない
- ドライブ文字を確認してから消去した
- 会社の機器・データは会社の手順に従う

## まとめ

- 手放す前は「棚卸し → 退避 → 復元確認 → 消去」の順で進める
- クイックフォーマットは中身を上書きしない。消去は /P 指定か物理破壊で
- 消せない場合や会社の機器は、回収や会社の手順に従う

あわせて読みたい: [外付けSSDを手放す前のデータ整理 — 移す・確かめる・消すの順に進める](/sns-affiliate-loop/2026/12/15/external-ssd-before-disposal/), [ノートPCを手放す前のデータ整理 — 退避・サインアウト・消去の順に進める](/sns-affiliate-loop/2026/12/15/laptop-before-disposal/)

この記事にはアフィリエイト広告を含みます。

## 参考資料

- NIST「SP 800-88 Rev. 2 Guidelines for Media Sanitization」: [ページ](https://csrc.nist.gov/pubs/sp/800/88/r2/final) (確認日: 2026-12-15)
- Microsoft「diskpart」: [ページ](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/diskpart) (確認日: 2026-12-15)
- Microsoft「format」: [ページ](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/format) (確認日: 2026-12-15)
- Microsoft「BitLocker device encryption」: [ページ](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/) (確認日: 2026-12-15)

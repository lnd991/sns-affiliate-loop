---
layout: post
title: "プリンターの印刷が遅いとき — キュー・接続・設定の順に確認する"
description: "印刷が遅いときに、印刷ジョブのキュー、プリンターの接続と状態、印刷設定、アプリ側の要因の順で切り分ける手順を、Microsoftの公式サポートページに基づいて整理します。"
category: device
translation_key: printer-printing-slow
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54023.svg
affiliate: true
affiliate_link: "https://yahoo.jp/PXTYqV"
affiliate_advertiser: "Yahoo!ショッピング"
---

印刷ボタンを押しても出てくるまでに時間がかかる場合、プリンター本体の調子だけでなく、印刷ジョブの滞留や接続、設定、アプリ側の要因が重なっていることがあります。いきなり部品や本体を疑わず、待ち時間の発生場所を順に切り分けます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="印刷が遅いときはキュー、接続と状態、印刷設定、アプリ側の順に確認する">
<defs><marker id="arr54023" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. キュー確認</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54023)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 接続・状態</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54023)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 印刷設定</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54023)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. アプリ側</text>
</svg>
<figcaption>どこで待っているかを見分けると、直す場所が絞りやすくなります。</figcaption>
</figure>

## 印刷ジョブのキューに溜まっていないかを見る

最初に、印刷のキューへ進み、前のジョブが残っていないか、今のジョブが止まっていないかを見ます。Microsoftサポートには、印刷ジョブがキューで止まる場合の対処ページや、印刷が遅い場合のトラブルシューティングがあります。古いジョブが先に残っていると、新しい印刷もその後ろで待つことになります。不要なジョブを取り消す場合は、ほかの共有プリンターのジョブではないかを確認してから操作します。キューを空にしてから1件だけ印刷し直し、待ち時間が変わるかを見ます。

## プリンターの状態と接続を確認する

次に、プリンターの電源、エラー表示、用紙の有無を確認し、オフライン表示になっていないかを見ます。Microsoftサポートの「プリンターの接続と印刷の問題」では、接続状態やプリンターの認識を確認する手順が案内されています。有線ならケーブルの差し込み、無線なら同じネットワークにつながっているかを確認します。直前にケーブルやネットワーク機器を触っていないかも、変化の手がかりになります。プリンター側でエラーが表示されている場合は、その表示を消してから印刷します。

## 印刷設定と用紙の組み合わせを見る

印刷ダイアログで、選ばれているプリンター、部数、カラーか白黒か、用紙サイズが実際の用紙と合っているかを確認します。設定が実態と異なると、印刷そのものは始まっても結果の確認や再印刷に時間がかかることがあります。Microsoftサポートの遅い印刷のページでも、設定の見直しは切り分けの対象に含まれます。まずは通常の文章1枚を既定の設定で印刷し、問題のファイルと比べて条件をそろえます。設定を変えた場合は、元の設定に戻せるよう変更内容を控えておきます。

## アプリ側の要因を切り分ける

同じプリンターで、別のアプリから1枚印刷して比べます。別のアプリでは速く出るのに特定のアプリだけ遅い場合は、そのアプリやファイル側に要因がある可能性が高くなります。Microsoftサポートには、WordやExcelなどアプリごとに印刷の問題を扱うページもあります。ファイルを開き直す、アプリを再起動する、画面表示だけの印刷プレビューから枚数を確認するといった基本操作でも、待機時間が変わることがあります。どのアプリでも同じように遅い場合に限り、プリンター側の要因を強く疑います。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 押してもすぐ反応しない | キュー・アプリ | 滞留ジョブ、アプリの再起動 |
| 1枚目が遅く次は速い | 起動と設定 | 電源状態、既定設定での1枚印刷 |
| 毎ページ同じだけ遅い | 接続・設定 | 接続状態、部数と用紙設定 |
| 特定アプリだけ遅い | アプリ・ファイル | 別アプリで同条件の1枚印刷 |

## まとめ

- まずキューに古いジョブが残っていないかを確認し、1件だけ印刷し直す
- 電源、エラー表示、オフライン状態、接続先を順に確認する
- プリンター選択、部数、カラー、用紙サイズの設定を実態とそろえる
- 別アプリで比べ、アプリ側かプリンター側かを切り分けてから直す

色ずれや画質の確認は[プリンターの色がずれる・色味が合わないときの確認](/sns-affiliate-loop/2026/12/15/printer-color-shift/)、周辺機器全体の見直しは[在宅ワークの周辺機器選び](/sns-affiliate-loop/2026/12/09/iteration-105-home-office-peripherals/)も参考にしてください。

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft サポート「Troubleshoot slow printing issues in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/printer/troubleshoot-slow-printing-issues-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Fix printer connection and printing problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-connection-and-printing-problems-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Fix print job stuck in queue errors in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/printer/fix-print-job-stuck-in-queue-errors-in-windows) (確認日: 2026-12-15)

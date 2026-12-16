---
layout: post
title: "プリンターのWi-Fi接続が切れたとき — 同ネットワークと再接続から確認する"
description: "プリンターのWi-Fi接続が切れたときに、プリンター側の電源とWi-Fi表示、PCと同じネットワークか、本体の再起動、Windowsでプリンターを再追加する順で確認します。"
category: device
translation_key: printer-wifi-disconnect-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-55005.svg
affiliate: true
affiliate_link: "https://yahoo.jp/PXTYqV"
affiliate_advertiser: "Yahoo!ショッピング"
---

昨日まで印刷できていたプリンターが急に見つからなくなると、Wi-Fiの故障ではないかと心配になります。実際には、プリンター側のWi-Fiが切れている、PCと違うネットワークにつながっている、一度再起動すれば戻る、といった理由が多くあります。順に確認します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="プリンターのWi-Fi接続が切れたときは電源とWi-Fi表示、同じネットワーク、本体の再起動、PCで再追加の順に確認する">
<defs><marker id="arr55005" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 電源・Wi-Fi表示</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55005)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 同じSSIDか</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55005)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 本体を再起動</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55005)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. PCで再追加</text>
</svg>
<figcaption>プリンターとPCが同じネットワークにあることが、見つかる条件になります。</figcaption>
</figure>

## プリンターの電源とWi-Fi表示を見る

最初に、プリンターの電源が入っていて、Wi-Fiのランプや表示が有効になっているかを見ます。Microsoftのサポートでは、無線オプションがオンになっているか、プリンターの無線接続テストで確認するよう案内しています。紙詰まりやカバーの開き、インクや用紙の不足といった本体側のエラー表示があると、接続以前に印刷できないため、表示も合わせ見ます。本体の画面にネットワーク名が表示される機種では、その名前も記録しておきます。

## PCと同じネットワークにつながっているか確認する

次に、PCとプリンターが同じネットワークにつながっているかを確認します。Microsoftのサポートでは、アクセスポイントや中継器、複数のルーターでネットワーク名（SSID）が分かれている場合は、PCがプリンターと同じ側につながっている必要があると注意しています。ルーターやSSIDを変更した直後なら、プリンター側の接続設定も古い名前のままになっていることがあります。PC側のWi-Fi名と、プリンター側に表示される名前を比べます。

## プリンターを再起動して接続し直す

本体の電源を一度切って入れ直すと、接続が回復することがあります。Microsoftのサポートでも、プリンターの問題に対する一般的な手順として、電源を切り、プラグを抜いて、再び電源を入れることを挙げています。再起動後、無線接続テストが使える機種では、その結果も確認します。ルーター側を再起動する場合は、プリンター本体を先に再起動してから、ネットワーク側の状態も見直すと、切り分けがしやすくなります。再起動の前後でプリンター側の表示を見比べると、接続が戻ったタイミングが分かり、設定変更が必要かどうかも判断しやすくなります。

## Windowsでプリンターを再追加する

再起動しても見つからない場合は、Windows側でプリンターを削除して再追加します。「設定」→「Bluetoothとデバイス」→「プリンターとスキャナー」で対象を削除し、電源が入ってネットワークにつながっている状態で「デバイスの追加」を選びます。Microsoftのサポートでは、プリンターが見つからない場合の確認手順も案内されています。再追加してもオフラインと表示される場合は、オフライン状態の立て直し手順を確認し、それでも直らなければメーカーのサポートに相談します。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| プリンターが見つからない | Wi-Fi表示・SSID | 電源、無線表示、同じネットワーク名 |
| オフラインと表示される | 接続状態 | 本体の再起動、再追加 |
| 印刷直前にエラーが出る | 本体側の状態 | 紙、カバー、インクの表示 |
| SSIDを変えた後に切れた | 接続設定 | プリンター側の接続先を見直す |

## まとめ

- プリンターの電源とWi-Fi表示、エラー表示を確認する
- PCとプリンターが同じネットワーク（SSID）にあるか比べる
- 本体を再起動し、無線接続テストで状態を見る
- 見つからなければWindowsから削除して再追加する

色ずれが気になる場合は[プリンターの色がずれて見えるときの確認](/sns-affiliate-loop/2026/12/15/printer-color-shift/)、印刷自体が遅い場合は[プリンターの印刷が遅いときの確認](/sns-affiliate-loop/2026/12/15/printer-printing-slow/)も参考にしてください。

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft サポート「Fix printer connection and printing problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-connection-and-printing-problems-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Fix printer not found and printer not recognized errors in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-not-found-and-printer-not-recognized-errors-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Troubleshooting offline printer problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/printer/troubleshooting-offline-printer-problems-in-windows) (確認日: 2026-12-15)

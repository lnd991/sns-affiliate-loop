---
layout: post
title: "有線LAN速度が出ない、ケーブルかポートか設定か"
description: "有線LANなのに速度が出ないときに、測定条件のそろえ方から、リンク速度、ケーブルとポート、PC側の設定、回線側の上限の順に切り分ける手順を整理します。"
category: network
translation_key: wired-lan-slow-speed
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52088.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=LAN%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB%20Cat6A%2010Gbps%E5%AF%BE%E5%BF%9C&tag=loopbg-22"
affiliate_advertiser: "Amazon（LANケーブル・Cat6A）"
---

有線LANは無線より安定しやすい一方で、「ケーブルを挿しているのに遅い」と感じることはあります。インターネット全体が遅いのか、PCとルーターの間だけが遅いのかを分けずに機器を替えると、原因を見失います。まずは測り方をそろえ、リンク速度、ケーブル、PC側の設定、回線側の上限の順に確認します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="有線LANの速度が出ないときは、測り分け、リンク速度、ケーブルとポート、PC設定、回線側の順に確認する">
<defs><marker id="arr-wired-lan-slow-speed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 測り分け</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-slow-speed)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. リンク速度</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-slow-speed)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. ケーブル・ポート</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-slow-speed)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. PC設定</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-slow-speed)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 回線側</text>
</svg>
<figcaption>速い順ではなく、上流と下流のどちらが詰まっているかを絞りながら進めます。</figcaption>
</figure>

## まず「どこが遅いか」を分けて測る

同じ測定サイトを、同じ時間帯・同じ端末で使って比べます。無線より有線が遅いなら、PCとルーターの間か有線側の設定を疑います。有線でも無線でも同じように遅いなら、回線や契約、混雑の影響が候補になります。単位にも注意が必要です。速度テストのMbpsはメガビット毎秒、ダウンロード表示のMB/sはメガバイト毎秒で、両者は8倍違います（TP-Link）。

## リンク速度を確認する

次に見るのが、アダプターのリンク速度です。WindowsならPowerShellの `Get-NetAdapter` で、アダプター名・状態・リンク速度を確認できます。1Gbpsのはずが100Mbpsと表示されていれば、速度テスト以前に、その区間の上限が100Mbpsです。

TP-Linkによれば、有線接続の速度はルーターのLANポート、LANケーブル、パソコンのイーサネットポートの性能に左右されます。ルーターが100MbpsのLANポートなら、リンク速度も100Mbpsです。ルーターの管理画面や本体のLED表示でも、リンク状態を確認できます。

## ケーブルとポートを一つずつ替える

リンク速度が低いときは、設定より先に物理的な接続を疑います。NTT東日本は、100Mbpsを超える通信には次のすべてが必要だと案内しています。ルーター、ハブ、LANケーブル、LANカードの1000BASE-T対応と、カテゴリー5e以上のストレートケーブルです。どれか一つが10BASE-Tや100BASE-TXなら、最大は10Mbpsまたは100Mbpsです。

- コネクタの爪が折れていないか、机の脚などに挟まれていないか
- 壁のコンセント側やハブを経由していないか。一度外して直結して比べる
- ルーターの別のLANポートに挿し替えて比べる
- USB変換アダプターを使っている場合は、型番の仕様が1000BASE-T対応か確認する

1000BASE-Tの1Gbpsは規格上の理論値で、実際の処理速度とは異なります（NTT東日本）。

## PC側の設定を確認する

詳細設定は `Get-NetAdapterAdvancedProperty` で確認できます。速度とデュプレックス、省電力、オフロードなどが対象です（Microsoft Learn）。特別な理由がなければ速度とデュプレックスは「自動（オートネゴシエーション）」のままにします。固定する場合も、両端の機器で同じ設定にそろえます。省電力のためにアダプターを停止する設定が有効だと短い切断が起きることがあるため、切り分け中は一時的に無効にして比べます。

変更は一度に一つだけにして、元の値をメモします。詳しい手順は[有線LANの設定を見直す記事](/sns-affiliate-loop/2026/12/15/wired-lan-settings-review/)にまとめています。ドライバーはPCメーカーやチップメーカーの公式サポートで、型番に合うものを確認します。

## ルーター・ハブ・回線側の上限を見る

PC側に問題がなければ、ルーターや回線側を確認します。ルーターのパッケージにある「1200」などの数字は、ルーターと端末の間の最大リンク速度です。インターネットの速度ではありません（TP-Link）。プロバイダーの機器と自前ルーターが二重になっていないか、ファームウェアが最新かも確認します。ルーター側の整理は[ルーターの速度が出ないときに確認すること](/sns-affiliate-loop/2026/12/15/fiber-line-slow-speed/)が参考になります。

回線はベストエフォート型で、最大1Gbpsは技術規格上の最大値であり、実効速度を示すものではありません（NTT東日本）。曜日や時間帯、通信相手の混雑でも変動するため、一つの測定結果だけで故障と決めつけず、条件を記録してから問い合わせます。

## 比べるときの条件をそろえる

| 見る項目 | そろえること | 判断の例 |
| --- | --- | --- |
| 測定サイト | 同じサイト・同じ計測方法 | サイトを変えると数字が変わる |
| 端末 | 同じPCで有線と無線を比べる | 有線だけ遅いならリンクか設定 |
| 時刻 | 同じ時間帯に測る | 夜だけ遅いなら混雑の可能性 |
| 接続先 | ルーター経由と直結を比べる | 直結で改善するならルーター側 |

測定のチェック項目は速度測定の導入前チェックリストも参考にしてください。

## まとめ

- まず有線と無線、ルーター経由と直結を比べ、どこが遅いかを分ける
- `Get-NetAdapter` でリンク速度を確認する。100Mbpsならその区間が上限
- ケーブルはカテゴリー5e以上、機器はすべて1000BASE-T対応かを確認する
- PC側の設定は一度に一つ変え、元の値と結果を記録する
- 回線はベストエフォート。条件をそろえて測り、日時と数値を残して相談する


## 条件に合うものを探す（PR）

<!-- affiliate-cta-20270102 -->
この記事にはアフィリエイト広告を含みます。有線LANの速度が出ない原因がケーブルのカテゴリ不足なら、設定を触っても直りません。Cat6A対応ケーブルに替えるのが安い失敗回避です。

<a href="https://www.amazon.co.jp/s?k=LAN%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB%20Cat6A%2010Gbps%E5%AF%BE%E5%BF%9C&tag=loopbg-22" rel="sponsored nofollow noopener" target="_blank" data-affiliate="1" data-ad-name="article-cta-body">Cat6A対応ケーブルを見る →</a>

## あわせて読みたい

- [光回線の速度が出ない｜原因の切り分けと対処](/sns-affiliate-loop/2026/12/15/fiber-line-slow-speed/)
- [有線LANが遅いとき、リンク速度と省電力のどちらを見る？](/sns-affiliate-loop/2026/12/15/wired-lan-settings-review/)
- [5GHzのSSIDが見えない、端末が対応していないだけかも？](/sns-affiliate-loop/2026/12/15/wifi-5ghz-invisible/)

## 参考資料

- NTT東日本「通信速度の改善ポイント」: [ページ](https://web113.ntt-east.co.jp/selfcheck/internet/speed.html) (確認日: 2026-12-15)
- TP-Link「ルーターの速度に関して」: [ページ](https://www.tp-link.com/jp/support/faq/690/) (確認日: 2026-12-15)
- Microsoft Learn「Get-NetAdapter」: [ページ](https://learn.microsoft.com/ja-jp/powershell/module/netadapter/get-netadapter) (確認日: 2026-12-15)
- Microsoft Learn「Get-NetAdapterAdvancedProperty」: [ページ](https://learn.microsoft.com/ja-jp/powershell/module/netadapter/get-netadapteradvancedproperty) (確認日: 2026-12-15)

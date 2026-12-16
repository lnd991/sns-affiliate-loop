---
layout: post
title: "有線LANの設定を見直す — リンク速度・IP取得・省電力を順に確認する"
description: "有線LANが遅い・不安定なときに、現状の記録、リンク速度とケーブル、IPアドレスの取得方法、速度・省電力・ドライバー、変更後の確認を順に整理します。"
category: network
translation_key: wired-lan-settings-review
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52083.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=LAN%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

有線LANは「ケーブルを挿せば速くて安定する」と思われがちですが、実際の速度や安定性は、リンク速度、IPアドレスの取得方法、アダプターの省電力設定、ルーター側のポートなど、複数の要素の組み合わせで決まります。遅い・切れると感じたときは、設定を一気に変えず、現状を記録してから一つずつ確認するのが近道です。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="有線LANの見直しは、記録、リンク状態、IP設定、速度とドライバー、確認と戻しの順に進める">
<defs><marker id="arr-wired-lan-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 記録</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-settings-review)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. リンク状態</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-settings-review)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. IP設定</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-settings-review)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 速度とドライバー</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-settings-review)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 確認と戻し</text>
</svg>
<figcaption>一度に変えるのは一つだけ。変更前の値を残しておけば、改善しなかったときに戻せます。</figcaption>
</figure>

## まず現状を記録する

最初に、今の状態をそのまま残します。WindowsならPowerShellで `Get-NetAdapter` を実行すると、アダプター名・状態・リンク速度などの基本情報が確認できます。続けて `Get-NetIPConfiguration -Detailed` を実行すると、IPアドレス、DNSサーバー、DHCPか固定設定かの状態まで表示されます。Microsoftのドキュメントでも、前者はアダプターの基本プロパティ、後者はDHCPの状態を含む詳細なIP設定を取得するコマンドとして説明されています。

画面のスクリーンショットでもかまいません。「いつ・何を変えたか・元の値」をメモしておくと、後から原因を絞り込めます。

## リンクの状態とケーブルを確認する

次に見るのが、アダプターの状態が「Up」になっているか、リンク速度が想定より低くないかです。低い場合は、設定より先に物理的な接続を疑います。ケーブルを別のものに替える、ルーターの別のLANポートに挿す、間にハブがあれば一度外して直結する、といった切り分けを一つずつ行います。

コネクタの爪が折れていないか、ケーブルが机の脚やドアに挟まれて折れていないかも確認します。目に見える異常がなくても、替えると改善することがあるため、予備のケーブルがあると判断が早くなります。

## IPアドレスの取得方法を見直す

IPアドレスが169.254で始まる場合、DHCPからアドレスを取得できず、同じリンク内だけで有効なリンクローカルアドレスが付いている可能性があります。RFC 3927では、169.254/16は同一リンク内の通信に限られ、手動やDHCPサーバーによる設定は推奨されないとされています。この症状の詳しい切り分けは[IPアドレスが取得できないときの切り分け手順](/sns-affiliate-loop/2026/12/15/iteration-162-network-ip-not-assigned/)にまとめています。

通常の家庭内LANでは、PC側はDHCPによる自動取得にしておくのが基本です。固定IPを設定している場合は、同じアドレスを使っている機器がないか、ルーターの配布範囲と重なっていないかを確認します。DHCPはアドレスを一定期間貸し出す仕組みで（RFC 2131）、ルーターの再起動や貸出期間の更新で状態が変わることがあります。

## 速度・省電力・ドライバーを確認する

デバイスマネージャーのネットワークアダプターから、詳細設定と電源管理を確認します。速度とデュプレックスの設定は、特別な理由がなければ自動（オートネゴシエーション）のままにし、固定する場合でも両端の機器で同じ設定に揃えます。

省電力のためにアダプターを停止する設定が有効だと、短い切断が起きることがあります。また、ドライバーはPCメーカーやチップメーカーの公式サポートから、自分の型番に合うものを確認します。変更は一つずつ行い、そのたびに速度テストやWeb会議で変化を見ます。

## ルーター側のポートと設定を確認する

ケーブルは、PCからルーターのLANポートへ、ルーターから壁の回線へはWANポートへ接続します。LANポートが複数ある場合は、差し替えて比べるだけでも見当が付きます。管理画面では、LAN側のDHCP、QoS（優先制御）、省電力（エコ）モードなど、有線接続に影響しそうな項目を確認します。設定全体の点検は[ルーターの設定を見直す記事](/sns-affiliate-loop/2026/12/15/router-settings-review/)、Wi-Fi側は[Wi-Fiの設定を見直す記事](/sns-affiliate-loop/2026/12/15/wifi-settings-review/)が参考になります。

## 変更後は元に戻せるように確認する

変更したら、同じ条件で速度テスト、Web会議、大きなファイルの転送などを試し、結果を記録します。改善しなかった設定は元に戻します。回線事業者側の障害や、回線そのものの混雑が原因の場合は、LANの設定を変えても改善しないため、切り分けた結果を根拠に問い合わせ先を選びます。

## まとめ

- 見直しは「記録 → リンク状態 → IP設定 → 速度とドライバー → 確認」の順で進める
- リンク速度が低いときは、設定より先にケーブルとポートを替えて比べる
- 169.254で始まるアドレスは、DHCPから取得できていない可能性を疑う
- 変更は一度に一つだけにして、元の値と結果を残す

あわせて読みたい: [有線LANの設定を元に戻せるようにする — PC側アダプター設定の控え方と切り戻し](/sns-affiliate-loop/2026/12/15/wired-lan-rollback/)

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft Learn「Get-NetAdapter」: [ページ](https://learn.microsoft.com/ja-jp/powershell/module/netadapter/get-netadapter) (確認日: 2026-12-15)
- Microsoft Learn「Get-NetIPConfiguration」: [ページ](https://learn.microsoft.com/ja-jp/powershell/module/nettcpip/get-netipconfiguration) (確認日: 2026-12-15)
- RFC 3927「Dynamic Configuration of IPv4 Link-Local Addresses」: [ページ](https://www.rfc-editor.org/rfc/rfc3927) (確認日: 2026-12-15)
- RFC 2131「Dynamic Host Configuration Protocol」: [ページ](https://www.rfc-editor.org/rfc/rfc2131) (確認日: 2026-12-15)

---
layout: post
title: "中継機の設定を見直す — 接続状態・SSID・併用の注意を順に確認"
description: "中継機の設定を見直すとき、現状の記録、親機との接続状態、SSIDと暗号化、メッシュとの併用、ファームウェアの順に確認する手順を整理します。"
category: network
translation_key: repeater-settings-review
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52225.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E4%B8%AD%E7%B6%99%E6%A9%9F%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

中継機（リピーター）は、設置したときの設定のまま長く使われがちです。親機の買い替え、引っ越し、セキュリティ設定の変更、接続する端末の増加があると、中継機だけが昔の設定を引きずっていることがあります。ここでは、中継機の設定を見直すときに確認する順番を整理します。画面の項目名や表示される情報は機種によって異なるため、各社のマニュアルを手元に置いて進めてください。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="中継機の設定見直しは記録、接続状態、SSIDと暗号化、併用と更新の順に確認する">
<defs><marker id="arr-repeater-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 記録</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-settings-review)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 接続状態</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-settings-review)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. SSID・暗号化</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-settings-review)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 併用・更新</text>
</svg>
<figcaption>設定を変える前に現状を記録し、置き場所と接続の確認を先に済ませます。</figcaption>
</figure>

## 見直す前に、今の設定を書き出す

管理画面にログインし、中継機のSSID、親機のSSID、接続モード（中継・ブリッジなど）、暗号化方式、パスワード、ファームウェアのバージョンをメモします。項目名は機種ごとに違うので、画面のスクリーンショットや設定ファイルの保存が使えるなら残しておきます。変更後に元へ戻すためだけでなく、どの設定が今も必要なのかを判断するためにも役立ちます。ルーター本体の点検は[ルーターの設定を見直す](/sns-affiliate-loop/2026/12/15/router-settings-review/)と同じ順番で行うと、二重に確認せずに済みます。

## 親機との接続状態を確認する

中継機は、親機と端末の中間地点に置くのが基本です。親機の近くに置くと中継する意味が薄れ、電波の弱い場所に置くと中継機自体の接続が不安定になります。管理画面には親機との電波強度やリンク速度が表示されることが多く、数値が低い場合は置き場所を変えて比べます。どの部屋に電波が届かないのかの切り分けは[Wi-Fiの届かない場所が生まれたときの対策](/sns-affiliate-loop/2026/12/15/wifi-dead-zone/)で扱っています。

## SSIDと暗号化の設定をそろえる

中継機には、親機と同じSSIDを引き継ぐ設定と、中継機独自のSSIDを出す設定があります。端末が自動で切り替わらない、接続先がばらつくといった症状は、SSIDの出し方が原因のことがあります。暗号化はWPA2またはWPA3を選び、パスワードは推測されにくいものにします。総務省の家庭向けガイドラインも、暗号化方式、パスワード、ファームウェアの更新、設定の定期的な確認をポイントとして挙げています。

## メッシュ機能との併用はメーカーの制限事項を見る

メッシュWi-Fiと中継機を混ぜて使うと、つながり方が不安定になることがあります。NECのAterm中継機能の接続確認情報では、メッシュネットワークと、メッシュ機能を使わない中継機の併用は動作保証していないと明記されています。親機と中継機の組み合わせは型番単位で対応が変わるため、各社の接続確認情報を確認してください。メッシュ化を検討しているなら[メッシュWi-Fiの導入前確認](/sns-affiliate-loop/2026/12/11/mesh-wifi-checklist/)も参考になります。

## ファームウェアと制限事項を確認する

更新すると設定が初期化される、一部の機能が変わる、といった注意はメーカーの案内に書かれています。更新前に設定を控え、更新後に接続し直す前提で作業します。Atermの案内では、中継機能を使うときは必ず最新版のファームウェアで使うこと、注記（制限事項）を読むことが求められています。サポート期間が終わった機器は、買い替えも選択肢になります。

## 変更後に確認する項目

| 確認項目 | 見る場所 | 判断の目安 |
| --- | --- | --- |
| 親機との電波強度 | 中継機の管理画面 | 弱い場所に置いていないか |
| 端末の接続先 | 端末のWi-Fi設定 | 意図したSSIDに接続できているか |
| 暗号化方式 | 中継機の設定画面 | WPA2またはWPA3か |
| ファームウェア | 管理画面 | 最新版か |
| 接続台数 | 中継機の管理画面 | 想定外の端末がついていないか |

## まとめ

- 変更前にSSID、接続モード、暗号化、ファームウェアを記録する
- 親機との電波強度を見て、置き場所を先に調整する
- メッシュとの併用は、メーカーの接続確認情報と制限事項で型番ごとに確認する

あわせて読みたい: [メッシュWi-Fi機器の設定を見直す — ノードの配置からローミングまで点検する](/sns-affiliate-loop/2026/12/15/mesh-device-settings-review/)

## 参考資料

- 総務省「無線LAN（Wi-Fi）の安全な利用（セキュリティ確保）について」: [ページ](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (確認日: 2026-12-15)
- NEC Platforms「Atermシリーズ Wi-Fi（無線LAN）中継機能 接続確認情報」: [ページ](https://www.aterm.jp/support/connect/relay/index.html) (確認日: 2026-12-15)
- バッファロー「お客様サポート」: [ページ](https://www.buffalo.jp/support/) (確認日: 2026-12-15)

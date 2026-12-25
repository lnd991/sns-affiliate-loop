---
layout: post
title: "Wi-Fiの速度が出ないときに確認すること — 測定条件から端末・電波・ルーターの順に切り分ける"
description: "Wi-Fiの速度が出ないときに、測定条件をそろえ、有線との比較、電波と接続先、端末側、ルーター設定の順で原因を切り分ける手順を整理します。"
category: network
translation_key: wifi-slow-speed
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52087.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

Wi-Fiが遅いと感じたとき、いきなりルーターを買い替えるのは得策ではありません。速さは回線、ルーター、電波、端末のどこで詰まっているかで変わり、測り方の条件が違うと比較もできません。条件をそろえて測り、有線と比べて遅い場所を絞り、設定を見直します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Wi-Fiの速度が出ないときは測定条件、有線との比較、電波と接続先、端末と設定の順に確認する">
<defs><marker id="arr-wifi-slow-speed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 条件をそろえる</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-slow-speed)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 有線と比較</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-slow-speed)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 電波と接続先</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-slow-speed)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 端末と設定</text>
</svg>
<figcaption>速さを比べるときは条件を固定し、有線との比較で「回線側かWi-Fi側か」を先に分けます。</figcaption>
</figure>

## まず測り方をそろえる

同じ端末、同じ場所、同じ時間帯で測ることが基本です。測定中は大きなダウンロード、クラウド同期、動画の再生を止め、1回の結果で決めずに数回測って幅を見ます。単位にも注意します。速度テストはMbps（メガビット毎秒）、ダウンロード画面はMB/s（メガバイト毎秒）のことが多く、同じ数字でも意味が違います。時間帯で極端に変わる場合は[夜だけWi-Fiが遅く感じるとき](/sns-affiliate-loop/2026/12/15/wifi-slow-at-night/)に切り分け方をまとめています。

## 有線と比べて遅い場所を分ける

次に、同じ端末を可能なら有線LANでつなぎ、同じページや作業で比べます。有線でも遅ければ回線や契約、時間帯の混雑が候補になり、Wi-Fiだけ遅ければ電波か端末側の問題に絞れます。問い合わせ先の判断にも使えます。有線側の上限（LANポートやケーブルの規格）が気になる場合は[ルーターの速度が出ないときに確認すること](/sns-affiliate-loop/2026/12/15/router-slow-speed/)も参考にしてください。

## 電波の届き方と接続先を見る

ルーターとの距離、壁や金属棚などの障害物、周辺の電子機器は電波の質に影響します。Microsoftは、電子レンジや2.4GHzのコードレス電話が干渉や遮断の原因になり得るとし、アクセスポイントに近づくことや障害物をなくすことを勧めています。端末が2.4GHzと5GHzのどちらにつながっているかも確認します。2.4GHzは遠くまで届く代わりに混雑しやすく、5GHzは速い代わりに距離や壁に弱いです。遠い部屋だけ遅いときは、まず近づいて同じ作業を試します。

## 端末側の状態を確認する

同じWi-Fiでも、端末によって結果が違うことがあります。OSとWi-Fiドライバーを更新し、端末を再起動します。バッテリー節約のために通信を抑える設定になっていないかも確認します。Microsoftは、ブラウザーのアドオンや常駐プログラム、ディスク容量の不足も速度に影響すると説明しています。別の端末で速いなら、回線ではなく端末側の状態を疑います。裏で動く同期や更新を止めて比べると、影響していたものが見つかりやすくなります。

## ルーターの設定と置き場所を見直す

最後にルーター側です。ファームウェアを最新にし、サポート期間内の機種かを確認します（総務省の家庭向けガイドも更新と定期確認を挙げています）。TP-Linkは、2.4GHzなら1・6・11チャンネルで幅を20MHz、5GHzなら36〜44チャンネルを試す例を示し、52以上はDFS帯域でレーダー回避のため停波することがあると説明しています。スマートコネクト（バンドステアリング）が原因で5GHzを使える場所でも2.4GHzにつながる場合や、二重ルーターになっている場合もあります。大型家電や窓辺を避けて設置します。変更は一度に一つだけ行い、前の設定を控えてから進めてください。詳しくは[Wi-Fiの設定を見直す順番](/sns-affiliate-loop/2026/12/15/wifi-settings-review/)にまとめています。

## 症状から切り分ける

| 症状 | 疑う場所 | 次にすること |
| --- | --- | --- |
| どの端末も遅い | 回線・時間帯 | 有線で測り、時間帯を変える |
| 特定の端末だけ遅い | 端末の状態 | 更新・再起動・常駐ソフトを見る |
| 遠い部屋だけ遅い | 電波の届き方 | 近づいて試し、帯域を確認する |
| 夜だけ遅い | 混雑・同期 | 使い方と時間帯をそろえて比べる |

## まとめ

- 同じ端末・場所・時間帯で測り、単位と回数をそろえる
- 有線と比べ、回線側かWi-Fi側かを先に分ける
- 距離・障害物・電子機器・接続中の帯域を確認する
- 端末の更新、常駐ソフト、省電力設定も速度に影響する
- ルーターはファームウェア、チャンネル、二重ルーターの順に見て、変更は一つずつ

## 参考資料

- Microsoft サポート「Why is my Internet connection so slow?」: [ページ](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/why-is-my-internet-connection-so-slow) (確認日: 2026-12-15)
- Apple Support「Recommended settings for Wi-Fi routers and access points」: [ページ](https://support.apple.com/en-us/102766) (確認日: 2026-12-15)
- TP-Link「ルーターのWi-Fiが不安定な時はどうすればいいですか？」: [ページ](https://www.tp-link.com/jp/support/faq/722/) (確認日: 2026-12-15)
- 総務省「無線LAN（Wi-Fi）の安全な利用（セキュリティ確保）について」: [ページ](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (確認日: 2026-12-15)

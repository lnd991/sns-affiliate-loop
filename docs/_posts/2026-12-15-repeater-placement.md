---
layout: post
title: "中継機の置き場所を決める — 親機との距離・高さ・障害物を順に確認"
description: "中継機の置き場所を決めるときに、親機との距離、高さと向き、障害物、変更後の比べ方を、メーカーの案内をもとに順番で整理します。"
category: network
translation_key: repeater-placement
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52256.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E4%B8%AD%E7%B6%99%E6%A9%9F&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

中継機（リピーター）は親機の電波を送り直す機器です。置き場所を間違えると効果が出ません。メーカーの案内をもとに、決める順番を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 190" width="100%" role="img" aria-label="中継機は親機と使う部屋の間で、親機の電波が届く範囲に置く">
<defs><marker id="arr-repeater-placement" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<ellipse cx="120" cy="85" rx="230" ry="60" fill="none" stroke="#6366f1" stroke-width="1.5" stroke-dasharray="6 6"/>
<text x="120" y="14" text-anchor="middle" fill="#6366f1" font-size="13">親機の電波が届く範囲</text>
<rect x="35" y="57" width="140" height="56" rx="10" fill="#312e81"/>
<text x="105" y="91" text-anchor="middle" fill="#ffffff" font-size="16">親機</text>
<rect x="330" y="57" width="140" height="56" rx="10" fill="#312e81"/>
<text x="400" y="91" text-anchor="middle" fill="#ffffff" font-size="16">中継機</text>
<rect x="625" y="57" width="140" height="56" rx="10" fill="#312e81"/>
<text x="695" y="91" text-anchor="middle" fill="#ffffff" font-size="16">使う部屋</text>
<path d="M180 85H320" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-placement)"/>
<path d="M475 85H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-placement)"/>
<text x="250" y="168" text-anchor="middle" fill="#4b5563" font-size="13">親機と使う部屋の中間あたり</text>
<text x="545" y="168" text-anchor="middle" fill="#4b5563" font-size="13">近すぎても遠すぎても効果が落ちる</text>
</svg>
<figcaption>中継機は、親機の電波が届く範囲のうち、親機と使う部屋の中間地点に置きます。</figcaption>
</figure>

## 中継機は「親機と使う部屋の間」に置く

TP-Linkは、ルーターと使う端末の中間地点に中継器を置くのがよいと案内しています。ただし親機の電波が届く範囲内である必要があります。親機の隣では意味が薄く、届かない部屋の奥ではつながりません。まず使いたい部屋と親機を決め、その間を探します。候補地では、スマートフォンなどを親機のSSIDにつないでWebページが開けるかも確かめます。開けるなら親機の範囲内です。TP-Linkは、障害物がほとんどなく親機の電波が良好な場合の目安として、アンテナ外付けの中継器で約12m、内蔵なら約10m離れた場所を挙げています。数値は目安として使い、実際のつながり方で判断します。届かない場所の切り分けは[Wi-Fiの届かない場所が生まれたときの対策](/sns-affiliate-loop/2026/12/15/wifi-dead-zone/)で扱っています。

## 高さと向きをそろえる

バッファローは、Wi-Fiの電波はルーターを中心に球状に広がるため、家の中心に置くのがよいと説明しています。中継機も床や隅を避け、見通しの取りやすい高さに置きます。TP-Linkは、親機と同じくらいの高さの棚に置くこと、アンテナを垂直に立てること、正面を親機に向けることを挙げています。棚は金属製を避けます。電波は見通しがよいほど届きやすいので、家具の陰やテレビの裏も避けます。

## 電波を吸うもの・反射するものを避ける

TP-Linkは、鏡や大きな金属、壁、キャビネットを避け、電子レンジ、コードレス電話、冷蔵庫などから離すよう案内しています。水槽のそばも避けます。電子レンジは使用中だけ干渉することがあるため、症状が時間帯で変わる場合は近くの機器を疑います。障害物を避けられない場合は、中継機をAPモードにしてLANケーブルでつなぐ方法もあります（TP-Link）。

## 置き場所を変えたら、同じ条件で比べる

一度に複数の条件を変えると、何が効いたか分かりません。場所、高さ、向きを1つずつ変え、同じ端末・場所・時間帯で比べます。変更前後の場所や数値をメモしておくと、元に戻すときにも困りません。電源タップを使うと調整しやすくなります（TP-Link）。親機と中継機のSSIDを分けると、どちらにつながっているか確認しやすいです（TP-Link）。設定の見直しは[中継機の設定を見直す](/sns-affiliate-loop/2026/12/15/repeater-settings-review/)も参考にしてください。

## それでも改善しない場合

- 中継機の近くでも遅い: 親機から遠い、障害物がある
- 使う部屋で改善しない: 中継機が遠すぎる、向きが違う
- 時々切れる: 電子レンジなどの干渉、低い場所

範囲が広がらない場合は、機器の組み合わせも見直します。TP-Linkは、端末が近くのアクセスポイントへ自動で切り替わるとは限らず、必要ならメッシュ対応機器への交換が必要だと説明しています。メッシュ化するなら[メッシュWi-Fiの導入前確認](/sns-affiliate-loop/2026/12/11/mesh-wifi-checklist/)で台数と置き場所を確認します。

## まとめ

- 親機と使う部屋の間、親機の電波が届く範囲内に置く
- 床や隅を避け、親機と同じ高さで正面を向ける
- 金属・水・電子レンジを避け、条件は1つずつ変えて比べる

この記事にはアフィリエイト広告を含みます。

## 参考資料

- TP-Link「中継器の最適な設置場所の探し方」: [ページ](https://www.tp-link.com/jp/support/faq/3103/) (確認日: 2026-12-15)
- TP-Link「中継器を設置しても思うように範囲を拡張できない場合は」: [ページ](https://www.tp-link.com/jp/support/faq/3052/) (確認日: 2026-12-15)
- バッファロー「Wi-Fiの電波の飛び方」: [ページ](https://www.buffalo.jp/topics/select/detail/wifi-radiowave.html) (確認日: 2026-12-15)

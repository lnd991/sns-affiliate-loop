---
layout: post
title: "MLDv2レポートの送信元アドレス選択を確認するチェックリスト"
description: "MLDv2レポートのIPv6送信元アドレスがリンクローカルでなければならない理由と、RFC 6724の選択規則、複数アドレスがあるときの挙動、SSMへの影響、WiresharkやOSコマンドでの確認方法、設定を戻す手順を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50145-router-ipv6-mld-ssm-address-selection-checklist.svg
translation_key: router-ipv6-mld-ssm-address-selection-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

MLDv2のレポート（ICMPv6タイプ143）には、「送信元アドレス」と呼ばれる値が2か所に現れます。IPv6ヘッダの送信元アドレスは受信端末自身のアドレスで、マルチキャストアドレスレコードの中のSource AddressはSSMで受信したい配信元（S）です。前者がリンクローカルでないとルーターはレポートごと破棄するため、SSMの参加が届かず再生できない、という状態になります。基本用語は[IPv6のMLDを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)、SSMのレコードの読み方は[MLDv2のSSMを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、ルーター間の転送は[IPv6マルチキャストルーティングの確認](/sns-affiliate-loop/2026/12/12/router-ipv6-multicast-routing-checklist/)と合わせて読むと区別しやすくなります。

## 2種類の送信元アドレス

| 場所 | 意味 | 制約 |
| --- | --- | --- |
| IPv6ヘッダの送信元 | レポートを送る受信端末 | 有効なリンクローカル、またはアドレス取得前の `::` |
| レコード内のSource Address | SSMで受信したい配信元S | リンクローカルである必要はない |

SSMが動かないときに「送信元アドレス」だけを見て判断すると、この2つを混同しやすいので、まずどちらの話かを決めます。

## 規格上の要件

RFC 3810は、MLDv2のメッセージをリンクローカルの送信元アドレス、ホップリミット1、ルーターアラート付きで送ることを求めています。レポートの宛先は、MLDv2対応ルーターが待つ `ff02::16` です。レポートについては、送信インターフェースがまだ有効なリンクローカルアドレスを取得していなければ `::` を使えますが、ルーターは `::` のレポートも、リンクローカルでないレポートも黙って破棄します。端末側の受信状態は更新されても、ルーターには参加が伝わりません。リンクローカル取得後は、参加中のグループについてレポートを再生成することが推奨されています。

## RFC 6724との関係

IPv6の送信元アドレスは、原則としてRFC 6724の選択規則で決まります。マルチキャスト宛の候補アドレスは、送信インターフェースと同じリンクに属するインターフェースのアドレスに限られます。`ff02::16` はリンクローカルスコープなので、規則2（適切なスコープを優先）でリンクローカルがグローバルより先に選ばれ、規則5（送信インターフェースを優先）でそのインターフェースのアドレスが残ります。規則7の一時アドレス優先は、通常はグローバルアドレスの話であり、スコープの規則より後なのでレポートの送信元をグローバルに変える理由にはなりません。複数のリンクローカルが残った場合は、規則8の最長プレフィックス一致などで決まり、最後は実装依存です。

つまり、通常のスタックではMLDv2の要件とRFC 6724の既定動作は一致します。意図しないアドレスが選ばれるのは、手動でアドレスを追加した、IPv6を一部無効にした、インターフェースの優先度やプライバシー設定を変えた、独自実装や古い実装を使っている、といった場合です。ポリシーテーブルは同じスコープ内の優先順位には影響し得ますが、スコープの規則を飛び越えてグローバルアドレスを選ばせるものではありません。

## リンクローカルと複数アドレス

リンクローカルは `fe80::/10` で、インターフェースをまたぐと意味が変わるためゾーンIDが必要です。ルーターは、受け取ったレポートの送信元が、その受信インターフェースにつながるリンクのものかを確認できなければ破棄します。

- 複数インターフェースがある場合: 参加はインターフェース単位なので、送信インターフェースのリンクローカルが使われるべきです。別インターフェースの `fe80::` が選ばれると、ルーター側では「別リンクのアドレス」と見え、破棄されます。
- 同じインターフェースに複数のリンクローカルがある場合: どれもそのリンク上の有効なアドレスなら受け付けられます。ただしDAD中のtentativeアドレスは使えず、deprecatedアドレスは避けられます。どれが選ばれるかは実装のタイブレークに依存します。
- グローバルアドレスしかない場合: 有効なリンクローカルがなく、`::` のレポートになってルーターに届きません。
- IPv6を無効にした場合: レポート自体が出ません。

## SSMへの影響

SSMの参加は、レコード内のSとグループGの組で伝わります。ヘッダの送信元はあくまで受信端末で、Sではありません。したがって、ヘッダの送信元がリンクローカルでないためにルーターがレポートを破棄すると、(S,G)の参加が届かず、pingは通るのに映像が流れない、という症状になります。スヌーピングスイッチが送信元を検証する実装なら、同じ理由で参加が見えないこともあります。起動直後やインターフェースの再設定中は、DADが終わるまで一時的に届かないことがあります。また、データ転送時のRPFチェックは配信元Sに対して行われるため、レポートの送信元を直してもRPFの失敗は解消しません。

## 確認方法

変更前に、アドレス一覧、参加グループ、ポリシーテーブル、プライバシー設定、再生できていた状態を記録します。

1. Wiresharkで `icmpv6.type == 143` を追い、IPv6ヘッダの送信元が `fe80::/10` か `::`、ホップリミットが1、宛先が `ff02::16`、ルーターアラートがあるかを確認する
2. レコード種別（INCLUDE/EXCLUDE、Allow/Block）とSource Address一覧を読み、ヘッダの送信元と混同しない
3. 端末で確認する。Windowsは `netsh interface ipv6 show addresses`、`netsh interface ipv6 show joins`、`Get-NetIPAddress -AddressFamily IPv6`、Linuxは `ip -6 addr show dev eth0`、`ip -6 maddr show dev eth0`、`ip -6 route get ff02::16`、`ip addrlabel show` など（表示は環境で異なる）
4. Wiresharkを使えない場合は、`tshark -i eth0 -Y 'icmpv6.type == 143' -V` のように、拡張ヘッダを解釈するツールで送信元とホップリミットを確認する（インターフェース名は環境に合わせる）
5. ルーターで `show ipv6 mld groups`、`show ipv6 mroute` に相当する表示を見て、(S,G)の参加が届いているか確認する（機種により異なる）
6. 実際に再生し、レポートの送信元と再生結果の両方で確認する

## 戻し方

手動アドレス、ポリシーテーブル、プライバシー設定、インターフェースの優先度は、変更前の出力を保存してから一つずつ変えます。戻すときは保存した値に戻し、追加したアドレスを削除、無効にしたIPv6を再有効化し、インターフェースを再接続するか機器を再起動します。その後、レポートの送信元、参加グループ、再生を再確認します。ポリシーテーブルを戻し忘れると、他の通信の送信元選択にも影響が残るため、`netsh interface ipv6 show prefixpolicies` や `ip addrlabel show` で元の行に戻ったことを確認します。

## まとめ

- レポートのヘッダ送信元は受信端末、レコード内のSource AddressはSSMの配信元Sで、別物
- ルーターはリンクローカル以外と `::` のレポートを黙って破棄する
- RFC 6724のスコープ規則と送信インターフェース規則は、通常はMLDv2の要件と一致する
- 複数アドレスでは、別インターフェースのリンクローカルやtentativeアドレスに注意する
- 送信元を直しても、データ経路のRPF問題は別に確認する
- 変更前の値を保存し、一つずつ戻してから再生まで再確認する

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 6724: Default Address Selection for Internet Protocol Version 6 (IPv6)」: [ページ](https://datatracker.ietf.org/doc/rfc6724/) (確認日: 2026-12-13)
- IETF「RFC 4291: IP Version 6 Addressing Architecture」: [ページ](https://datatracker.ietf.org/doc/rfc4291/) (確認日: 2026-12-13)
- IETF「RFC 4862: IPv6 Stateless Address Autoconfiguration」: [ページ](https://datatracker.ietf.org/doc/rfc4862/) (確認日: 2026-12-13)
- IETF「RFC 4941: Privacy Extensions for Stateless Address Autoconfiguration in IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc4941/) (確認日: 2026-12-13)
- IETF「RFC 4607: Source-Specific Multicast for IP」: [ページ](https://datatracker.ietf.org/doc/rfc4607/) (確認日: 2026-12-13)

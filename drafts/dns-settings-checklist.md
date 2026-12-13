# サイトが開かない・遅いときにDNS設定を確認する手順

- 要約: 特定のサイトだけ開かない、Wi-Fiを変えたらつながらない、最初の表示だけ遅い。そんなときはDNSを疑い、現在値の記録、nslookupでの比較、キャッシュの消去、一時的なDNS変更と元に戻す手順を確認します。
- カテゴリ: network

## Article

Webサイトが開かない、または遅いとき、いきなりDNSを変えるのは得策ではありません。DNSはドメイン名をIPアドレスに変換する仕組みです。原因がDNSか、回線か、サイト側かを先に切り分けます。

## DNSを疑う症状の目安

- 1つのサイトだけ開かない: そのサイトの障害やキャッシュの可能性。ほかが開くならサイト側を疑う。
- すべて開かない: 端末のDNS、ルーター、回線のどれか。
- Wi-Fiを変えた直後だけ: 接続先ごとのDNS設定やVPNの影響。
- 最初の表示だけ遅い: 名前解決やキャッシュの可能性。
- 中身が重い: 回線やサーバーも疑う。測り方は[自宅ネットワークの速度測定の導入前チェックリスト](/sns-affiliate-loop/2026/12/12/home-network-speed-test-checklist/)へ。

## 現在のDNS設定を確認する

Windowsはコマンドプロンプトで `ipconfig /all` を実行し、「DNS サーバー」を見ます。設定アプリの「ネットワークとインターネット」> アダプター >「DNS サーバーの割り当て」でも確認でき、PowerShellの `Get-DnsClientServerAddress` でも一覧できます。

macOSは「システム設定」>「ネットワーク」> サービス >「詳細」>「DNS」です。

値はスクリーンショットと一緒にメモします。手動設定、VPN、ブラウザの「安全なDNS」が残っていると上書きされることがあります。

## ルーターとOS、どちらが優先されるか

端末で手動指定したDNSは、通常、ルーターが配るDNSより優先されます。ルーターの設定は全端末に影響し、VPNやブラウザのDoH（DNS over HTTPS）がさらに上書きすることもあります。1か所ずつ変えて記録します。ルーター側は[ルーターのDNS設定を変える前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-dns-settings-checklist/)も参考にしてください。

## nslookupで比較する

`nslookup example.com` で今のDNSに問い合わせ、`nslookup example.com 8.8.8.8` で別のDNSと比べます。

- 両方同じ: DNSが原因とは限らない。
- 今だけ失敗: 今のDNSか経路の問題。
- 両方失敗: ドメインや回線側の可能性。
- 毎回遅い: 名前解決が遅い。

エラー文（timed out、Nonexistent domainなど）は控えておきます。

## 一時的に公開DNSへ変える

切り分けに8.8.8.8や1.1.1.1を試す方法があります。元の値を記録し、1台だけで試します。開くようになったらDNSが原因の可能性が高いですが、使い続ける前に提供元のプライバシー方針と、社内システム・メール・VPNへの影響を確認し、用が済んだら戻します。

## DNSキャッシュを消す

Windowsは `ipconfig /flushdns` で消去し、`ipconfig /displaydns` で確認できます。macOSは設定変更後にネットワークを再接続するか、再起動して確認します。

## 変える前に確認すること

- 何を直したいのか
- 変更前の値と戻し方
- 影響する端末の範囲
- プロバイダの推奨設定
- 社内システム、メール、VPNへの影響

目的がないまま「速くなりそう」で変えると、原因を追えなくなります。

## セキュリティの注意

DoHは問い合わせをHTTPSで暗号化し、傍受を防ぎます。ただしブラウザ独自のDoHが使われると、OSのDNS設定が効いていないように見えます。公開DNSには問い合わせた名前が渡るため、記録の扱いは提供元の説明を読みます。「DNS高速化」ツールを安易に入れないことも大切です。

## サイトやプロバイダ側の障害かもしれない

1つのサイトだけなら、そのサイトの障害情報を見て、テザリングなど別回線で試します。全部開かないならプロバイダの障害情報を見て、ルーターの再起動は一度だけ行います。初期化を繰り返すより、切り分けた結果をメモして問い合わせます。

## まとめ

- 症状からDNSかを切り分ける
- 現在値を記録してから変える
- nslookupで別のDNSと比べる
- 一時変更は元に戻す
- DoHやVPNの上書きに注意する

## 参考資料

- JPNIC「DNSとは」: [ページ](https://www.nic.ad.jp/ja/basics/beginners/dns.html) (確認日: 2026-12-12)
- Apple「Macの「DNS」設定を変更する」: [ページ](https://support.apple.com/ja-jp/guide/mac-help/mh14127/mac) (確認日: 2026-12-12)
- Microsoft「ipconfig」: [ページ](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/ipconfig) (確認日: 2026-12-12)
- Microsoft「nslookup」: [ページ](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/nslookup) (確認日: 2026-12-12)
- Microsoft「Get-DnsClientServerAddress」: [ページ](https://learn.microsoft.com/ja-jp/powershell/module/dnsclient/get-dnsclientserveraddress) (確認日: 2026-12-12)
- Microsoft「Windows Server 2022 で HTTPS (DoH) 経由で DNS クライアントをセキュリティで保護する」: [ページ](https://learn.microsoft.com/ja-jp/windows-server/networking/dns/doh-client-support) (確認日: 2026-12-12)

## Review

- 判定: **PASS**
- 理由: タイトル・要約・カテゴリ(network、editorial.ymlに設定済み)・`## Article`・`## 参考資料`の構成が揃い、出典はすべて`[text](https://...)`形式で確認日も統一されています。ipconfig、nslookup、Get-DnsClientServerAddress、macOSのDNS設定手順、DoHの説明はいずれもJPNIC/Apple/Microsoftの引用ページで確認でき、内部リンク(home-network-speed-test-checklist、router-dns-settings-checklist)も既存ファイルに対応しています。ルーターDNS変更記事とは切り口(端末側の切り分けとコマンド)が異なり重複とは言えず、アフィリエイト・商品ランキング・未確認の体験談・生HTML・TODOはなく、本文の日本語文字数は約1,222字で1,000〜1,800字の範囲内です。
- 修正案: なし

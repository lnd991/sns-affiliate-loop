# MLDv2メッセージのパケット形式を確認するチェックリスト

- 要約: MLDv2のクエリ（ICMPv6タイプ130）とレポート（143）について、各フィールドの意味と長さ、最大応答コード・QRV・QQICの読み方、レコードの構造、Wiresharkでの確認手順、設定を戻すときの注意点を整理します。
- カテゴリ: network

## Article

マルチキャストが届かないとき、MLDv2のメッセージが正しい形で出ているかを先に見ると、ルーターの設定ミスと、端末・スイッチ・オフロード側の問題を切り分けやすくなります。MLDv2はICMPv6のクエリ（タイプ130）とレポート（タイプ143）で構成されます。全体像は[MLDv2のSSMを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、基本の用語は[IPv6のMLDを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)、チェックサムの詳細は[MLDv2メッセージのチェックサムを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checksum-checklist/)と合わせて読むとつながります。

## 共通の前提

- IPv6の次ヘッダーは58（ICMPv6）、ホップリミットは1です。MLDv2はリンクローカルで完結します。
- クエリにはホップバイホップヘッダーのRouter Alertオプションが付きます（RFC 3810 6.2）。
- 送信元は有効なリンクローカルアドレスです。レポートはアドレス取得前なら`::`も許されますが、ルーターは`::`のレポートを破棄します（RFC 3810 5.2.13）。
- 宛先は、一般クエリが`ff02::1`、レポートが`ff02::16`です。特定グループのクエリはそのグループ宛てになります（RFC 3810 5.1.15、5.2.14）。
- チェックサムはICMPv6全体と擬似ヘッダーが対象で、受信側は処理の前に検証します（RFC 3810 5.1.2、5.2.2）。

## クエリ（タイプ130）のフィールド

| フィールド | 長さ | 見るポイント |
| --- | --- | --- |
| Type | 8ビット | 130 |
| Code | 8ビット | 0。受信側は無視する |
| Checksum | 16ビット | ICMPv6のチェックサム |
| Maximum Response Code | 16ビット | 応答の最大待ち時間（ミリ秒） |
| Reserved | 16ビット | 送信時0、受信時は無視 |
| Multicast Address | 128ビット | 一般クエリは`::`、それ以外は対象グループ |
| Resv / S / QRV / QQIC | 4 / 1 / 3 / 8ビット | 下記のとおり |
| Number of Sources (N) | 16ビット | 送信元指定クエリのとき1以上 |
| Source Address [1..N] | 128ビット×N | 対象の送信元 |

Maximum Response Codeは、値が32768未満ならそのままミリ秒です。32768以上は浮動小数点表現で、最上位ビットは1固定、続く3ビットが指数、下位12ビットが仮数で、遅延は`(mant | 0x1000) << (exp + 3)`ミリ秒になります（RFC 3810 5.1.3）。たとえば`0x8000`は指数0・仮数0なので32768ミリ秒（約32.8秒）です。

QRVはクエリアのロバストネス変数で、0のときは既定値2（または静的な設定値）を使います。ロバストネス変数が7を超える場合、QRVは0になります（RFC 3810 5.1.8）。QQICはクエリ間隔で、128未満は秒そのまま、128以上は`(mant | 0x10) << (exp + 3)`秒です。0のときは既定の125秒を使います（RFC 3810 5.1.9）。既定値を確認するだけなら、QQICが`0x7D`（125）で、QRVが2になっているかをまず見ます。

Sフラグは、クエリを受けたルーターのタイマー更新を抑えるための1ビットです。クエリア選出や、ルーター自身がホストとして行う応答処理は止めません（RFC 3810 5.1.7）。

Nは、一般クエリとグループ指定クエリでは0、送信元指定クエリでは1以上です。MTUで上限が決まり、EthernetのMTU 1500では送信元アドレスは最大89個です（RFC 3810 5.1.10）。

## レポート（タイプ143）とレコード

レポートの先頭は、Type（8ビット、143）、Reserved（8ビット、0）、Checksum（16ビット）、Reserved（16ビット、0）、Number of Multicast Address Records（16ビット、M）です。クエリのCodeに当たる位置は、レポートではReservedとして0を入れます（RFC 3810 5.2）。

各レコードの構造は次のとおりです。

- Record Type（8ビット）
- Aux Data Len（8ビット、32ビット単位）
- Number of Sources（16ビット、N）
- Multicast Address（128ビット）
- Source Address [1..N]（128ビット×N）
- Auxiliary Data（32ビット×Aux Data Len）

レコード種別は、1がMODE_IS_INCLUDE、2がMODE_IS_EXCLUDE、3がCHANGE_TO_INCLUDE_MODE、4がCHANGE_TO_EXCLUDE_MODE、5がALLOW_NEW_SOURCES、6がBLOCK_OLD_SOURCESです（RFC 3810 5.2.12）。MLDv2では補助データを定義していないため、Aux Data Lenは送信時に0で、受信時は無視します。未知のレコード種別は、そのレコードだけを読み飛ばし、残りのレポートは処理します。

## 確認方法

1. ミラーや同一リンクで、クエリとレポートの両方向をキャプチャする
2. Wiresharkで`icmpv6.type == 130 || icmpv6.type == 143`に絞り、IPv6層でホップリミット1、Router Alert、送信元と宛先を確認する
3. チェックサムが正しいか、まず表示を確認する。不正と出た場合は、送信側のチェックサムオフロードの可能性を疑う
4. クエリは、Maximum Response Code、QRV、QQIC、Nを手でデコードし、Nと続く送信元アドレスの数が一致するか見る
5. レポートは、Mとレコード数、各レコードのNと送信元数、Aux Data Lenが0かを見る
6. メッセージ長を計算して照合する。クエリは28オクテット＋16×N、レポートは8オクテット＋各レコード（4＋16＋16×N＋4×Aux Data Len）
7. 端末側は`ip -6 maddr show`や`netsh interface ipv6 show joins`、ルーター側は`show ipv6 mld groups`など（機種による）で参加状態と突き合わせ、実際に映像を再生する

| 確認項目 | 期待する値 |
| --- | --- |
| タイプ | クエリ130、レポート143 |
| ホップリミット | 1 |
| レポートの宛先 | `ff02::16` |
| チェックサム | 不正表示がオフロード由来でない |
| 個数 | Nと送信元数、Mとレコード数が一致 |

## 戻し方

Wiresharkの表示フィルターを消し、チェックサム検証の設定を変更した場合は元に戻します。ルーターでロバストネス変数・クエリ間隔・最大応答時間・MLDバージョンを一時的に変えて試した場合は、変更前の値をメモしておき、一度に一つずつ戻して保存し、機器を再起動します。端末を再接続したうえで、IPv6アドレスの取得、参加グループ、映像の再生を再確認し、もう一度キャプチャしてフィールドが元の値に戻ったかを見ます。

## まとめ

- クエリはタイプ130、レポートはタイプ143で、ホップリミット1・リンクローカルが前提
- Maximum Response CodeとQQICは浮動小数点表現があり、QRVが0なら既定のロバストネス変数
- レポートはM個のレコードを持ち、各レコードに種別・補助データ長・送信元数・グループ・送信元が並ぶ
- Nと送信元数、Mとレコード数、メッセージ長を照合すると形式の崩れに気づきやすい
- 設定を変えて試したら、記録した値に一つずつ戻して再確認する

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-14)
- IETF「RFC 4443: Internet Control Message Protocol (ICMPv6) for the IPv6 Specification」: [ページ](https://datatracker.ietf.org/doc/rfc4443/) (確認日: 2026-12-14)
- IETF「RFC 8200: Internet Protocol, Version 6 (IPv6) Specification」: [ページ](https://datatracker.ietf.org/doc/rfc8200/) (確認日: 2026-12-14)
- Wireshark「Display Filter Reference: ICMPv6」: [ページ](https://www.wireshark.org/docs/dfref/i/icmpv6.html) (確認日: 2026-12-14)

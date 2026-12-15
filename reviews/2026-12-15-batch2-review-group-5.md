# 独立レビュー結果: Group 5(20本)

- レビュー日: 2026-12-15
- 対象: `REVIEW_GROUPS.md` Group 5 の20本
- 設定基準: `docs/_data/editorial.yml`(テーマ「在宅ワーク・副業のデスク環境と学び」、カテゴリ `network` は「回線・通信」で定義済み)
- 記事本文は一切変更していない。

## 判定の方法

1. front matter の必須7項目(layout / title / description / category / translation_key / date / image)を機械的に検査し、`image` の実ファイルが `docs/assets/img` に存在するか確認した。
2. `## 参考資料` の全URL(ユニーク43件)を webfetch で実際に開き、記事の主要な主張との一致を確認した。
3. 本文中の内部リンク `/sns-affiliate-loop/...` をすべて抽出し、`docs/_posts` の対応ファイルが実在するか照合した(群5の20本は合計66リンク、すべて実在)。
4. 全文を読み、価格・在庫・ランキング・保証・体験談・統計値の捏造、構造、日本語の破綻、PR表記、タイトルの重複を確認した。
5. 本文(参考資料節を含む)のCJK文字数を計測した。

## 結果一覧

| # | 記事 | 判定 | 本文CJK | 参考資料CJK | 備考 |
|---|---|---|---|---|---|
| 1 | 2026-12-15-router-settings-review.md | **PASS** | 1750 | 1705 | 内部リンク5本すべて実在 |
| 2 | 2026-12-15-wifi-settings-review.md | **PASS** | 1548 | 1503 | |
| 3 | 2026-12-15-wired-lan-settings-review.md | **PASS** | 1666 | 1638 | |
| 4 | 2026-12-15-vpn-settings-review.md | **PASS** | 1480 | 1428 | |
| 5 | 2026-12-15-dns-settings-review.md | **PASS** | 1526 | 1498 | |
| 6 | 2026-12-15-router-slow-speed.md | **PASS** | 1545 | 1441 | |
| 7 | 2026-12-15-wifi-slow-speed.md | **PASS** | 1516 | 1439 | |
| 8 | 2026-12-15-wired-lan-slow-speed.md | **PASS** | 1743 | 1690 | |
| 9 | 2026-12-15-vpn-slow-speed.md | **PASS** | 1153 | 1121 | 範囲内で最も短い |
| 10 | 2026-12-15-fiber-line-slow-speed.md | **PASS** | 1559 | 1465 | |
| 11 | 2026-12-15-router-security-check.md | **PASS** | 1451 | 1412 | |
| 12 | 2026-12-15-wifi-security-check.md | **PASS** | 1443 | 1389 | |
| 13 | 2026-12-15-wired-lan-security-check.md | **PASS** | 1485 | 1415 | |
| 14 | 2026-12-15-vpn-security-check.md | **PASS** | 1440 | 1370 | |
| 15 | 2026-12-15-fiber-line-security-check.md | **PASS** | 1534 | 1450 | |
| 16 | 2026-12-15-router-moving.md | **PASS** | 1508 | 1440 | |
| 17 | 2026-12-15-fiber-line-moving.md | **PASS** | 1647 | 1598 | |
| 18 | 2026-12-15-provider-moving.md | **PASS** | 1750 | 1667 | |
| 19 | 2026-12-15-router-replacement.md | **PASS** | 1598 | 1509 | |
| 20 | 2026-12-15-mobile-router-replacement.md | **PASS** | 1535 | 1446 | |

20/20 PASS。

## 共通チェックの結果

- front matter: 20本すべてに7項目が揃い、`category: network` は editorial.yml に定義済み。`image` は `post-52081.svg`〜`post-52100.svg` がすべて `docs/assets/img` に実在。
- 出典: 43件のユニークURLをすべて開いた。開けなかったURLはない。主な照合結果:
  - 総務省 Wi-Fiページ: WPA2/WPA3、パスワード、サポート期間、ファームウェア、定期確認の5点。
  - Apple 102766: WPA3 Personal / Transitional、全帯域で同一SSID、SSID隠し・MAC制限は無効、2.4GHzは20MHz。
  - TP-Link FAQ 690/722: 「AC1200」はリンク速度でインターネット速度ではない、MbpsとMB/sは8倍差、2.4GHzは1・6・11/20MHz、5GHzは36〜44、52以上はDFS、二重ルーターはブリッジモード、スマートコネクトの不具合。
  - NTT東日本 速度改善ページ: LANポート1000BASE-T、10/100BASE-TXの上限、カテゴリー5e以上、ベストエフォート。
  - 総務省 品質測定ページ: 2021年度調査で規格最大の2〜3割、下り4〜7時最大・20〜24時最小。
  - NTT東日本 引越しページ: 屋内配線新設22,000円・既設11,660円(税込、Web申込)、土日休日+3,300円、2027年4月1日改定、中断/休止の違い。
  - NTT西日本 引越しページ: 2〜4週間、移転工事費22,000円/11,000円(2026年9月29日時点)、2027年4月1日改定。
  - 事業者変更・転用ページ: 承諾番号の順序、お客さまID・ひかり電話番号の扱い、同時移転時の番号変更、対象外オプション。
  - OpenVPN 2.6 manual: UDP最適化、TCPは非信頼・混雑時に非効率、tun-mtu既定1500、MTU問題は使用中に停止する形で出やすい。
  - WireGuard: UDPカプセル化、AllowedIPsのルーティング/ACL動作、keepalive 25秒が目安で既定オフ、TCPをトンネルしない理由。
  - CISA AA20-073A(2020年): MFA、24時間稼働するVPNの更新遅れ、フィッシング。
  - Wi-Fi Alliance / FTC / IPA / IEEE 802.1X / ITU-T G.984.1 / 電波利用ポータル / 環境省: 各記述と一致。
- 内部リンク: 66本すべてが `docs/_posts` に実在する記事を指す。
- 捏造: 価格・在庫・ランキング・保証・体験談・統計値は、いずれも出典で裏付けがあるもののみ。未確認の数値や体験談は見つからなかった。
- 構造: 20本すべてに導入、H2見出し、表または箇条書き、まとめがある。日本語の破綻は見つからなかった。
- PR・広告: アフィリエイトリンク・広告はなく、PR表記は不要(/sns-affiliate-loop/ はサイト自身のパス)。
- タイトル: Group 5 内および全記事との重複なし。
- 文字数: 本文CJK 1153〜1750字で、20本すべて1,000〜1,800字の範囲内。

## 参考(群外の観測)

Group 5 外の既存記事にタイトル重複が4組ある(例: `desk-monitor-riser-desk-lamp-checklist` と `desk-monitor-riser-lamp-checklist` が同じ「卓上ライトを下に置けるモニター台の導入前確認」)。本グループの判定には影響しないが、別バッチで解消を検討する価値がある。

## FAIL の記事

なし。

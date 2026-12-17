# Group 8 英語版 独立レビュー（2026-12-17）

- 対象: `R:\Temp\opencode\en_group_8.md` に列挙された15本の英語版 `docs/_posts/2026-12-15-<slug>-en.md` と、その日本語原文 `docs/_posts/2026-12-15-<slug>.md`
- 判定基準: パケット指定の6項目（front matter／本文／図SVG／参考資料／内部リンク／日本語の残存）
- 確認方法:
  - 各記事について原文と英語版を全文読み比べ、見出し・段落・表・リスト・まとめ・キャプションの対応を確認。
  - インラインSVGは `aria-label`・`<text>`・`<figcaption>` の英訳と、`id`・`viewBox`・座標・属性の保持を1記事ずつ照合。
  - 内部リンクはパケットの KEEP / DROP 指定と1件ずつ突き合わせ（KEEP は指定URL、DROP はプレーンテキスト）。
  - front matter と日本語残存は機械チェックも併用（対象15本すべて `lang: en`、permalink ` /en/2026/12/15/<slug>/`、affiliate系・utm_campaign・sns_links なし、本文に CJK 文字なし）。
  - 記事は一切編集していない（レビューのみ）。

## 判定一覧

| # | 記事 | 判定 |
| --- | --- | --- |
| 1 | repeater-placement | **PASS** |
| 2 | repeater-settings-review | **PASS** |
| 3 | router-moving | **PASS** |
| 4 | router-outage-check | **PASS** |
| 5 | router-reconnects | **PASS** |
| 6 | router-settings-review | **PASS** |
| 7 | scanner-wont-scan | **PASS** |
| 8 | smartphone-charging-slow | **PASS** |
| 9 | speaker-hum-noise | **PASS** |
| 10 | storage-rack-load-limit | **PASS** |
| 11 | under-desk-cleaning | **PASS** |
| 12 | usb-device-not-recognized | **PASS** |
| 13 | wifi-5ghz-invisible | **PASS** |
| 14 | wifi-dead-zone | **PASS** |
| 15 | wifi-slow-at-night | **PASS** |

## 記事ごとの確認内容

1. **repeater-placement.md: PASS**
   - front matter: title/description は原文の意味どおり。category network・date・image（post-52256.svg）・translation_key 一致、`lang: en`、permalink 正しい。affiliate 系なし。
   - 本文: 5見出し＋箇条書きのまとめまで原文と対応。TP-Link の約12m／約10m、中間地点、APモードの注意など数値・固有名詞が一致。原文にない主張の追加なし。
   - 図: `aria-label`・4つの `<text>`・figcaption を英訳。marker id `arr-repeater-placement`、viewBox、座標・属性を保持。
   - 参考資料: `## References`、TP-Link 2件・バッファローの URL 完全一致、各行に `(checked: 2026-12-15)`。
   - 内部リンク: 3件すべて KEEP 指定どおりの `/sns-affiliate-loop/en/...`。

2. **repeater-settings-review.md: PASS**
   - front matter: 意味どおり、category network・image post-52225.svg・translation_key 一致、permalink 正しい。
   - 本文: 記録→接続状態→SSIDと暗号化→メッシュ併用→ファームウェア→確認表→まとめ、と原文の構成をすべて保持。WPA2/WPA3、Aterm の併用非保証など一致。
   - 図: 4つの `<text>`（`SSID &amp; encryption` 等）を英訳。id `arr-repeater-settings-review`・座標を保持。
   - 参考資料: `## References`、3件の URL 一致、確認日あり。
   - 内部リンク: router-settings-review・wifi-dead-zone・mesh-wifi-checklist・mesh-device-settings-review の4件すべて KEEP どおり。

3. **router-moving.md: PASS**
   - front matter: category network・image post-52096.svg・translation_key 一致、permalink 正しい。
   - 本文: 「移転・新規・解約」の表、提供エリア、費用（22,000円／11,660円・土日3,300円加算・2026年11月時点）、必要物、配線、開通後まで保持。数値・固有名詞が一致。
   - 図: 5ステップの `<text>` を英訳。id `arr-router-moving`・座標を保持。
   - 参考資料: `## References`、NTT東日本2件・NTT西日本の URL 一致、確認日あり。
   - 内部リンク: iteration-068・iteration-082・fiber-line-moving は KEEP どおりリンク、home-wifi-router-placement-checklist・provider-moving は DROP どおりプレーンテキスト。

4. **router-outage-check.md: PASS**
   - front matter: category network・image post-52076.svg・translation_key 一致、permalink 正しい。
   - 本文: 症状の記録、ランプ、障害情報、直結比較、再起動、相談先、まとめ。「あわせて読みたい」6件の扱いも原文の並びどおり。DHCP と RFC 2131 の説明も一致。
   - 図: 5ステップの `<text>` を英訳。id `arr-router-outage-check`・座標を保持。
   - 参考資料: `## References`、NTT東日本・TP-Link・RFC 2131 の URL 一致、確認日あり。
   - 内部リンク: router-reconnects・repeater-outage-check の2件のみ KEEP どおりリンク。残り7件（router-led-meanings、router-slow-speed、wired-lan-outage-check、fiber-line-outage-check、vpn-outage-check、onu-outage-check、mesh-device-outage-check）は DROP どおりプレーンテキスト。

5. **router-reconnects.md: PASS**
   - front matter: category network・image post-52101.svg・translation_key 一致、permalink 正しい。
   - 本文: 「再接続」と「再起動」の区別、省電力設定、チャンネル、IPアドレス（169.254.x.x・release/renew）、設定とファームウェア、症状表、まとめまで対応。Microsoft／Apple／総務省／RFC 2131 の記述も一致。
   - 図: 4つの `<text>` を英訳。id `arrRouterReconnects`（原文どおりのキャメルケース）・座標を保持。
   - 参考資料: `## References`、4件の URL 一致、確認日あり。
   - 内部リンク: wifi-dead-zone・iteration-073-home-wifi-security・wifi-slow-at-night は KEEP どおりリンク、router-reboot-frequent は DROP どおりプレーンテキスト。

6. **router-settings-review.md: PASS**
   - front matter: category network・image post-52081.svg・translation_key 一致、permalink 正しい。
   - 本文: 記録、優先5項目、Wi-Fi設定、全体設定の表、頻度と事後確認、まとめまで対応。WPA3 Personal／Transitional、MACアドレス制限の注意、二重NAT など一致。
   - 図: 5つの `<text>` を英訳。id `arr-router-settings-review`・座標を保持。
   - 参考資料: `## References`、総務省・Apple・Microsoft の URL 一致、確認日あり。
   - 内部リンク: dns-settings-review は KEEP どおりリンク、残り4件（router-admin-settings-checklist、router-backup-config-checklist、wifi-security-audit-checklist、vpn-settings-review）は DROP どおりプレーンテキスト。

7. **scanner-wont-scan.md: PASS**
   - front matter: category device・image post-56033.svg・translation_key 一致、permalink 正しい。
   - 本文: 電源と接続、Windows への追加、アプリ、原稿とふた、症状表、直らないとき、まとめまで対応。ADF や解像度の注意も一致。
   - 図: 4つの `<text>` を英訳。id `arr52005`・座標を保持。
   - 参考資料: `## References`、Microsoft 3件の URL 一致、確認日あり。
   - 内部リンク: iteration-079・iteration-105・monitor-too-dark は KEEP どおりリンク、scanner-contrast-dark・printer-printing-slow は DROP どおりプレーンテキスト。

8. **smartphone-charging-slow.md: PASS**
   - front matter: category device・image post-53010.svg・translation_key 一致、permalink 正しい。
   - 本文: ケーブル・充電器、電源、端子、症状表、温度と使用状況、まとめまで原文と同じ順序で対応。Apple の高温・低温時の記述も一致。
   - 図: 4つの `<text>` を英訳。id `arr53010`・座標を保持。
   - 参考資料: `## References`、Apple 2件の URL 一致、確認日あり。
   - 内部リンク: iteration-105・iteration-079 の2件とも KEEP どおり。

9. **speaker-hum-noise.md: PASS**
   - front matter: category device・image post-53003.svg・translation_key 一致、permalink 正しい。
   - 本文: 音量との関係、ケーブル、電源配置、症状表、音声設定とドライバー、まとめまで対応。Bluetooth の確認や Windows の設定手順も一致。
   - 図: 4つの `<text>` を英訳。id `arr53003`・座標を保持。
   - 参考資料: `## References`、Microsoft 3件の URL 一致、確認日あり。
   - 内部リンク: iteration-098・iteration-144・bluetooth-audio-delay は KEEP どおりリンク、webcam-mirror-display・pc-sudden-shutdown は DROP どおりプレーンテキスト。

10. **storage-rack-load-limit.md: PASS**
    - front matter: category desk・image post-52061.svg・translation_key 一致、permalink 正しい。
    - 本文: 総量と棚板ごと、重量の合計、偏りと設置場所、転倒防止、チェックリスト表、まとめまで対応。サンワサプライの「各棚板50kg、総耐荷重200kg」「100kg以上」、NITE の2事例も一致。
    - 図: 4つの `<text>` を英訳。id `arr-storage-rack-load-limit`・座標を保持。
    - 参考資料: `## References`、サンワサプライ・NITE 2件の URL 一致、確認日あり。
    - 内部リンク: bookshelf-checklist・desk-shelf-checklist は KEEP どおりリンク、desk-load-capacity-checklist は DROP どおりプレーンテキスト。

11. **under-desk-cleaning.md: PASS**
    - front matter: category desk・image post-52051.svg・translation_key 一致、permalink 正しい。
    - 本文: たまりやすい場所の表、電源と配線、上から下への乾式掃除、PC本体、床とキャスター、事後確認、まとめまで対応。トラッキング現象、OSHA の湿度30〜60%など一致。
    - 図: 4つの `<text>` を英訳。id `arr-under-desk-cleaning`・座標を保持。
    - 参考資料: `## References`、厚生労働省・NITE・OSHA の URL 一致、確認日あり。
    - 内部リンク: iteration-085・iteration-087・iteration-067・cable-tray-cleaning は KEEP どおりリンク、monitor-stand-cleaning は DROP どおりプレーンテキスト。

12. **usb-device-not-recognized.md: PASS**
    - front matter: category device・image post-56024.svg・translation_key 一致、permalink 正しい。
    - 本文: 別ポート直結、ケーブル交換、デバイスマネージャー、症状表、別PCでの判断、まとめまで対応。充電専用ケーブルや USB-C の注意も一致。
    - 図: 4つの `<text>` を英訳。id `arr52007`・座標を保持。
    - 参考資料: `## References`、Microsoft 2件の URL 一致、確認日あり。
    - 内部リンク: iteration-079・iteration-066・smartphone-charging-slow は KEEP どおりリンク、usb-hub-device-drop は DROP どおりプレーンテキスト。

13. **wifi-5ghz-invisible.md: PASS**
    - front matter: category network・image post-54022.svg・translation_key 一致、permalink 正しい。
    - 本文: 端末の対応、SSID名、ルーター側設定、距離と再起動、症状表、まとめまで対応。Apple の帯域ごとの命名推奨も一致。
    - 図: 4つの `<text>` を英訳。id `arr54022`・座標を保持。
    - 参考資料: `## References`、Microsoft・Apple・バッファローの URL 一致、確認日あり。
    - 内部リンク: router-settings-review・mesh-wifi-checklist・iteration-073-home-wifi-security の3件とも KEEP どおり。

14. **wifi-dead-zone.md: PASS**
    - front matter: category network・image post-56038.svg・translation_key 一致、permalink 正しい。
    - 本文: 設置場所、障害物と周波数帯、中継・メッシュ、症状表、まとめまで対応。2.4GHz／5GHz の性質や Apple の推奨も一致。
    - 図: 4つの `<text>` を英訳。id `arr52011`・座標を保持。
    - 参考資料: `## References`、Microsoft・Apple・バッファローの URL 一致、確認日あり。
    - 内部リンク: mesh-wifi-checklist・iteration-139-home-office-network の2件とも KEEP どおり。

15. **wifi-slow-at-night.md: PASS**
    - front matter: category network・image post-54021.svg・translation_key 一致、permalink 正しい。
    - 本文: 時間帯と場所、SSID、夜に重なる利用、有線比較、症状表、まとめまで対応。Microsoft／Apple の記述も一致。
    - 図: 4つの `<text>` を英訳。id `arr54021`・座標を保持。
    - 参考資料: `## References`、Microsoft 2件・Apple の URL 一致、確認日あり。
    - 内部リンク: iteration-068-home-internet-line・mesh-wifi-checklist・router-reconnects の3件とも KEEP どおり。

## 共通の確認結果

- **front matter**: 15本すべて layout/title/description/category/translation_key/date/image/lang/permalink が揃い、category・date・image・translation_key は原文と一致。permalink はすべて `/en/2026/12/15/<slug>/`。affiliate 系フィールド・utm_campaign・sns_links はない。
- **本文**: 15本すべてで見出し・段落・表・リスト・まとめ・図キャプションの欠落なし。数値（TP-Link の12m／10m、NTT の工事費、50kg／200kg、湿度30〜60%、169.254.x.x など）と固有名詞（TP-Link、バッファロー、NTT東日本／西日本、Aterm、Apple、Microsoft、総務省、OSHA、NITE、サンワサプライ、RFC 2131 など）が原文と一致し、原文にない主張の追加は認められない。
- **図**: 15本すべてで `aria-label`・`<text>`・`<figcaption>` が英訳され、marker の id・`viewBox`・`width`/`height`・rect/text の座標と属性が原文どおり保持されている。
- **参考資料**: 15本すべて見出しが `## References`。URL は原文と完全一致（外部URLの変更・欠落なし）。各行に `(checked: 2026-12-15)` がある。
- **内部リンク**: パケットの全指定に一致。KEEP はすべて `/sns-affiliate-loop/en/...` の指定URLでリンクされ、DROP はすべてプレーンテキスト。日本語URL（`/sns-affiliate-loop/2026/...` や `/2026/...`）へのリンクは残っていない。
- **日本語の残存**: 15本とも本文・図・front matter にひらがな／カタカナ／漢字の残存なし（機械チェックでも0件）。
- **軽微な所見（FAIL とはしない）**: この15本はすべて、原文の「この記事にはアフィリエイト広告を含みます。」の代わりに導入末尾へ "This English edition does not carry the Japanese edition's affiliate link." という注記を置いている。アフィリエイトリンク自体はなく誤情報でもないため許容とするが、原文にない一文である点は共有しておく。不要なら削除してよい。

**総合判定: 15/15 PASS（FAIL 0本）**

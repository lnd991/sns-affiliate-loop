# Group 1 独立レビュー（2026-12-15）

- 対象: `REVIEW_GROUPS.md` Group 1 の20本（`docs/_posts/2026-12-15-*.md`）
- 判定基準: `prompts/03-review.md`、`LOOP.md`、`docs/_data/editorial.yml`（目的・テーマ・読者・範囲・カテゴリ）
- 確認方法:
  - front matter 7項目、`image` の実ファイル、内部リンク先ファイル、本文CJK文字数はローカルで機械確認。
  - 参考資料URL（47ユニーク）はすべて実際に開き、ページ内容と本文の主要な主張を照合。Dellの2ページは通常のHTTP取得が403を返すため webfetch で開いて確認した。
  - 事実の捏造（価格・在庫・ランキング・保証・体験談・統計値）、広告リンク・PR表記、タイトル重複、構造と日本語も確認。

## 判定一覧

| # | 記事 | 判定 |
| --- | --- | --- |
| 1 | monitor-not-detected.md | **PASS** |
| 2 | keyboard-not-detected.md | **PASS** |
| 3 | mouse-not-detected.md | **PASS** |
| 4 | headset-not-detected.md | **PASS** |
| 5 | microphone-not-detected.md | **PASS** |
| 6 | monitor-connection-drops.md | **PASS** |
| 7 | keyboard-connection-drops.md | **PASS** |
| 8 | mouse-connection-drops.md | **PASS** |
| 9 | headset-connection-drops.md | **PASS** |
| 10 | microphone-connection-drops.md | **PASS** |
| 11 | power-strip-long-life.md | **PASS** |
| 12 | laptop-long-life.md | **PASS** |
| 13 | mobile-battery-long-life.md | **PASS** |
| 14 | monitor-before-reset.md | **PASS** |
| 15 | keyboard-before-reset.md | **PASS** |
| 16 | mouse-before-reset.md | **PASS** |
| 17 | headset-before-reset.md | **PASS** |
| 18 | microphone-before-reset.md | **PASS** |
| 19 | laptop-summer-heat.md | **PASS** |
| 20 | tablet-summer-heat.md | **PASS** |

## 記事ごとの確認内容

1. **monitor-not-detected.md: PASS** — front matter・画像（post-52001.svg）・内部リンク3件すべて実在。Microsoftの外部モニター接続ページ（ドック/アダプターの競合、Win+P、Ctrl+Shift+B、別システムでの切り分け）とDellの2ページ（OSD初期化、セーフモード、コネクタ下のロゴ、10W/5Wポートの映像非対応）を開いて照合し、記述は一致。
2. **keyboard-not-detected.md: PASS** — 画像 post-52002.svg、内部リンク3件とも実在。Surface マウス/キーボードのページでリセットボタン、レシーバー約10秒、ペアリングランプ3回点滅=別PC接続済みを確認。BluetoothページのUSB 3.0干渉の記述も一致。
3. **mouse-not-detected.md: PASS** — 画像 post-56021.svg、内部リンク5件とも実在。デバイスマネージャーのエラーコード10/28/43/22の意味はMicrosoftのページと一致。ポインター設定・Bluetoothページも開いて確認。
4. **headset-not-detected.md: PASS** — 画像 post-52004.svg、内部リンク3件とも実在。USB-C音声アダプター（アナログ/デジタル）、マイク許可、Bluetoothの各ページを確認。参考: 「多くのPCはデジタルのみ対応」は出典の「アナログを外してデジタルを使う」をやや言い換えた表現で、誇張を避けるなら「アナログアダプターでは動かない場合がある」に寄せると正確。
5. **microphone-not-detected.md: PASS** — 画像 post-52005.svg、内部リンク4件とも実在。マイクの許可（デスクトップアプリの扱いを含む）、Chromeのサイト許可、ピンク/緑の端子（Fix sound ページ）を確認。
6. **monitor-connection-drops.md: PASS** — 画像 post-52006.svg、内部リンク3件とも実在。ちらつきページのタスクマネージャーによる切り分け、DisplayPort FAQの「USB-C→DisplayPort受け口アダプターは非推奨（画質低下・間欠動作・映像なしの可能性）」、Dellの周辺機器・初期化手順を確認。
7. **keyboard-connection-drops.md: PASS** — 画像 post-52007.svg、内部リンク3件とも実在。USB選択サスペンドは「既定で有効、無効化は強く推奨されない」とMicrosoft Learnで確認。Bluetoothの電池・電波干渉の記述も一致。文字数は本文1,671字（図・参考資料を含む全体では1,812字）で、本文基準では範囲内。
8. **mouse-connection-drops.md: PASS** — 画像 post-56036.svg、内部リンク3件とも実在。Surfaceページで「Bluetooth機器は8〜10分の無操作で休止」「ランプ3回点滅=別PCと接続済み」を確認し、本文の具体的な数値にも出典がある。services.msc と電源管理タブの手順もBluetoothページと一致。
9. **headset-connection-drops.md: PASS** — 画像 post-52009.svg、内部リンク3件とも実在。Bluetooth切断の原因（省電力・古いドライバー・一時的な不具合）と、ヘッドホンを別USBポートで試す手順を確認。
10. **microphone-connection-drops.md: PASS** — 画像 post-52010.svg、内部リンク3件とも実在。省電力・ドライバー再インストール・アプリの取り合いの記述は各Microsoftページと整合。USB選択サスペンドの注記も出典どおり。
11. **power-strip-long-life.md: PASS** — 画像 post-52011.svg、内部リンク3件とも実在。NITEの家電ポスター索引と電源コードの事例、経済産業省の製品安全ガイドを開いて確認。参考: 索引ページ自体には「消費電力の超過で発熱」「トラッキング現象」の文言はなく（1-05 電源プラグ、1-07 テーブルタップの各ポスターの内容）、より正確にするなら個別ポスターへのリンクが望ましい。
12. **laptop-long-life.md: PASS** — 画像 post-56013.svg、内部リンク3件とも実在。Appleの16〜22℃（最適）・35℃・保管32℃・6か月ごと50%充電、powercfgのbatteryreport/energy、経済産業省の高温・直射日光の注意を確認。価格・保証などの捏造なし。
13. **mobile-battery-long-life.md: PASS** — 画像 post-52013.svg、内部リンク3件とも実在。Appleの温度・保管、経済産業省の過充電・衝撃・膨張、NITEの水での消火と119番の案内を確認。
14. **monitor-before-reset.md: PASS** — 画像 post-56014.svg、内部リンク3件とも実在。BenQの「入力選択」「残像クリーナー（一部モデルのみ）」、Microsoftの解像度設定ページを確認し、記述と一致。
15. **keyboard-before-reset.md: PASS** — 画像 post-56008.svg、内部リンク3件とも実在。Microsoftのアクセシビリティショートカット（右Shift 8秒、Shift 5回、Num Lock 5秒）、Appleの修飾キー設定、Logicool PRO X2 RAPIDの「設定→リセット」手順を実際のページで確認。
16. **mouse-before-reset.md: PASS** — 画像 post-56011.svg、内部リンク3件とも実在。Microsoftページのリセットボタン=無線接続のやり直しという説明、Logi Options+の役割を確認。
17. **headset-before-reset.md: PASS** — 画像 post-52017.svg、内部リンク3件とも実在。AirPodsの接続できない場合の手順（OS更新・充電・Bluetoothオン・ケースに戻して15秒）とリセットのページを確認。
18. **microphone-before-reset.md: PASS** — 画像 post-52018.svg、内部リンク3件とも実在。マイクのプライバシー許可、ドライバーのアンインストール・再起動、Chromeのサイト許可の記述を確認。
19. **laptop-summer-heat.md: PASS** — 画像 post-56015.svg、内部リンク3件とも実在。AppleのMacBook 10〜35℃・80%充電制限、環境省の熱中症予防・WBGTのページを確認。
20. **tablet-summer-heat.md: PASS** — 画像 post-56007.svg、内部リンク3件とも実在。Appleの使用0〜35℃・保管−20〜45℃・温度警告時の電源オフ、経済産業省の充電中止、環境省の熱中症ページを確認。

## 共通の確認結果

- **front matter**: 20本すべて layout/title/description/category/translation_key/date/image が揃い、category は editorial.yml の `device`。translation_key は重複なし。image の実ファイルはすべて `docs/assets/img` に存在。
- **参考資料**: 47ユニークURLすべて開け、主要な主張と一致。Dellの2ページは通常取得で403になるが webfetch では開ける（URL自体は有効）。
- **捏造**: 価格・在庫・ランキング・保証・体験談・統計値の捏造は認められない。具体的な数値（Appleの温度、8〜10分の休止など）にも出典があることを確認。
- **内部リンク**: `/sns-affiliate-loop/...` の全リンク先が `docs/_posts` に実在。
- **構造・日本語**: 導入・見出し・表/リスト・まとめ・参考資料の構成が揃い、日本語の破綻は見当たらない。
- **広告・PR**: アフィリエイト/広告リンクはなく、PR表記が必要な記載もない（`/sns-affiliate-loop/` はサイト内パス）。
- **タイトル重複**: 20本の間および他の記事との重複なし（サイト全体では2026-12-12のモニター台系4組に既存の重複あり。本グループの対象外）。
- **文字数**: 本文（図・参考資料を除く）のCJKは1,073〜1,676字で、20本すべて1,000〜1,800字の範囲内。

**総合判定: 20/20 PASS**

# Group 2 独立レビュー結果（REVIEW_GROUPS_56 / 14本）

- レビュー日: 2026-12-15
- 参照設定: docs/_data/editorial.yml（在宅ワーク・副業のデスク環境と学び／desk・network）
- 判定: **13 PASS / 1 FAIL**

## 共通チェック（全14本）

| 項目 | 結果 |
| --- | --- |
| front matter（layout/title/description/category/translation_key/date/image） | 全14本で揃っている |
| image の実ファイル（docs/assets/img/post-52215〜52228.svg） | 全14個が存在 |
| category | 全て editorial.yml に設定済みの desk / network |
| 内部リンク /sns-affiliate-loop/... のリンク先 | 全30リンクの実体ファイルが docs/_posts に存在 |
| タイトルの重複 | 14本の中に重複なし |
| 広告・アフィリエイトリンク／PR表記 | なし（/sns-affiliate-loop/ はサイト内パスのため除外） |
| 構造（導入・見出し・表/リスト・まとめ・参考資料） | 全14本で揃っている |
| 本文CJK文字数（front matter とインラインSVGを除く） | 1,361〜1,675字で全14本が1,000〜1,800字の範囲内 |

文字数の内訳: monitor-stand-cleaning 1,622 / keyboard-tray-cleaning 1,442 / cable-box-cleaning 1,675 / bookshelf-long-life 1,524 / monitor-stand-long-life 1,520 / keyboard-tray-long-life 1,666 / bookshelf-load-limit 1,507 / onu-outage-check 1,570 / repeater-outage-check 1,361 / mesh-device-outage-check 1,516 / repeater-settings-review 1,410 / mesh-device-settings-review 1,505 / smartphone-wifi-settings-review 1,397 / onu-security-check 1,432

## 記事ごとの判定

### docs/_posts/2026-12-15-monitor-stand-cleaning.md
- 判定: **FAIL**
- 理由: 参考資料の URL は全て開けるが、EIZO への帰属が一次資料と一致しない。
  - 本文:「EIZOは、清掃の前に製品の電源を切り、電源コードを外し、接続機器も取り外すよう案内しています。」
  - 「避ける行為」表:「電源を入れたまま拭く｜感電や故障のリスク（EIZO・Dell）」
  - 実際の EIZO「モニターの清掃はどうしたらいいですか？」(FAQ 1780) には、液晶表面を柔らかい布・少量の水で拭くこと、純正クリーナー推奨、成分の強いクリーナーによる光沢変化・変色の注意はあるが、「電源を切る・電源コードを外す・接続機器を取り外す」の記載はない。
  - 一方、Dell の2資料（000188802 / 000133659）には「電源を切り AC 電源を外す・接続済みの外部機器を取り外す・ワイヤレスキーボードは電池を外す」という記載があり、Dell への帰属は正しい。
- 修正案:
  1. 当該文を「Dellは、清掃の前に機器の電源を切り、AC 電源と接続機器を外すよう案内しています。」と Dell のみの帰属に直す、または
  2. EIZO の取扱説明書など、実際に電源オフを案内している EIZO の資料を参考資料に追加する。
  3. 表の「（EIZO・Dell）」も帰属に合わせて「（Dell）」に直すか、根拠資料を追加する。
- その他: front matter・画像・内部リンク・構造・文字数は問題なし。

- **再レビュー: PASS**
  - 修正確認: 本文は「Dellは、清掃の前に製品の電源を切り、電源コードを外し、接続機器も取り外すよう案内しています。」に変更され、Dell「Guidance for Keeping Your Dell Technologies Equipment Clean」(000133659) の記載（電源オフ・AC電源を外す・外部機器を取り外す・ワイヤレスキーボードの電池を外す）と一致。表も「（Dell）」に修正され、Dell「Damage to Monitor Through Incorrect Cleaning Methods」(000188802) の「電源を入れたまま清掃しない」と整合。
  - EIZO FAQ 1780 との突き合わせ: 柔らかい布と少量の水での清掃、成分の強いクリーナーによる光沢変化・変色への注意、消毒に関する関連FAQへの導線があり、本文の EIZO に関する記述（布と水、アルコール消毒の注意）と矛盾しない。
  - 残る Dell 由来の記述（禁止薬品リスト、圧縮空気の回避、不適切な清掃による「顧客起因の損傷」は保証対象外）も Dell の2資料と一致。前回の FAIL 理由は解消。

### docs/_posts/2026-12-15-keyboard-tray-cleaning.md
- 判定: **PASS**
- 理由: OSHA（トレーの高さ・傾き調整、脚と足のスペース、複数入力機器のスペース）、CCOHS（後ろ側または手前側を上げられるトレー）、Apple（周辺機器の電源オフ・電池/ケーブル取り外し、開口部の水分注意）、Logitech（電源オフ後5〜10秒待つ）の記述が本文と一致。内部リンク・構造・文字数（1,442）も問題なし。

### docs/_posts/2026-12-15-cable-box-cleaning.md
- 判定: **PASS**
- 理由: NITE の3資料（トラッキング現象、配線器具5チェックポイント、洗浄液浸入）、東京消防庁（掃除・メンテ時の電源切断と手袋）の内容が本文の主張と一致。価格・在庫・体験談などの捏造なし。文字数（1,675）も範囲内。

### docs/_posts/2026-12-15-bookshelf-long-life.md
- 判定: **PASS**
- 理由: NITE 1611（子どものよじ登り転倒の再現映像、乳幼児の手の届かない所へ、説明書の確認）、IKEA（ぐらついた家具の修理・調整、買い取り/再販売）、サンワサプライ（材質・塗装の特長）が本文と対応。文字数（1,524）も範囲内。

### docs/_posts/2026-12-15-monitor-stand-long-life.md
- 判定: **PASS**
- 理由: サンワサプライのモニター台一覧に 7kg・10kg・15kg の表示が実在することを確認。パナソニックの結露記事（窓枠・壁のカビ/腐食、湿度60%超でカビ・ダニが活発）、厚生労働省のテレワークガイドライン、IKEA の家具手入れページも内容が一致。文字数（1,520）も範囲内。

### docs/_posts/2026-12-15-keyboard-tray-long-life.md
- 判定: **PASS**
- 理由: Humanscale（高さ・角度調整、0〜マイナス15度、ポジティブチルト非対応）、Kensington（クランプ式/アンダーデスク式の製品一覧、MIL-STD-810H の拭き取り対応は試験製品に限る）、厚生労働省ガイドラインを確認。文字数（1,666）も範囲内。

### docs/_posts/2026-12-15-bookshelf-load-limit.md
- 判定: **PASS**
- 理由: サンワサプライ「高耐荷重ラック」に「各棚板50kg、総耐荷重200kg（キャスター・アジャスター併用時）」の記載が実在することを確認。耐震グッズ（機器・家具を固定して転倒を防ぐ）、NITE、OSHA のデスク案内も一致。文字数（1,507）も範囲内。

### docs/_posts/2026-12-15-onu-outage-check.md
- 判定: **PASS**
- 理由: NTT西日本「インターネットの接続に関するトラブル解決」（再起動、電源プラグを10秒抜く、2分ほど待つ、配線の「カチッ」、ランプ状態、メンテナンス情報・プロバイダ確認）、NTT東日本 Web113（回線接続状況の確認、24時間の修理・交換予約）、故障情報ページを確認。文字数（1,570）も範囲内。

### docs/_posts/2026-12-15-repeater-outage-check.md
- 判定: **PASS**
- 理由: TP-Link 1577（中継器SSIDの書き換え推奨、MACフィルタ/DHCP/ステルスSSIDの注意、初期設定の流れ）、NTT東日本の故障情報、RFC 2131（リース）を確認。文字数（1,361）も範囲内。
- 軽微な留意点（PASSの支障にはしない）: TP-Link 1699 は開けるが本文がほぼリンク集で、実質的な裏付けは 1577 が担っている。

### docs/_posts/2026-12-15-mesh-device-outage-check.md
- 判定: **PASS**
- 理由: Google の3ヘルプ（メッシュテストのオフライン表示、IPv6 無効化・電源ケーブル再起動、モデム→親機→子機の再起動順、ISP/サービス停止時の注意）が本文と一致。文字数（1,516）も範囲内。

### docs/_posts/2026-12-15-repeater-settings-review.md
- 判定: **PASS**
- 理由: 総務省の5ポイント（WPA2/WPA3、パスワード、サポート中の機器、ファームウェア、定期確認）、NEC Aterm の接続確認情報（メッシュと非メッシュ中継機の併用は非保証、最新ファームウェア、注記の確認）、バッファローのサポートページを確認。文字数（1,410）も範囲内。

### docs/_posts/2026-12-15-mesh-device-settings-review.md
- 判定: **PASS**
- 理由: Wi-Fi Alliance（EasyMesh の複数AP連携・最適APへの誘導・干渉回避）、RFC 1918（10/8、172.16/12、192.168/16）、RFC 2131（DHCP の割り当て方式）、RFC 8375（home.arpa.）が本文と一致。文字数（1,505）も範囲内。

### docs/_posts/2026-12-15-smartphone-wifi-settings-review.md
- 判定: **PASS**
- 理由: 総務省の Wi-Fi セキュリティポイント、Apple 102509（iOS 18 以降のオフ/固定/ローテーション、ローテーションは2週間ごと、WPA2以上は固定・弱いネットワークはローテーションが既定）、Android の MAC ランダム化（Android 10 以降で既定、SSID ごとに生成・固定）が本文と一致。文字数（1,397）も範囲内。

### docs/_posts/2026-12-15-onu-security-check.md
- 判定: **PASS**
- 理由: NTT西日本の開通ガイド（ONU は事業者提供、契約で機器構成が異なる、192.168.1.1、初回パスワード設定、SSID/暗号化キーは本体ラベル、PPPランプ緑/橙）とホームゲートウェイ無線LANカードのサポート情報、総務省、IPA のテレワーク注意事項を確認。文字数（1,432）も範囲内。

## 付記（今回の14本の範囲外）

- 全記事のタイトル重複チェックで、2026-12-12 の既存記事に5組の重複タイトルが見つかった（例: desk-monitor-riser-desk-lamp-checklist と desk-monitor-riser-lamp-checklist）。Group 2 の14本には該当せず、今回の対象外。

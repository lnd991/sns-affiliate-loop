# 独立レビュー記録 — 2026-12-15 iteration 152–158（日本語記事7本）

生成担当とは別セッションの独立レビュー担当が、`prompts/03-review.md` と `docs/_data/editorial.yml` に従って判定した。記事本文は修正していない。

## 対象と方法

- 対象: `docs/_posts/2026-12-15-iteration-152-device-keyboard-wet.md` 〜 `2026-12-15-iteration-158-desk-window-sunlight.md`
- 出典: `## 参考資料` の全URLを webfetch で実際に開き、記事の主要な主張と照合した（確認日 2026-12-15）。PDFは webfetch で開けないため、Ergotron の取扱説明書をダウンロードして本文抽出し、該当記述を確認した。
- 内部リンク: `/sns-affiliate-loop/年/月/日/スラッグ/` を `docs/_posts/年-月-日-スラッグ.md` に突き合わせ、全リンクの存在を確認した。
- 画像: `docs/assets/img/` に `image` の実ファイル（post-51008.svg〜post-51014.svg）が存在することを確認した。
- タイトル重複: `docs/_posts` 全体の title を走査し、7本がいずれも他記事と重複しないことを確認した。
- 形式: `node scripts/check-posts.js` → `Checked 5302 posts, 6 categories. All checks passed.`

## 記事ごとの判定

### 1. 2026-12-15-iteration-152-device-keyboard-wet.md

- 判定: **再レビュー: PASS**（最終判定: PASS）
- front matter: layout / title / description / category(device) / translation_key（ファイル名の日付以降と一致）/ date / image すべてあり。`post-51008.svg` 実在。
- 出典: 前回 FAIL の原因だった Lenovo の URL は削除され、現在は3件。
  - Apple 102249（液体による損傷は保証対象外、1年限定保証・AppleCare Protection Plan の対象外、一部のキーボードの液体浸入インジケータ）
  - Apple 120854（直ちにシステム終了してすべての電源から切断、濡れたまま充電するとピンの腐食・接続不良、綿棒などの異物を挿入しない、熱源・エアダスター・米袋の禁止、少なくとも1日後の目視確認と丸一日の自然乾燥）
  - Logitech（ケーブル機器はコンピューターから外す、電池を外す、5〜10秒待つ、洗浄液を直接かけない・浸さない）
  - 3件とも webfetch で開け、記事の記述と一致する。Lenovo に帰属する記述（水抜き穴・裏返し・ACアダプター・通電の危険）が残っていないことも全文検索で確認した。
- 内部リンク: キーボード清掃キット・カップホルダー・キーボードカバーの3件、すべて実在。
- 構造: 導入・見出し・表・まとめ・参考資料。広告/PR表記なし。捏造した価格・在庫・体験談なし。
- 備考: 本文は約1,700字（数え方により1,574〜1,818字）で、目安の1,000〜1,800字の範囲内。
- 修正案: なし

### 2. 2026-12-15-iteration-153-device-smartphone-pc-transfer.md

- 判定: **PASS**
- front matter: すべてあり、translation_key 一致、`post-51009.svg` 実在。
- 出典: Apple 119857（AirDrop）、Google ドライブ（アップロード手順）、Android Quick Share（Windows PC との共有）、Microsoft 同期ページ。4件とも開けており、記事の記述と一致する。
- 内部リンク: 3件すべて実在。
- 構造: 導入・見出し・表・まとめ・参考資料。広告なし。
- 備考: 本文は約2,056字で、目安の1,000〜1,800字を超える（後述「共通の備考」）。

### 3. 2026-12-15-iteration-154-desk-surface-repair.md

- 判定: **PASS**
- front matter: すべてあり、translation_key 一致、`post-51010.svg` 実在。
- 出典: IKEA「家具を長持ちさせる小さな一歩」、IKEA「組立て部品＆スペアパーツ」、コクヨ「お客様サポート」。3件とも開けており、記事の記述と一致する。
- 内部リンク: 3件すべて実在。
- 構造: 導入・見出し・表・まとめ・参考資料。広告なし。
- 備考: 本文は約1,688字で目安内。

### 4. 2026-12-15-iteration-155-desk-mold-condensation.md

- 判定: **PASS**
- front matter: すべてあり、translation_key 一致、`post-51011.svg` 実在。
- 出典: パナソニック「窓に結露ができる原因は？ 結露対策8選」、パナソニック「部屋のカビ対策ガイド」、旭化成ホームズ Asu-haus「結露が発生する原因とは？」。3件とも開けており、記事の記述と一致する。
- 内部リンク: 3件すべて実在。
- 構造: 導入・見出し・表・まとめ・参考資料。広告なし。
- 備考: 本文は約1,537字で目安内。

### 5. 2026-12-15-iteration-156-desk-monitor-arm-loose.md

- 判定: **PASS**
- front matter: すべてあり、translation_key 一致、`post-51012.svg` 実在。
- 出典:
  - Ergotron「Desk Monitor Arm With Heavy Duty Tilt」（888-45-418-W-00 rev. G）: PDFを取得・本文抽出して確認。「Weight Capacity: 28 - 42 lbs. (12.7 - 19 kg)」、「Recommend > 1" (25 mm) thick worksurface for minimum vibration」、リフトは「上がったままにならないときは強め、下がったままにならないときは弱める」、チルトは「ネジを外さない（外すと破損）」、VESA 75×75mm・100×100mm の記述が、いずれも記事と一致する。
  - OSHA「Computer Workstations eTool – Monitors」: 距離20〜40インチ（50〜100cm）、画面中心は目線より15〜20度下、上端は目線以下、チルト10〜20度以内の記述が記事と一致する。
- 内部リンク: モニターアーム・姿勢・映り込みの3件、すべて実在。
- 構造: 導入・見出し・表・まとめ・参考資料。広告なし。
- 備考: 本文は約1,564字で目安内。

### 6. 2026-12-15-iteration-157-desk-caster-stuck.md

- 判定: **PASS**
- front matter: すべてあり、translation_key 一致、`post-51013.svg` 実在。
- 出典: サンワダイレクト「チェア豆知識・よくある質問」（ナイロン＝硬く転がりが良い、ウレタン＝中間、ゴム＝柔らかく転がりにくいが安定、ゴミの巻き込み）、同「キャスターのお手入れ方法」（車軸への髪の毛の巻き込み、無理に引っ張ると削れる）、厚生労働省 テレワークガイドライン。Sanwa の2ページは文字コードの都合で表示が乱れたが、内容は記事の主張と一致する。3件とも開ける。
- 内部リンク: キャスター交換前チェック・床保護チェックリスト・在宅ワークの椅子の3件、すべて実在。
- 構造: 導入・見出し・表・まとめ・参考資料。広告なし。
- 備考: 本文は約1,755字で目安内。

### 7. 2026-12-15-iteration-158-desk-window-sunlight.md

- 判定: **PASS**
- front matter: すべてあり、translation_key 一致、`post-51014.svg` 実在。
- 出典: Apple「Maximizing Battery Life and Lifespan」（快適範囲16〜22℃、35℃超は容量を恒久的に損なう、高温時は80%で充電制限、iPhone/iPad/MacBook の温度範囲、ケースを外す）、Apple 102336（Macノートブックは周辺温度10〜35℃、車内に放置しない、通気を確保、ベッドの上で使わない）、Apple iPhoneユーザガイド「熱による充電制限について」（0〜35℃での充電、直射日光や晴れた日の車内を避ける、熱いときはケースを外す）。3件とも開けており、記事の記述と一致する。
- 内部リンク: 映り込み・照明・換気の3件、すべて実在。
- 構造: 導入・見出し・表・まとめ・参考資料。広告なし。
- 備考: 本文は約1,458字で目安内。

## 共通の備考（PASSを妨げない事項）

- **文字数**: 153 が約2,056字で目安の1,000〜1,800字を超える。`prompts/03-review.md` の PASS 条件には文字数が含まれず「おおむね」の目安のため PASS としたが、重複気味の説明を削る短縮を推奨する。
- **タイトル重複**: 対象7本のタイトルは `docs/_posts` 全体で一意。
- アフィリエイトリンク・PR表記・価格・在庫・ランキング・保証・未確認の体験談は、7本いずれにも見られない（`/sns-affiliate-loop/` はサイト内パスのみ）。

## 結果

| 記事 | 判定 |
| --- | --- |
| 2026-12-15-iteration-152-device-keyboard-wet.md | PASS（再レビュー） |
| 2026-12-15-iteration-153-device-smartphone-pc-transfer.md | PASS |
| 2026-12-15-iteration-154-desk-surface-repair.md | PASS |
| 2026-12-15-iteration-155-desk-mold-condensation.md | PASS |
| 2026-12-15-iteration-156-desk-monitor-arm-loose.md | PASS |
| 2026-12-15-iteration-157-desk-caster-stuck.md | PASS |
| 2026-12-15-iteration-158-desk-window-sunlight.md | PASS |

- PASS: 7本
- FAIL: 0本

152 は Lenovo の URL と帰属記述が削除され、残る3出典（Apple 102249・120854、Logitech）を開いて記述の一致を確認したため、再レビューで PASS とした。

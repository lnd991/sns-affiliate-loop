# 独立レビュー記録 — 2026-12-15 iteration 159–165（日本語記事7本）

生成担当とは別セッションの独立レビュー担当が、`prompts/03-review.md` と `docs/_data/editorial.yml` に従って判定した。記事本文は修正していない。

## 対象と方法

- 対象: `docs/_posts/2026-12-15-iteration-159-desk-summer-heat.md` 〜 `2026-12-15-iteration-165-learn-certificate-choice.md`
- 出典: `## 参考資料` の全URLを webfetch で実際に開き、記事の主要な主張と照合した（確認日 2026-12-15）。
- 内部リンク: `/sns-affiliate-loop/年/月/日/スラッグ/` を `docs/_posts/年-月-日-スラッグ.md` に突き合わせ、全リンクの存在を確認した。
- 画像: `docs/assets/img/` に `image` の実ファイルが存在することを確認した。
- タイトル重複: `docs/_posts` 全体の title を走査し、7本がいずれも他記事と重複しないことを確認した。
- 形式: `node scripts/check-posts.js` → `Checked 5302 posts, 6 categories. All checks passed.`

## 記事ごとの判定

### 1. 2026-12-15-iteration-159-desk-summer-heat.md

- 判定: **PASS**
- front matter: layout / title / description / category(desk) / translation_key（ファイル名と一致）/ date / image すべてあり。`post-51015.svg` 実在。
- 出典: Apple 102336（周辺温度10〜35℃、湿度0〜95%、通気、アクティビティモニタ、サードパーティ製アプリの注意を本文と一致して記載）、環境省 WBGT サイト（暑さ指数の5段階区分が一致）、環境省 熱中症対策（「室内でも温度を測りましょう」、エアコン使用と休憩・水分塩分補給）、厚生労働省 熱中症関連情報。4件とも開けて内容が裏付けられる。
- 内部リンク: 換気・冷却台・ノートPC熱対策の3件、すべて実在。
- 構造: 導入・見出し・表・まとめ・参考資料。広告/PR表記なし。捏造した価格・在庫・体験談なし。
- 備考: 本文は約2,480字で、目安の1,000〜1,800字を超える（後述「共通の備考」）。

### 2. 2026-12-15-iteration-160-desk-static-electricity.md

- 判定: **PASS**
- front matter: すべてあり、translation_key 一致、`post-51016.svg` 実在。
- 出典: ESD Association の ESD Overview / Part 2 / Part 3、気象庁 気象警報・注意報の種類。Part 2 で「帯電量は素材・接触分離の速さ・湿度などの影響を受ける」「潜在的な損傷が後から故障につながる」を、Part 3 で「歩行などで数千ボルトの帯電」「座って露出部品を扱うときはリストストラップ」「絶縁素材でなく導電性・静電拡散性の手袋」「低帯電で導電性・静電拡散性の包装」を確認。気象庁ページの乾燥注意報（火災・延焼）記述とも整合し、記事は「静電気の注意報ではない」と正しく限定している。4件とも開ける。
- 内部リンク: 加湿器・キーボード基板・ファンクリーナーの3件、すべて実在。
- 構造: 導入・見出し・表・まとめ・参考資料。広告なし。
- 備考: 本文は約3,550字で、7本中最長。目安を大きく超えるため、後述のとおり短縮を推奨。

### 3. 2026-12-15-iteration-161-network-provider-outage.md

- 判定: **PASS**
- front matter: すべてあり、translation_key 一致、`post-51017.svg` 実在。
- 出典: NTT東日本「故障・災害・地震について」、NTT西日本「工事・故障情報」、OCN「工事・故障情報」。NTT西日本ページには都道府県・市区町村・サービス選択と「工事・故障お知らせメール」、OCNページには「OCN以外の工事・故障情報リンク」としてNTT東日本・西日本・ドコモ・ひかりTVへのリンクがあることを実ページで確認。記事の記述と一致し、3件とも開ける。
- 内部リンク: Wi-Fi切断（iteration-147）、2.4/5GHz、光回線の3件、すべて実在。
- 構造: 導入・見出し・表・箇条書き・まとめ・参考資料。広告なし。
- 備考: 本文は約2,680字（目安超過）。

### 4. 2026-12-15-iteration-162-network-ip-not-assigned.md

- 判定: **PASS**
- front matter: すべてあり、translation_key 一致、`post-51018.svg` 実在。
- 出典: Microsoft Support「Fix Wi-Fi connection issues in Windows」（169.254.x.xはルーターからIPを取得できなかった意味、`ipconfig /release`→`/renew`、`netsh winsock reset`・`netsh int ip reset`・ネットワークリセット、30秒待つ再起動）、RFC 3927（169.254/16 のリンクローカルアドレス、同一リンク内のみ、転送されない）、RFC 2131（DHCP のクライアント・サーバー要求応答）。記事の主張はいずれもページ内容の範囲内で、誇張はない。3件とも開ける。
- 内部リンク: IP設計・DHCP予約・管理画面の3件、すべて実在。
- 構造: 導入・見出し・表・まとめ・参考資料。広告なし。
- 備考: 本文は約2,960字（目安超過）。

### 5. 2026-12-15-iteration-163-network-router-password.md

- 判定: **PASS**
- front matter: すべてあり、translation_key 一致、`post-51019.svg` 実在。
- 出典: 総務省 無線LANセキュリティページ（推測されにくいパスワード、ルーター設定の定期確認を含む5つのポイント）、IPA 不正ログイン対策特集ページ（「できるだけ長く・複雑で・使い回さない」）、IPA ネット接続製品ガイド（アカウント設定がある製品は購入後すぐ変更）。記事の引用はページ内容と一致。3件とも開ける。
- 内部リンク: Wi-Fiパスワード変更・家庭Wi-Fiセキュリティ・管理画面設定の3件、すべて実在。
- 構造: 導入・見出し・表・手順リスト・まとめ・参考資料。広告なし。
- 備考: 本文は約3,450字。目安を大きく超えるため短縮を推奨。

### 6. 2026-12-15-iteration-164-learn-book-vs-video.md

- 判定: **PASS**
- front matter: すべてあり、translation_key 一致、`post-51020.svg` 実在。
- 出典: 厚生労働省 教育訓練給付金（3種類、支給率・上限の違い、講座検索システム、ハローワーク受付）、Apple ブックユーザガイド「学習カードを使用する」（ハイライト・メモ・用語集を用語カード化）、YouTube ヘルプ「動画の設定を変更する」（再生方法のカスタマイズ・字幕・チャプター）、MIT OpenCourseWare（講義ノート・試験・動画を登録なしで公開）。4件とも開けて裏付けられる。
- 内部リンク: 電子書籍・動画編集リソース・再生速度の3件、すべて実在。
- 構造: 導入・見出し・表・まとめ・参考資料。広告なし。
- 備考: 本文は約3,230字（目安超過）。

### 7. 2026-12-15-iteration-165-learn-certificate-choice.md

- 判定: **PASS**
- front matter: すべてあり、translation_key 一致、`post-51021.svg` 実在。
- 出典: 厚生労働省 人材開発（ハロートレーニング・教育訓練給付金・特定支出控除の特例措置の案内を確認）、ハローワークインターネットサービス（教育訓練給付講座情報検索の導線を確認）、IPA ITパスポート試験（国家試験、CBT方式で随時実施、120分、四肢択一100問）。3件とも開けて裏付けられる。
- 内部リンク: オンライン講座選び・申込手続き・資格学習の進め方の3件、すべて実在。
- 構造: 導入・見出し・まとめ・参考資料。広告なし。
- 備考: 本文は約2,170字（目安超過）。

## 共通の備考（PASSを妨げない事項）

- **文字数**: 7本すべて、本文（参考資料・図を除く）が約2,170〜3,550字で、目安の1,000〜1,800字を超える。`prompts/03-review.md` の PASS 条件には文字数が含まれず、`prompts/02-draft.md` も「おおむね」の目安としているため判定は PASS としたが、160・163・164 は目安の約2倍で、段落の重複的な説明を削るか、後半（チェックリスト・手順の細部）を別記事に分ける短縮を推奨する。
- **タイトル重複**: 対象7本のタイトルは `docs/_posts` 全体で一意。なお、今回の対象外である既存記事4組（例: `2026-12-12-desk-monitor-riser-document-tray-checklist.md` と `2026-12-12-desk-monitor-riser-paper-tray-checklist.md`）に同一タイトルが存在する。本バッチとは無関係のため判定には含めないが、別途整理の余地がある。
- アフィリエイトリンク・PR表記・価格・在庫・ランキング・保証・未確認の体験談・統計値の捏造は、7本いずれにも見られない（`/sns-affiliate-loop/` はサイト内パスのみ）。

## 結果

| 記事 | 判定 |
| --- | --- |
| 2026-12-15-iteration-159-desk-summer-heat.md | PASS |
| 2026-12-15-iteration-160-desk-static-electricity.md | PASS |
| 2026-12-15-iteration-161-network-provider-outage.md | PASS |
| 2026-12-15-iteration-162-network-ip-not-assigned.md | PASS |
| 2026-12-15-iteration-163-network-router-password.md | PASS |
| 2026-12-15-iteration-164-learn-book-vs-video.md | PASS |
| 2026-12-15-iteration-165-learn-certificate-choice.md | PASS |

- PASS: 7本
- FAIL: 0本

出典・内部リンク・front matter・画像・構造はいずれも確認でき、FAIL はない。文字数超過は非拘束の改善提案として記録する。

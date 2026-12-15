# Group 6 独立レビュー（batch2 / 20本）

- レビュー日: 2026-12-15
- 対象: `REVIEW_GROUPS.md` の Group 6（20本）
- 方針: `LOOP.md` と `prompts/03-review.md` に従い、`docs/_data/editorial.yml` の現行設定（在宅ワーク・副業のデスク環境と学び）との適合を確認。記事は一切修正していない。
- 出典確認: 各記事の `## 参考資料` に記載された全URL（重複を除く51件）を実際に webfetch で開き、200応答と内容の一致を確認した。

## 機械チェック結果（20本共通）

- front matter: `layout` / `title` / `description` / `category` / `translation_key` / `date` / `image` すべて存在。`category` は editorial.yml の定義値（network / learn）。
- 画像: `image` の実ファイルが `docs/assets/img/` にすべて存在（post-52101.svg 〜 post-52120.svg）。
- 内部リンク: `/sns-affiliate-loop/YYYY/MM/DD/slug/` 形式の全リンクが `docs/_posts/YYYY-MM-DD-slug.md` として実在。
- 本文CJK文字数（front matter 除く・figure除く）: 1,119〜1,673字で全記事が1,000〜1,800字の範囲内。
- タイトル重複: 20本のいずれも既存記事と重複なし。
- 広告・PR: アフィリエイト／広告リンク・PR表記はなし（`/sns-affiliate-loop/` はサイト内パスのため除外）。
- 事実の捏造: 価格・在庫・ランキング・保証・体験談・統計値の未確認記載なし。数値・仕様は一次資料と一致。

## 記事別判定

1. **docs/_posts/2026-12-15-router-reconnects.md: PASS** — Microsoft（省電力設定・チャンネル・169.254.x.x）、Apple（SSID統一・チャンネル自動・2.4GHzは20MHz・DHCP1台）、総務省（5つのポイント）、RFC 2131（DHCPNAKで設定を取り直す）の記述が各出典と一致。
2. **docs/_posts/2026-12-15-mobile-router-reconnects.md: PASS** — 総務省・Microsoft・RFC 2131 の記述が一致。Pixelヘルプの「接続機器がないとバッテリー節約のためホットスポットが自動オフ」の記述も原文どおり。
3. **docs/_posts/2026-12-15-router-rollback.md: PASS** — Apple の「変更前にバックアップ」の助言、総務省の定期確認、RFC 6241 の candidate／confirmed commit／rollback-on-error の記述が一致。
4. **docs/_posts/2026-12-15-wifi-rollback.md: PASS** — Apple（バックアップと端末側「忘れる」）、Microsoft（既知のネットワーク削除・ネットワークリセット）、総務省の記述が一致。
5. **docs/_posts/2026-12-15-wired-lan-rollback.md: PASS** — Get-NetAdapter／Get-NetIPConfiguration -Detailed（DHCP状態）／Get-NetIPInterface／Set-NetIPInterface（引数なしは全インターフェース、メトリック指定でAutomaticMetric無効化、DHCPは再起動をまたいでアクティブストアに保持、-WhatIf対応）が公式ドキュメントと一致。
6. **docs/_posts/2026-12-15-online-course-keep-going.md: PASS** — Microsoft Learn（15分〜1時間のモジュール）、マナビDX、厚生労働省の教育訓練給付金（修了が条件）、学び直しガイドラインの記載が一致。
7. **docs/_posts/2026-12-15-video-editing-keep-going.md: PASS** — Blackmagic の無料トレーニング動画・プロジェクトファイル・無料版ソフト、マナビDX、教育訓練給付金の記述が一致。
8. **docs/_posts/2026-12-15-english-keep-going.md: PASS** — NHK語学（ラジオストリーミングは登録不要・無料、らじる★らじるは1週間聞き直し可）、文部科学省の外国語教育、英検Can-doの記述が一致。
9. **docs/_posts/2026-12-15-exam-keep-going.md: PASS** — IPA試験情報、Microsoft Learn、教育訓練給付金（ハローワーク申請）、マナパスの記述が一致。
10. **docs/_posts/2026-12-15-reading-keep-going.md: PASS** — Learning Scientists の spaced practice／retrieval practice、文部科学省の学習指導要領の記述が一致。
11. **docs/_posts/2026-12-15-online-course-record.md: PASS** — 国税庁No.2210（家事関連費は取引記録等に基づき区分できる部分のみ必要経費）、Googleデータエクスポート（アーカイブは約7日で期限切れ）、教育訓練給付金、マナパスの記述が一致。
12. **docs/_posts/2026-12-15-video-editing-record.md: PASS** — Final Cut Pro ガイドの「自動バックアップはライブラリのデータベース部分のみでメディアは含まない」「古いバックアップは数日で自動削除」を原文で確認し一致。ノート機能・ライブラリ復元のページも実在。
13. **docs/_posts/2026-12-15-english-record.md: PASS** — CEFR Table 2 の原文「It presents 34 scales of listening, reading, spoken interaction, spoken production and writing activities」を確認し「34の尺度」の記述が一致。ELP（言語パスポート・バイオグラフィー・Dossier の3部構成）も一致。
14. **docs/_posts/2026-12-15-exam-record.md: PASS** — IPAの過去問題、Ankiマニュアル（当日の統計は指標として不十分、開いたままのコピー・移動は破損原因、破損時は直近の自動バックアップから復元）の記述が一致。
15. **docs/_posts/2026-12-15-reading-record.md: PASS** — Learning Scientists の retrieval／spaced practice のブログ記事、文部科学省「図書館の振興」の記述が一致。
16. **docs/_posts/2026-12-15-online-course-before-start.md: PASS** — 消費者庁「特定商取引法ガイド 通信販売」（広告表示事項・返品ルール）、国民生活センターのビジネス講座注意喚起（Web会議勧誘・解約条件・総額確認）、教育訓練給付金の記述が一致。
17. **docs/_posts/2026-12-15-reading-before-start.md: PASS** — 文部科学省「図書館の振興」、国立国会図書館、文化庁「著作権施策に関する総合案内ページ」の記述が一致。
18. **docs/_posts/2026-12-15-note-before-start.md: PASS** — ノースカロライナ大学 Learning Center（概念学習では要点に集中、日付と題材名、1日以内の見直し）、Cornell LSC（手書きとデジタルの強みの違い、注釈ツールの能動利用と無意味なハイライトへの注意、スマホではなくPC・タブレット）の記述が一致。
19. **docs/_posts/2026-12-15-study-plan-before-start.md: PASS** — Google カレンダー ヘルプ（予定の作成・共有）、Microsoft Learn、厚生労働省テレワークガイドライン（別紙の作業環境チェックリスト）の記述が一致。
20. **docs/_posts/2026-12-15-focus-before-start.md: PASS** — Apple サポート「集中モードを設定する」、厚生労働省「健康づくりのための睡眠ガイド2023」、テレワークガイドラインの記述が一致。

## 総括

- PASS: 20 / FAIL: 0
- 修正が必要な記事はない。

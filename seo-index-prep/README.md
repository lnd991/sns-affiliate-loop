# インデックス促進の準備（調査のみ・実投稿／設定変更なし）

- 作成: 2026-12-16
- 目的: Search Console のサイトマップ取得失敗が続く場合に備え、URL検査の「インデックス登録をリクエスト」を1日10件ずつ回すための優先リストと確認結果を用意する。**リクエスト自体はまだ行っていない。**

## 生成物

| ファイル | 内容 |
|---|---|
| `priority-request-list.csv` | 優先順リスト（143件、1日10件×15日） |
| `priority-request-list.json` | 同内容＋件数・除外一覧 |
| `check-results.csv` | 全143URLの機械確認結果 |
| `request-log.csv` | リクエスト済み記録の雛形（`date,url,result,note`） |
| `build-index-request-list.js` | リスト生成（読み取り専用） |
| `check-index-list.js` | canonical / noindex / HTTP の機械確認（読み取り専用） |
| `sitemap.xml` | 確認時点の公開サイトマップのコピー（7,557URL） |

## 優先順（合計143件）

1. トップページ: 1件
2. ガイドページ: 7件（guide / start / tools / qa / open-business / about / glossary）
3. カテゴリ入口（6件）: desk / device / network / learn / business / ai
4. SNS 投稿済み・予定記事: 9件（投稿済み3件 → 予定6件のキュー順）
5. 購入・契約意図の高い記事: 120件（日本語記事で `affiliate: true` かつ `affiliate_advertiser` があるもの。新しい順、上位120件で打ち切り。日本語記事は合計約1,300件あるため、継続する場合は `PURCHASE_CAP` を上げて再生成する）

1日10件に区切ってある。Day1 = トップ＋ガイド7＋カテゴリ2、Day2 = カテゴリ残り4＋SNS投稿済み3＋SNS予定3、Day3 = SNS残り3＋購入意図7、以降は購入意図記事。

## 機械確認の結果（全143件）

各URLについて HTTPステータス、canonical の自己参照、`noindex`（meta robots / X-Robots-Tag）、サイトマップ掲載有無を自動確認した。

- **問題なし: 143 / 143**
  - 全て HTTP 200
  - canonical は全て自己参照
  - `noindex` は無し
  - 全て公開サイトマップに掲載済み

### 除外した2件（意図的なnoindex、リクエスト対象外）

| URL | 理由 |
|---|---|
| `/privacy.html` | `sitemap: false` で意図的に noindex（canonicalも無し）。初回確認で検出して除外 |
| `/terms.html` | 同上 |

※ 初回の生成では中国語版 `colored-pencil-checklist-zh` が日本語側に混入し HTTP 404 だった。言語サフィックス判定を修正し、サイトマップ掲載済みURLのみに絞ったため解消した。

## Bing Webmaster Tools

同じサイトマップをそのまま使える。

- `https://lnd991.github.io/sns-affiliate-loop/sitemap.xml` は Bingbot のUAでも HTTP 200、1,129,151バイト、`application/xml` で取得可能。
- `robots.txt` に `Sitemap:` 行があり、Bingも読み取る。
- リポジトリには既に IndexNow 用の仕組み（`scripts/indexnow.js`、`.github/workflows/indexnow.yml`。公開サイトマップのURLをIndexNowへ送信）がある。IndexNow の参加エンジンに Bing も含まれる。
- したがって、Bing側のプロパティで同じURLをサイトマップとして登録すればよい。サイト側の変更は不要。
- **今回はアカウント作成・設定変更・IndexNow実行はしていない。** サイトに Bing 用の検証メタタグは見当たらなかったため、登録時は Bing所有権確認の手順（HTMLファイル／メタタグ／DNSのいずれか）が別途必要。

## 次の手順（未実施）

1. `priority-request-list.csv` の上から1日10件ずつ、Search Console のURL検査で「インデックス登録をリクエスト」を実行する。
2. 結果を `request-log.csv` に `日付,URL,結果` で記録する。
3. 数日〜1週間後にインデックス登録範囲の推移を確認し、サイトマップのステータスも合わせて見る。
4. Bing に登録する場合は、プロパティ追加と所有権確認後に同じサイトマップURLを登録する。

## 制約の遵守

- 実投稿・設定変更はしていない。Search Console / Bing への送信もしていない。
- 既存の未コミット作業と別セッションの作業には触れていない。追加したのは `seo-index-prep/` の新規ファイルのみ。
- 機密情報は記録していない。

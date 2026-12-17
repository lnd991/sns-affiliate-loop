# Loop 試作ショートの受け取り口

Loop 側で試作した通常動画・ショートを、OpenCode で音声だけ付け直して確認するための受け取り用フォルダです。**ここに置かれたものは自動投稿しません。**

## 置き方

1. 動画ファイルをこのフォルダに置く。ファイル名は JSON の `video_file` と同じにする。
   - 例: `loop-short-001-wrist-rest.mp4`
2. 同じ ID の JSON（`loop-short-001-wrist-rest.json`）を更新する。
   - `status`: `awaiting-video` → `received`
   - `video_file`, `duration_sec`, `resolution`, `received_at` を実ファイルに合わせて記入する。
3. 元の音声・BGM・字幕の有無が分かる場合は `source_audio` に書く。

## JSON の項目

| 項目 | 内容 |
|---|---|
| `draft_id` | 試作ID（ファイル名と一致） |
| `source` | `loop` |
| `status` | `awaiting-video` / `received` / `redubbed` / `review` / `approved` / `rejected` / `posted` |
| `video_file` | 受け取った動画のパス |
| `duration_sec` / `resolution` | 実ファイルから確認した値 |
| `reference_article` | 参照した Loop Blog 記事 |
| `script` | 付け直す日本語ナレーション台本 |
| `candidate_title` / `candidate_description` | 候補（投稿は未決定） |
| `candidate_platforms` | 候補の投稿先 |
| `audio_plan` | 音声の付け直し方法 |
| `comparison_variants` | 比較する版 |
| `sakana_review` | Sakana に聞く点・回答 |
| `posting` | 実投稿の状態（承認前は `not-approved`） |

## 音声の付け直し（受け取り後）

1. `ffprobe` で尺・解像度・音声ストリームを確認する。
2. 元の音声を外す（映像は再エンコードせずコピー）。
3. 台本を日本語 TTS（`scripts/tts-haruka.ps1`、既定 Haruka）で WAV にする。
4. TTS が元の尺に収まるか確認する。超える場合は話速・間・文の分割で調整し、映像は切らない。
5. 次の2版を作る。
   - **A: TTS ナレーション版**（元 BGM があれば低音量で残す）
   - **B: 字幕中心＋BGMのみ版**（ナレーションなし）
6. 1080x1920 を維持し、ファイルは `sns-ops/inbox/loop/out/` に書き出す。

## 禁止事項

- 実投稿しない。投稿はユーザー承認後に、既存のガード付き経路（UTM・PR表記・商用開示・重複確認・ログ・音声OFF）で行う。
- 認証情報を記録・表示しない。
- 既存の未コミット作業や別セッションの動画生成に触れない。

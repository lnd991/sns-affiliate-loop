---
layout: post
title: "AIコーディングの間違いを見つける — 動くコードの誤りを差分とテストで洗い出す"
description: "AIコーディングツールが書いたコードは、動いても正しいとは限りません。疑う場所を決め、差分を読み、境界のテストを足し、依存と実行結果を確かめる手順を整理します。"
category: ai
translation_key: ai-coding-find-errors
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52200.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%82%AD%E3%83%BC%E3%83%9C%E3%83%BC%E3%83%89%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

AIコーディングツールが書いたコードは、エラーなく動くことがあります。しかし、動くことと正しいことは別です。条件が揃ったときだけ動く、危ない入力を受け付ける、テストが通るだけで中身を確かめていない、といった誤りは、実行しただけでは目立たないことがあります。GitHubの公式ドキュメントも、Copilotは間違えることのあるツールであり、提案を必ず検証し、実装前にコードを理解すること、機能だけでなくセキュリティや保守性も確認することを勧めています（確認日: 2026-12-15）。ここでは、AIの書いたコードから間違いを見つける順番を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AIコーディングの間違いは、疑う場所を決める、差分を読む、テストで突く、依存と実行を確かめるの順に見つける">
<defs><marker id="arr-ai-coding-find-errors" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 疑う場所</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-find-errors)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 差分を読む</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-find-errors)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. テストで突く</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-find-errors)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 依存と実行</text>
</svg>
<figcaption>見た目の自然さではなく、疑う場所・差分・テスト・実行結果の順で裏を取ります。</figcaption>
</figure>

## 動いても正しいとは限らない

生成AIは、それらしい形のコードを続けて出します。変数名も構文も自然なので、読んだだけでは誤りに気づきにくいのです。特に危ないのは、動くけれど意味が違うコードです。期待する動作を先に言葉とテストにしておくと、見た目の自然さから離れて判断できます。

## まず疑う場所を決める

全部を同じ熱心さで読むと疲れて、肝心の箇所を見落とします。次の症状から、見る場所を絞ります。

| 見かける症状 | よくある間違い | 確かめ方 |
| --- | --- | --- |
| 知らない関数・引数 | 古いAPIや存在しないライブラリ | 公式リファレンスで名前と引数を照合する |
| 端の入力で落ちる | 境界のずれ、空の配列やnull | 0件・1件・上限の入力で試す |
| エラーが出ずに止まる | 例外の握りつぶし、戻り値の無視 | 失敗する入力を与え、表に出るか見る |
| 動くが危ない | 入力の検証不足、秘密情報の直書き | 外部入力を逆にたどり、キーらしい文字列を検索する |
| テストは通る | 実装をなぞるだけのテスト | わざと誤りを入れ、テストが落ちるか確かめる |

## 差分を小さく読む

提案は一度にすべて受け入れず、差分で読みます。GitHubのドキュメントは、提案されたコードを実装前に理解し、機能・セキュリティ・可読性・保守性の観点で丁寧に確認することを勧めています。削除された行、外部への通信、ファイルの読み書き、入力の検証、追加された依存関係は、優先して見る価値があります。意味が分からない部分は、実行する前にAI自身に説明させます。権限や隔離実行を含む確認は[AIコーディングを安全に使う確認](/sns-affiliate-loop/2026/12/15/ai-coding-safety-check/)にまとめています。

## テストで境界と失敗を突く

まず、直したい不具合を短いテストで再現します。修正の前に失敗することを確認し、修正後に通ることを見ます。次に、正常系だけでなく、0件、1件、上限、空文字、null、権限のない入力のテストを足します。通るテストが増えても、実装をなぞるだけのテストは間違いを見逃します。わざと1行壊してテストが落ちるかを確かめると、テスト自体の弱さが分かります。

## 実行結果と依存関係を確かめる

コマンドを実行し、出た結果をそのまま記録します。OWASPのLLMアプリケーション向けTop 10は、AIの出力を検証せずに使うこと（LLM05）、AIに必要以上の権限を渡すこと（LLM06）、依存パッケージ経由のリスク（LLM03）を挙げています。追加されたライブラリは、名前が似た別物でないか、出所、ライセンス、更新状況を確認します。Anthropicのドキュメントも、承認する前に提案されたコードとコマンドを確認するのは利用者の責任だとしています。

## 見つけた間違いを記録して戻す

間違いを見つけたら、再現条件、期待した動作、実際の動作を1行ずつ残します。修正は小さく分けてコミットし、ブランチを切っておけば、おかしければ戻せます。どのAIに、どんな指示を出し、どのコマンドで確認したかも残すと、後で同じ失敗を避けられます。任せる範囲の考え方は[AIコーディングの使い分け](/sns-affiliate-loop/2026/12/15/ai-coding-when-to-use/)、作業全体の手順は[AIでコード・Webページを直すチェックリスト](/sns-affiliate-loop/2026/12/13/ai-coding-assistant-checklist/)も参考になります。

## まとめ

- 動くことと正しいことを分け、期待する動作を先にテストにする
- 存在しないAPI、境界、握りつぶした例外、入力の検証、薄いテストを疑う
- 差分を小さく読み、削除・通信・依存追加に目を向ける
- 追加された依存は出所とライセンスを確認し、コマンドは実行前に読む
- 見つけた誤りは再現条件つきで記録し、戻せる状態で直す

## 参考資料

- GitHub「Best practices for using GitHub Copilot」: [ページ](https://docs.github.com/en/copilot/using-github-copilot/best-practices-for-using-github-copilot) (確認日: 2026-12-15)
- OWASP「Top 10 for LLM Applications 2025」: [ページ](https://genai.owasp.org/llm-top-10/) (確認日: 2026-12-15)
- Anthropic「Claude Code Security」: [ページ](https://code.claude.com/docs/en/security) (確認日: 2026-12-15)

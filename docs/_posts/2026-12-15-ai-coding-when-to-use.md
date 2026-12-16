---
layout: post
title: "AIコーディングの使い分け — 任せる作業と、人が確認する作業"
description: "AIコーディングツールに任せていい作業と、人が確認する作業を、合否を確かめられるかどうかから整理します。補完・チャット・エージェントの選び方、依頼文に書く4点、出てきたコードを公開前に確認する順番もまとめます。"
category: ai
translation_key: ai-coding-when-to-use
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52185.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%82%AD%E3%83%BC%E3%83%9C%E3%83%BC%E3%83%89&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

AIコーディングツールは、コードの意味を聞く、エラーの原因を絞る、テストの下書きを作る、といった作業を速くします。一方で、設計の方針や公開の判断まで同じ調子で任せると、動いて見えるコードが後から問題になります。ここでは、在宅ワークや副業でホームページや小さなツールを触る人を想定し、AIに任せる作業と自分で確認する作業の分け方を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AIコーディングは、理解、下書き、テストでの確認、公開の判断の順に、任せる範囲から人の確認へ移る">
<defs><marker id="arrow-ai-coding-when-to-use" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 理解する</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-coding-when-to-use)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. 下書きする</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-coding-when-to-use)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. テストで確認</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-coding-when-to-use)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 公開を決める</text>
</svg>
<figcaption>左ほどAIに任せやすく、右ほど人が確かめる作業です。テストのように合否が返るものは、AIに走らせて繰り返させます。</figcaption>
</figure>

## 最初に「動かして確かめられるか」で分ける

AIが出したコードは、文章と違って実行して結果を確かめられます。テストやビルドのように合否が返る確認がある作業は、AIに任せて繰り返させやすい領域です。反対に、仕様の解釈、認証の設計、料金や契約に関わる判断は、正解を機械が返せないため、人が決めます。GitHubのCopilotに関する公式ドキュメントも、Copilotはテストや定型コードの作成、構文の修正、コードの説明に向く一方、自分の専門性の代わりにはならないと説明しています。

## AIコーディングが向く作業

- コードの説明: 知らない関数や設定ファイルを読む
- 小さな修正: エラーメッセージの原因を絞り、修正案を出す
- テストの下書き: 正常系と境界値を洗い出す
- 定型コード: 繰り返しの処理、正規表現、設定のひな形

いずれも、出たものを読んで確かめられる作業です。まずは[AIでコード・Webページを直すチェックリスト](/sns-affiliate-loop/2026/12/13/ai-coding-assistant-checklist/)の順番で、目的と触ってよい範囲を決めてから依頼すると安全です。

## 任せきりにしない作業

- 設計の決定: 何を作るか、どの構成にするか
- 認証・課金・個人情報の扱い
- 本番環境への反映、データの削除
- ライセンスや契約の判断

これらは、間違えたときに取り返すのが難しいか、正しさを自分で確かめにくい作業です。AIには案を比較させても、最後の選択は人が行います。任せる範囲の考え方は[AIに任せる仕事と任せない仕事の分け方](/sns-affiliate-loop/2026/12/15/iteration-185-ai-good-bad-tasks/)にまとめています。

## 道具（補完・チャット・エージェント）を使い分ける

同じAIコーディングでも、入力の補完、チャット、ファイルを編集するエージェントでは適した使い方が違います。GitHubのドキュメントでは、インライン補完は書いている途中の短いコードや定型処理に、チャットは「このコードの説明」「大きめのコードを出して直す」といった対話に向くと整理されています。エージェントに作業を任せるときは、触ってよいファイルと、確認してほしいコマンドを先に決めます。何を聞き、何を聞かないかの線引きは[AIチャットの使い分け](/sns-affiliate-loop/2026/12/15/ai-chat-when-to-use/)も参考になります。

## 依頼文に書く4点

1. 目的: 期待する動作と、完了の条件
2. 現状: 現在の動き、エラーメッセージ全文、再現手順
3. 制約: 触ってよいファイル、増やしてはいけないライブラリ
4. 確認方法: 実行してほしいテストやビルド

OpenAIのCodexのプロンプティングの案内も、ゴール、文脈、出力、境界（変えてはいけないこと）を伝えることを勧めています。AnthropicのClaude Codeのベストプラクティスも、AIがコードを読んでも分からない情報を伝えることと、合否が返る確認を与えることを重視しています。

## 出てきたコードを確認する順番

1. まず差分を読む（何を消し、何を足したか）
2. 小さく実行して、直したい症状が再現するか確かめる
3. テスト・lint・型チェックを走らせる
4. 元に戻せる状態（バックアップやコミット）を用意する
5. 公開後にも表示と動作を確認する

「テストが通った」と言われたときは、実行したコマンドと結果を出してもらいます。確認を自分で走らせるより、出力を読むほうが速い場合が多いからです。

## まとめ

- 合否を確かめられる作業（説明、小さな修正、テスト）はAIに向く
- 設計、認証、公開、契約の判断は人が行う
- 補完・チャット・エージェントは、任せたい粒度で選ぶ
- 目的・現状・制約・確認方法を依頼文に入れ、差分とテスト結果で確認する

この記事にはアフィリエイト広告を含みます。

## 参考資料

- GitHub「Best practices for using GitHub Copilot」: [ページ](https://docs.github.com/en/copilot/get-started/best-practices) (確認日: 2026-12-15)
- GitHub「Choosing the right AI tool for your task」: [ページ](https://docs.github.com/en/copilot/concepts/agent-capabilities/choosing-and-delegating-agent-work/ai-tools) (確認日: 2026-12-15)
- Anthropic「Best practices for Claude Code」: [ページ](https://code.claude.com/docs/en/best-practices) (確認日: 2026-12-15)
- OpenAI「Prompting」: [ページ](https://developers.openai.com/codex/prompting) (確認日: 2026-12-15)

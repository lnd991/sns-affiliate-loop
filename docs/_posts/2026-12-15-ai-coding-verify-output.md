---
layout: post
title: "AIコーディングの出力を検証する — 動く・正しい・安全を分けて確かめる手順"
description: "AIが生成したコードを、差分の読み方、隔離した環境での実行、テスト、依存パッケージの確認、戻し方の順に検証する手順を整理します。動いて見えるコードをそのまま公開しないためのチェック項目です。"
category: ai
translation_key: ai-coding-verify-output
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52180.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%82%AD%E3%83%BC%E3%83%9C%E3%83%BC%E3%83%89%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

AIが書いたコードは、多くの場合「動いてしまいます」。構文が通り、画面が表示され、エラーも出ない。しかし、動くこと、依頼した内容になっていること、安全であることは、それぞれ別の確認です。OWASPは、AIの出力を下流の仕組みに渡す前の検証不足を「Improper Output Handling」、もっともらしい誤情報とそれへの過信を「Misinformation」として挙げています。ここでは、在宅ワークや副業で小さなサイトやツールを直す人向けに、生成されたコードを公開前に確かめる順番を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AIが生成したコードは、差分を読む、隔離して実行、テストで固める、依存を確認、戻し方を残す順に検証する">
<defs><marker id="arr-ai-coding-verify-output" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="75" y="82" text-anchor="middle" fill="#ffffff" font-size="13">1. 差分を読む</text>
<path d="M145 75H155" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-verify-output)"/>
<rect x="160" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="225" y="82" text-anchor="middle" fill="#ffffff" font-size="13">2. 隔離して実行</text>
<path d="M295 75H305" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-verify-output)"/>
<rect x="310" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="375" y="82" text-anchor="middle" fill="#ffffff" font-size="13">3. テストで固める</text>
<path d="M445 75H455" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-verify-output)"/>
<rect x="460" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="525" y="82" text-anchor="middle" fill="#ffffff" font-size="13">4. 依存を確認</text>
<path d="M595 75H605" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-verify-output)"/>
<rect x="610" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="675" y="82" text-anchor="middle" fill="#ffffff" font-size="13">5. 戻し方を残す</text>
</svg>
<figcaption>確認は「差分を読む」から始め、最後に戻せる状態を残して終えます。</figcaption>
</figure>

## 動く・正しい・安全は別に確かめる

生成されたコードを見るとき、ひとつの確認で全部を済ませようとすると、どれかが抜けます。次の3つに分けて、それぞれ違う方法で確かめます。

| 見たいこと | よくある見落とし | 確かめ方 |
| --- | --- | --- |
| 動くか | エラーが出ないだけで成功と判断する | 同じ手順を再実行し、結果を自分で開いて見る |
| 正しいか | 依頼していない変更が混ざる | 差分を読み、要件と1行ずつ照合する |
| 安全か | 入力の検証や秘密情報の扱いが抜ける | 入力を疑い、認証情報と権限を確認する |

## まず差分を読む

コードをそのまま実行する前に、変更されたファイルの一覧と差分を読みます。見るのは、依頼していないファイルが変わっていないか、既存の設定や行が消えていないか、デバッグ用の出力やコメントアウトが残っていないか、APIキーやパスワードらしき文字列が入っていないか、です。差分が大きすぎて読めない場合は、一度にまとめて受け取らず、機能ごとに分けて依頼し直します。権限や秘密情報の扱いは[AIコーディングを安全に使う確認](/sns-affiliate-loop/2026/12/15/ai-coding-safety-check/)で詳しく扱っています。

## 隔離した場所で実行する

実行して確かめるときは、本番のデータベースや実際の顧客データにつながない場所を用意します。作業用のコピー、ダミーデータ、必要ならネットワークを切った環境です。削除や上書きをするコマンドは、そのまま実行せず、何が消えるかを先に表示させるか、バックアップを取ってから動かします。「エラーが出なかった」ことは、正しく動いた証拠にはなりません。出力された結果を自分で開いて確かめます。

## テストは「失敗すること」を確かめる

AIにテストも書かせると、実装に合わせただけのテストができあがることがあります。中身が空でも通るテストや、常に同じ答えを返すテストは、安心の材料になりません。正常な入力だけでなく、空の値、異常な値、境界の値、権限がない場合も書かせ、わざと実装を壊してテストが失敗することを一度確認します。カバレッジの数字だけを見て、確認を終えないようにします。

## 依存パッケージは存在と出所を確かめる

AIは、実在しないパッケージ名を、実在するものと同じ調子で提案することがあります。OWASPも、こうした見せかけの名前を狙って悪意あるパッケージが公開される危険を説明しています。追加を指示されたパッケージは、公式のレジストリで名前、作者、ライセンス、更新履歴を確認し、lockファイルに記録された版と食い違わないかを見ます。出典の確認全般は[AIチャットの出力を検証する](/sns-affiliate-loop/2026/12/15/ai-chat-verify-output/)も参考になります。

## 戻せる状態で受け入れる

最後に、問題が見つかったときに戻せるようにします。変更は機能ごとにコミットを分け、依頼した文章と返ってきたコードを記録しておきます。戻す手順を一度試してから次に進むと、安心して修正できます。細かいチェック項目は[AIでコード・Webページを直すチェックリスト](/sns-affiliate-loop/2026/12/13/ai-coding-assistant-checklist/)にまとめています。

## まとめ

- AIのコードは「動く」「正しい」「安全」を分けて確かめる
- 実行は隔離した場所で行い、テストは失敗することまで確認する
- 依存パッケージの存在と出所を公式レジストリで確かめ、戻し方を残す

## 参考資料

- OWASP「LLM05:2025 Improper Output Handling」: [ページ](https://genai.owasp.org/llmrisk/llm052025-improper-output-handling/) (確認日: 2026-12-15)
- OWASP「LLM09:2025 Misinformation」: [ページ](https://genai.owasp.org/llmrisk/llm092025-misinformation/) (確認日: 2026-12-15)
- GitHub Docs「Application card: GitHub Copilot inline suggestions」: [ページ](https://docs.github.com/en/copilot/responsible-use-of-github-copilot-features/responsible-use-of-github-copilot-code-completion) (確認日: 2026-12-15)

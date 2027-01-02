---
layout: post
title: "秘密情報は先に外す：AIコーディングへ渡すデータの整理"
description: "AIコーディングツールにコードやエラーを渡す前に、目的と完了条件を1つに絞り、関係するファイルだけを選び、秘密情報を除き、再現できる形に整えて、最後に差分とテストで確かめる手順を整理します。"
category: ai
translation_key: ai-coding-data-prep
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52190.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%82%AD%E3%83%BC%E3%83%9C%E3%83%BC%E3%83%89&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

AIコーディングでは、指示文のうまさよりも、渡すデータの状態で結果が変わります。関係のないファイルや古いエラー、本番の秘密情報まで渡すと、回答がそれるうえ確認の手間も増えます。GitHub の Copilot の公式ドキュメントも、関連するファイルを開いて無関係なファイルを閉じることや、具体例を渡すことを勧めています。コードを渡す前に整える順番を5つに分けてまとめます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AIコーディングに渡すデータは、目的、関連コード、秘密情報の除去、再現できる形、検証の順に整える">
<defs><marker id="arr-ai-coding-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="73" text-anchor="middle" fill="#ffffff" font-size="14">目的</text>
<text x="80" y="92" text-anchor="middle" fill="#c7d2fe" font-size="12">完了条件を決める</text>
<path d="M150 75H168" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-data-prep)"/>
<rect x="170" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="240" y="73" text-anchor="middle" fill="#ffffff" font-size="14">関連コード</text>
<text x="240" y="92" text-anchor="middle" fill="#c7d2fe" font-size="12">絞って渡す</text>
<path d="M310 75H328" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-data-prep)"/>
<rect x="330" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="400" y="73" text-anchor="middle" fill="#ffffff" font-size="14">秘密情報</text>
<text x="400" y="92" text-anchor="middle" fill="#c7d2fe" font-size="12">先に除く</text>
<path d="M470 75H488" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-data-prep)"/>
<rect x="490" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="560" y="73" text-anchor="middle" fill="#ffffff" font-size="14">形をそろえる</text>
<text x="560" y="92" text-anchor="middle" fill="#c7d2fe" font-size="12">再現できる最小の形</text>
<path d="M630 75H648" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-data-prep)"/>
<rect x="650" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="720" y="73" text-anchor="middle" fill="#ffffff" font-size="14">検証</text>
<text x="720" y="92" text-anchor="middle" fill="#c7d2fe" font-size="12">差分とテスト</text>
</svg>
<figcaption>目的を決めてからコードを選び、秘密情報を除いて形をそろえ、最後に差分とテストで確かめます。</figcaption>
</figure>

## 目的と「完了の形」を1文で決める

直したいことを1つに絞ります。あいまいな「ログインのバグを直して」ではなく、「セッション切れのあとログインに失敗する。src/auth/ のトークン更新を確認し、失敗するテストを1つ書いてから直して」のように、対象・症状・完了条件を書きます。Claude Code の公式ガイドも、ファイル名・症状・「直った」と判断する条件を先に伝えることを勧めています。出力の形（差分だけ、テスト込み）も決めておくと確認が楽になります。前提の渡し方は[AIに前提を共有する頼み方](/sns-affiliate-loop/2026/12/15/iteration-183-ai-share-context/)も参考になります。

## 関係するファイルだけを渡す

リポジトリ全体ではなく、今回の変更に関係するファイルに絞ります。GitHub のドキュメントでは、補完を使うときに「関連するファイルを開き、無関係なファイルを閉じる」ことが勧められています。チャットでは @ でファイルを指定する、設定ファイルだけを渡す、といった選び方もできます。探索、修正、テストの順に依頼を分けると、途中で文脈が混ざりにくくなります。渡す情報を絞る考え方は[AIチャットに渡すデータの整理](/sns-affiliate-loop/2026/12/15/ai-chat-data-prep/)にも通じます。

## 秘密情報と個人情報を先に除く

コードを渡す前に、.env、APIキー、接続文字列、顧客情報を含むログが混ざっていないか確認します。値はダミーに置き換え、最小の再現コードにします。OWASP の LLM アプリケーション向け Top 10 でも、機密情報の漏えい（LLM02）とプロンプトインジェクション（LLM01）が挙げられています。外部から取り込んだ README やコードには AI への指示文が混ざることがあるため、渡した内容は「データ」として扱い、そのまま実行させないようにします。

## 再現できる最小の形にそろえる

エラーを相談するときは、動く最小のコードと、省略していないエラーメッセージを渡します。次の項目を表にまとめてから貼ると漏れに気づけます。

| 渡す情報 | 例 | なぜ必要か |
| --- | --- | --- |
| 目的と完了条件 | 合計金額の1円のずれを直す | 何を直す話かぶれない |
| 再現手順 | 実行したコマンドと入力データ | 症状を同じ条件で試せる |
| 完全なエラー | スタックトレース全体 | 推測の手間を減らす |
| 期待値と実際の値 | 期待 1200 円、実際 1199 円 | 比較の基準ができる |
| 環境 | OS、言語のバージョン、パッケージ管理 | 互換性を切り分けられる |
| 試したこと | 変更した設定と結果 | 同じ試行を繰り返さない |

## 返ってきた差分をテストで確かめる

返ってきたコードは差分を読み、テスト・型チェック・lint を実行して確かめます。Claude Code のガイドでは、AI が自分で合否を判断できるチェック（テストやビルドの終了コード）を用意することが勧められています。「テストはすべて通りました」という言葉だけでなく、実行したコマンドと出力を出してもらうと確認が早くなります。別の作業に移るときは新しい会話を始めるか /clear で文脈を切り替え、何を渡して何が返ったかを短く記録します。任せる範囲の考え方は[AIコーディングの使い分け](/sns-affiliate-loop/2026/12/15/ai-coding-when-to-use/)で整理しています。

## まとめ

- 目的・対象・完了条件を1文に絞ってから渡す
- 関係するファイルだけを開き、無関係なものは閉じる
- 秘密情報・個人情報はダミーに置き換えて除く
- エラーは省略せず、再現手順と期待値・実際の値を添える
- 返答は差分・テスト・実行結果で確かめる

## あわせて読みたい

- [音声・資料・参加者名、AI議事録に渡すデータを先にそろえる](/sns-affiliate-loop/2026/12/15/ai-minutes-data-prep/)
- [AI翻訳の精度を落とさない、原文・用語・記号の整え方](/sns-affiliate-loop/2026/12/15/ai-translation-data-prep/)
- [素材・形式・権利の順に整える、AI画像生成へのデータ準備](/sns-affiliate-loop/2026/12/15/ai-image-data-prep/)

## 参考資料

- GitHub Docs「Best practices for using GitHub Copilot」: [ページ](https://docs.github.com/en/copilot/using-github-copilot/best-practices-for-using-github-copilot) (確認日: 2026-12-15)
- GitHub Docs「Prompt engineering for GitHub Copilot」: [ページ](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering) (確認日: 2026-12-15)
- Anthropic「Best practices for Claude Code」: [ページ](https://code.claude.com/docs/en/best-practices) (確認日: 2026-12-15)
- OWASP「LLM Top 10」: [ページ](https://genai.owasp.org/llm-top-10/) (確認日: 2026-12-15)

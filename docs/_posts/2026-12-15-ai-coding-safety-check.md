---
layout: post
title: "AIコーディングを安全に使う確認 — 権限・差分・隔離実行・巻き戻しの順に見る"
description: "AIコーディングツールにコードを書かせる前後で、与える権限、秘密情報、差分の読み方、隔離した場所での実行、依存関係、戻し方を順に確認する手順を整理します。"
category: ai
translation_key: ai-coding-safety-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52175.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%82%AD%E3%83%BC%E3%83%9C%E3%83%BC%E3%83%89%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

AIコーディングツールは、ファイルを直接編集し、コマンドを実行し、パッケージを追加するところまで進めることがあります。便利な反面、確認を省くと、消してはいけない設定が消えたり、認証情報が外に出たり、動いて見えるだけで危ないコードが残ったりします。ここでは、在宅ワークや副業で小さなサイトやツールを触る人向けに、頼む前と受け取った後で見るポイントを順番に整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AIコーディングの安全確認は、権限を絞る、差分を読む、隔離して試す、戻し方を残すの順に行う">
<defs><marker id="arr-ai-coding-safety-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 権限を絞る</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-safety-check)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 差分を読む</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-safety-check)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 隔離して試す</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-coding-safety-check)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 戻し方を残す</text>
</svg>
<figcaption>書かせる前に権限を絞り、受け取ったら差分を読み、実行は隔離した場所で確かめ、戻せる状態を残します。</figcaption>
</figure>

## 1. 触ってよい範囲と権限を先に決める

ファイルを編集させる前に、作業ディレクトリと触ってよいファイルを決めます。AnthropicのClaude Codeのドキュメントでは、手動モードは読み取り専用から始まり、ファイル編集やコマンド実行の前に承認を求めること、作業フォルダの外への読み書きは確認が入ることが説明されています。ただし境界は確認プロンプトで、承認したシェルコマンドはユーザー権限で動ける範囲に書き込めるため、コマンド単位で中身を見ます。Gitの履歴や変更前のコピーを残し、MCPサーバーのように外部ツールへつながる設定は、出所が分かるものだけを使います。

## 2. 秘密情報は渡す前に外す

APIキー、パスワード、顧客情報、社内URLは、コードやエラーログに紛れて入りがちです。IPAの「AI利用者のためのセキュリティ豆知識」も、クラウドAIに営業秘密を教えないことを対策の最初に挙げています。貼り付ける前にキーらしき文字列を検索して伏せ、設定ファイルはサンプル値に置き換えます。渡す情報の整理は[AIコーディングに渡すデータの整理](/sns-affiliate-loop/2026/12/15/ai-coding-data-prep/)も参考にしてください。

## 3. 出てきたコードは差分で読む

GitHubの公式ドキュメントも、Copilotの提案は必ず検証し、実装前にコードを理解すること、機能だけでなくセキュリティや保守性も確認することを勧めています。差分表示を開き、次の場所を優先して見ます。

| 見る場所 | 確認すること |
| --- | --- |
| 削除された行 | 必要な設定や処理が消えていないか |
| 外部への通信 | 見覚えのないURLや送信処理がないか |
| ファイルの読み書き | 作業フォルダの外を触っていないか |
| 動的実行 | eval や文字列からのコマンド実行がないか |
| 依存パッケージ | 追加されたライブラリの出所と目的 |

OWASPのLLMアプリケーション向けTop 10も、AIの出力を検証せずに使うこと（LLM05）、AIに必要以上の権限を渡すこと（LLM06）、依存パッケージ経由のリスク（LLM03）を挙げています。意味が分からない部分は、実行する前にAI自身に説明させます。

## 4. 実行は隔離した場所で確かめる

テスト、lint、型チェックなど、合否が自動で出る確認を用意し、実行したコマンドと結果を記録します。データベースや外部サービスにつながるコードは、仮のデータや隔離された環境で先に試します。Anthropicのドキュメントも、信頼できない内容をそのまま渡さないこと、重要なファイルへの変更を確認すること、スクリプトは仮想マシンで動かすことを勧めています。sandbox（ファイルやネットワークへのアクセスを制限する実行環境）が使えるなら、有効にしてから試します。

## 5. 依存関係とライセンスを確認する

追加されたライブラリは、名前が似た別物でないか、出所、ライセンス、更新状況を確認します。GitHubのドキュメントは、lintやコードスキャン、IPスキャンなどのツールで確認を自動化できること、既存の公開コードとの類似も確認できることを挙げています。公開コードに似た提案を受け入れるかどうかは、プロジェクトの方針を決めてから判断します。

## 6. 戻せる状態を残してから反映する

変更は小さく分けてコミットし、ブランチを切っておきます。問題があれば履歴から戻し、何を戻したかを記録します。誰がどのAIに何を頼み、どのコマンドで確認したかを残しておくと、後から原因を追えます。任せる範囲の考え方は[AIコーディングの使い分け](/sns-affiliate-loop/2026/12/15/ai-coding-when-to-use/)、作業全体の手順は[AIでコード・Webページを直すチェックリスト](/sns-affiliate-loop/2026/12/13/ai-coding-assistant-checklist/)も参考になります。

## まとめ

- 作業フォルダと権限を絞り、承認するコマンドは中身を見る
- 秘密情報は渡す前に外す
- 提案は差分で読み、削除・通信・動的実行・依存追加に注目する
- テストと隔離環境で確かめ、コマンドと結果を記録する
- 小さくコミットし、戻し方を用意してから反映する

## 参考資料

- GitHub「Best practices for using GitHub Copilot」: [ページ](https://docs.github.com/en/copilot/using-github-copilot/best-practices-for-using-github-copilot) (確認日: 2026-12-15)
- OWASP「Top 10 for LLM Applications 2025」: [ページ](https://genai.owasp.org/llm-top-10/) (確認日: 2026-12-15)
- IPA「AI利用者のためのセキュリティ豆知識」: [ページ](https://www.ipa.go.jp/digital/ai/security/ai_security_tips.html) (確認日: 2026-12-15)
- Anthropic「Claude Code Security」: [ページ](https://code.claude.com/docs/en/security) (確認日: 2026-12-15)

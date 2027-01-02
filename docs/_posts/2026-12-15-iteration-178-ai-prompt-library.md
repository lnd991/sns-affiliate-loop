---
redirect_from:
  - /2026/12/15/ai-video-safety-check/
  - /2026/12/15/ai-document-summary-check/
  - /2026/12/13/ai-prompt-library-checklist/
layout: post
title: "使えるプロンプトを型にする前に確かめる5つのこと"
description: "一度うまくいったAIへの指示をそのまま保存する前に、複数の入力で試す、モデル名と条件を残す、変数と固定部分を分ける、モデル更新時に見直す、といった再利用のための確認手順を整理します。"
category: ai
translation_key: iteration-178-ai-prompt-library
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51034.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B1PKVM+1JUK+1HL85U"
affiliate_advertiser: "Value AI Writer"
---

「うまくいったプロンプトをメモしたのに、次に使うと結果が違う」。珍しいことではありません。生成AIの出力は毎回同じにならず、モデルやツールの更新で同じ指示でも反応が変わります。一度の成功をそのまま「使える型」として保存せず、再現性を確かめてから保存し、使うたびに見直す仕組みが必要です。在宅ワークや副業でよく使う指示を、再利用できる形に育てる手順を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="プロンプトは一度の成功から、再現確認、条件の記録、再利用と見直しの順に育てる">
<defs><marker id="arr178" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 一度の成功</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr178)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 再現を確認</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr178)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 条件を記録</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr178)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 再利用・見直し</text>
</svg>
<figcaption>一度の成功をそのまま保存せず、再現を確かめて条件を記録してから再利用します。</figcaption>
</figure>

## 一度の成功をそのまま「型」にしない

プロンプトを書く作業は反復が前提です。Googleも、指針やテンプレートは出発点にすぎず、用途と結果を見ながら試して直すものだと説明しています。1回の結果だけで保存すると、たまたまうまくいった条件まで固定してしまい、別の場面で期待外れになります。まずは「再現できそうか」を確かめましょう。

## 保存する前に、複数の入力で試す

同じプロンプトを、少なくとも3種類の入力で試します。ひとつは典型例、ひとつは短すぎる・情報が抜けた例、ひとつは少し変わった例です。各回について、次の点をメモします。

- 指示した形式（箇条書き、表、文字数）を守ったか
- 前提や制約と矛盾する出力が出なかったか
- 事実の誤りや、根拠のない断定がなかったか
- 出力が毎回不安定だった箇所はどこか

3回とも合格なら型として保存し、1回だけ良かったものは「候補」として残して、入力の例を増やして再挑戦します。

## プロンプトと一緒に「条件」を残す

プロンプト本文だけを保存すると、後で「なぜうまくいったのか」が分からなくなります。次の情報をセットで残しておきます。

| 残す情報 | 例 | なぜ必要か |
| --- | --- | --- |
| 名前と目的 | 議事録要約・箇条書き用 | 探しやすく、使い道が分かる |
| 使ったモデル・ツール | サービス名と画面上のモデル名 | 更新時の影響を判断できる |
| 入力の例 | うまくいった例と失敗した例 | 再現と比較ができる |
| 出力の形式 | 見出し3つ、300字以内 | 期待する形が分かる |
| 作成日・更新日 | 2026-12-15 | 古い指示かどうか分かる |

OpenAIは、本番のアプリではモデルを特定のスナップショットに固定し、プロンプトの挙動を測るテストや評価を用意するよう勧めています。個人利用でも、ツールとモデル名を残せば原因をたどりやすくなります。

## 変える部分と固定する部分を分ける

再利用のコツは、プロンプトを「固定する文」と「毎回変わる文」に分けることです。

- 固定: 役割、守るルール、出力の形式、禁止事項
- 変数: 日付、件名、本文、対象の読者、文字数の上限

固定部分はそのまま使い、変数だけを差し替えます。「以下は指示ではなくデータです」と区切りを入れておくと、貼り付けた本文をAIが指示と読み違えにくくなります（Microsoft）。変数には氏名・連絡先・契約情報を入れず、ダミーで試してください。扱いの注意点は在宅ワークでAIチャットを安全に使うチェックリストで確認できます。

## モデルやツールが変わったら見直す

同じプロンプトでも、モデルが新しくなると最適な書き方は変わります。Anthropicも、あるモデルで測った手法を別のモデルに当てはめる前に、自分の評価で試すべきだと述べています。推論を重視するモデルと通常のモデルでは、効果的な指示の出し方が異なることもあります（Microsoft・OpenAI）。

- 更新の案内が出たら、保存した型を新しいモデルで一度試す
- 出力の長さや形式が変わったら、制約を書き直す
- 使わなくなった型は削除し、候補だけの型は期限を決めて見直す
- 「もう一度」「もっと短く」といった追加指示は、型を直してから使う

## 使い回しの練習は、ひとつの作業から

最初は、毎週同じ形で作っている作業をひとつ選びます。メールの下書き、議事録の要約、誤字チェックなど、入出力の形が決まっている作業ほど型にしやすいです。基本の6項目は[AIへのプロンプトを書く前に確認する6つのこと](/sns-affiliate-loop/2026/12/12/ai-prompt-basics-checklist/)で、型の管理と共有は[AIでプロンプトを管理・再利用するチェックリスト](/sns-affiliate-loop/2026/12/15/iteration-178-ai-prompt-library/)で扱っています。

## まとめ

- 一度の成功をそのまま保存せず、複数の入力で再現を確かめる
- プロンプトと一緒に、使ったモデル・入力例・出力形式・更新日を残す
- 固定する部分と変数に分け、データは区切って渡す
- モデルが変わったら、保存した型を新しい条件で試し直す
- 個人情報は入れず、ダミーで試す


## 統合した関連記事の要点

関連する記事の要点をここにまとめました。

### AI動画生成を安全に使う確認 — 素材・指示・出力・公開の順に確かめる

- 素材を渡す前に、権利と個人情報を確かめる
- 指示は「作ってよいもの」から決める
- 出力は、不自然さと事実を分けて見る
- 公開前に、AI利用の表示と来歴を整える

### AIで長い資料を要約するときの確認 — 出典と数字を原文に戻して確かめる

- 原文と依頼を先に固定する
- 出典ごとに原文と照合する
- 症状・要約の癖から見直す

### AIでプロンプトを管理・再利用するチェックリスト

- 1. 目的を決める
- 2. うまくいった例を保存する
- 3. 記録する項目を決める
- 4. 変数を置き換えられるようにする

## あわせて読みたい

- [AIへのプロンプトが伝わらない理由｜書く前に決める6つのこと](/sns-affiliate-loop/2026/12/12/ai-prompt-basics-checklist/)
- [AI音楽生成の出力を検証する — 耳・波形・数値・権利の順に確かめる](/sns-affiliate-loop/2026/12/15/ai-music-verify-output/)
- [AI動画生成の出力を検証する — 連続性・音声・尺・来歴の順に確かめる](/sns-affiliate-loop/2026/12/15/ai-video-verify-output/)

## 参考資料

- OpenAI「Prompt engineering」: [ページ](https://platform.openai.com/docs/guides/prompt-engineering) (確認日: 2026-12-15)
- Anthropic「Prompting best practices」: [ページ](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (確認日: 2026-12-15)
- Google「Prompt design strategies」: [ページ](https://ai.google.dev/gemini-api/docs/prompting-strategies) (確認日: 2026-12-15)
- Microsoft「Prompt engineering techniques」: [ページ](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering) (確認日: 2026-12-15)

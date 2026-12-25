---
layout: post
title: "AIチャットを安全に使う確認 — 返答・リンク・添付をそのまま実行しない"
description: "AIチャットの返答に含まれるリンク、コード、添付、外部から読み込んだ文章を、そのまま信じたり実行したりしないための確認手順を整理します。"
category: ai
translation_key: ai-chat-safety-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52171.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

AIチャットの返答には、リンク、コード、実行コマンド、ファイル作成の手順まで含まれることがあります。内容が誤っていたり、思わぬ結果を招いたりする可能性もあるため、使う前の確認を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AIチャットの返答は、読む、確かめる、実行しない、記録するの順に扱う">
<defs><marker id="arr-ai-chat-safety-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 読む</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-chat-safety-check)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 確かめる</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-chat-safety-check)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 実行しない</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-chat-safety-check)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 記録する</text>
</svg>
<figcaption>返答は提案として受け取り、使う前に確かめます。</figcaption>
</figure>

## 返答は「提案」として読む

AIは、もっともらしい言い方で間違えることがあります。金額、日付、固有名詞、法制度、医療や安全に関わる内容は、公式サイトや一次資料で裏取りしてから使います。根拠が示されていても、リンク先を確認するまでは根拠として扱いません。提出・公開・意思決定は自分の確認を挟みます。

## リンクは開く前に行き先を見る

返答のリンクは、表示された文字と実際のURLが一致するとは限りません。短縮URL、ログインを求めるページ、見覚えのない配布サイトに注意します。開いた後も、ID・パスワード・カード情報は入力しません。AIが示したページでも、公式サイトを自分で検索して開くほうが安全です。

## 添付・コード・コマンドはそのまま実行しない

AIが生成したコードやコマンドは、中身を読んでから実行します。削除・上書き・外部送信・管理者権限の操作がないか確認します。分からないときは、実行せずに質問する、仮のデータで試す、確認できる環境に限る、といった選択肢を取ります。ダウンロードしたファイルは、拡張子と作成元も確認します。

## 外部の文章を読ませたときは「命令」を疑う

OWASPは、ウェブサイトやファイルなど外部入力から起きる「間接的なプロンプトインジェクション」を挙げています。ページやPDFの中に、AIへの指示が隠れていることがあるためです。要約を頼んだのに別のリンクを開こうとしたり、情報を書き出そうとしたりしたら、止めて確認します。外部の文章はデータとして扱います。OWASPは、外部から読み込んだ文章を信頼できないデータとして明確に分離し、送金・削除・公開など高リスクの操作には人間の承認を置き、AIへ与える権限を業務に必要な最小限に抑える対策を挙げています。

## 渡す情報は絞り、事故のときは記録する

個人情報保護委員会は、生成AIサービスの利用に関する注意喚起等を公表しています。氏名、連絡先、契約情報、認証情報、未公開の資料は、必要性を確かめてから渡します。渡す前の整理は[AIチャットに渡すデータの整理](/sns-affiliate-loop/2026/12/15/ai-chat-data-prep/)や[AIチャットを安全に使うチェックリスト](/sns-affiliate-loop/2026/12/13/ai-chat-work-safety-checklist/)が参考になります。IPAの「AI利用者のためのセキュリティ豆知識」も、クラウドAIへの営業秘密の入力制限、AIブラウザの社内外での使い分け、RAG利用時のデータ混合への注意を挙げ、個人情報保護委員会は生成AIサービスへ入力する個人情報の取扱いについて注意喚起しており、契約情報や認証情報は必要性を確認して扱います。

誤って情報を入力した、怪しいリンクを開いた、コードを実行した場合は、会話を保存し、経緯をメモします。パスワードやAPIキーを変更し、管理者に報告します。共有の前に[AIとの会話を共有する前の確認](/sns-affiliate-loop/2026/12/15/ai-chat-sharing-check/)も確認してください。

## まとめ

- 返答は提案として扱い、事実は公式情報で確かめる
- リンクは行き先を見て開き、認証情報は入力しない
- コードやコマンドは読んでから実行する
- 外部の文章に含まれる命令を疑う
- 事故のときは、記録・変更・報告を行う

## 参考資料

- 個人情報保護委員会「生成AIサービスの利用に関する注意喚起等について」: [ページ](https://www.ppc.go.jp/news/careful_information/230602_AI_utilize_alert/) (確認日: 2026-12-15)
- OWASP「LLM01:2025 Prompt Injection」: [ページ](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) (確認日: 2026-12-15)
- IPA「AI利用者のためのセキュリティ豆知識」: [ページ](https://www.ipa.go.jp/digital/ai/security/ai_security_tips.html) (確認日: 2026-12-15)

---
layout: post
title: "AI画像生成に渡すデータの整理 — 素材・形式・権利・記録の順にそろえる"
description: "AI画像生成に参照画像や素材を渡す前に、用途と出力形式の決定、素材の役割分け、ファイル形式・サイズの統一、権利と個人情報の確認、生成記録の残し方を整理します。"
category: ai
translation_key: ai-image-data-prep
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52187.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%A2%E3%83%8B%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

AI画像生成は、プロンプトだけを渡すものではありません。既存の写真の編集や、人物・商品の参照画像の組み合わせなど、手元の素材を入力にする場面が増えています。素材の名前や形式がばらばらだと、どの画像が何の役割か分からず、作り直しが増えます。渡す前にデータを「用途と出力・素材の役割・形式とサイズ・権利と記録」の四つに分けて整理する手順をまとめます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="画像生成に渡すデータの整理は、用途と出力、素材の役割、形式とサイズ、権利と記録の順に進める">
<defs><marker id="arraidataprep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 用途と出力</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 素材の役割</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 形式とサイズ</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 権利と記録</text>
</svg>
<figcaption>用途を決めてから素材を選び、形式を整えたうえで、権利の確認と記録までを一組にします。</figcaption>
</figure>

## 用途と出力形式を先に決める

最初に、画像を何に使うかを決めます。ブログのアイキャッチ、資料の挿絵、SNS投稿、商品の切り抜きでは、必要な縦横比も解像度も違います。OpenAIの画像生成ガイドでは、出力サイズとして1024x1024（正方形）、1536x1024（横長）、1024x1536（縦長）などが示され、カスタムサイズは縦横とも16の倍数、比率は1:3から3:1までです。Google CloudのImagenのガイドでも、1:1、4:3、3:4、16:9、9:16の比率が整理されています。透過が必要ならPNGかWebPを選びます。どんな画像にAIを使うかの判断は[AI画像生成の使い分け](/sns-affiliate-loop/2026/12/15/ai-image-when-to-use/)で整理しています。

## 素材を役割ごとに分ける

参照画像は、まとめて渡さず、1枚ずつ役割を決めます。OpenAIのプロンプトガイドは、各入力画像を番号と目的（被写体、スタイル、服装、背景など）で特定し、どう組み合わせ、どの要素をどこへ移すかを説明するよう勧めています。フォルダは「被写体」「スタイル」「背景」「文字」に分け、ファイル名にも役割を入れます。重複や古い版を混ぜないよう、各役割につき最新の1〜2枚に絞ります。

| 素材 | 役割の例 | 渡す前の確認 |
| --- | --- | --- |
| 人物写真 | 被写体、服装 | 本人の同意、背景に写る人 |
| 商品写真 | 形、質感 | 型番が最新か、背景 |
| ロゴ・文字 | 雰囲気、制約 | 使用権、生成後に重ねられないか |
| 参考画像 | スタイル、配色 | 入手元、商用利用の可否 |

## ファイルの形式とサイズをそろえる

AIに渡す前に、形式、画素数、縦横比、ファイルサイズを確認します。OpenAIの画像生成ガイドでは、編集の入力はPNG、JPEG、WebPなどのラスタ画像で、SVGを出力する場合も入力はラスタが前提です。マークアップ（丸で囲む指示用の透明画像）を使う場合は、元画像と同じ幅と高さの透明PNGを作ります。元画像と注釈画像はそれぞれ16,777,216画素まで、注釈ファイルは50MBまでです。マスクの形式やサイズはモデルやエンドポイントで異なるため、サービス仕様を確認します。透過するなら背景を切り抜いたPNGを用意し、出力後に不透明になっていないか目で確認します。ファイル名は「日付_用途_役割_連番」にすると、記録と照合しやすくなります。構図の指定は[AI画像生成で構図を指定するコツ](/sns-affiliate-loop/2026/12/15/iteration-180-ai-image-composition/)も参考になります。

## 権利と個人情報を確認する

素材には、写っている人の同意や画像の利用許諾が関わります。人物が写る写真は本人の同意を得たものだけを使い、SNSや検索結果から拾った画像は使わないのが原則です。顧客の写真、社外秘の資料、他人の作品やロゴも同じで、社内ルールとサービスの規約を確認します。個人情報の扱いは、個人情報保護委員会の「個人情報保護法等」で確認できます。写真には撮影場所や日時などの付帯情報が残るため、渡す用のコピーから不要な情報を外し、元ファイルは別に保管します。クラウドを使う場合は、学習に使われない設定か保存期間も確認します。匿名化の手順は[AIに渡す前にデータを匿名化するチェックリスト](/sns-affiliate-loop/2026/12/13/ai-data-anonymization-checklist/)にまとまっています。

## 生成の記録を残す

作り直しを減らすには、何を渡して何が出たかを残します。比較の前に、代表的なプロンプト、参照画像、出力を基準として保存しておくと、後の違いを比べやすくなります。比較するときはプロンプト、参照画像、サイズ、品質、出力形式をそろえ、1つずつ条件を変えます。表には、日付、用途、モデル名、プロンプト、参照画像のファイル名と入手元、縦横比、出力ファイル名、採用理由を記録します。同じ出力を再現したいときは、seed など乱数の設定が使えるかを公式ドキュメントで確認します（対応はサービスによって異なります）。

## まとめ

- 用途と出力形式（比率、サイズ、透過）を先に決める
- 参照画像は役割ごとに分け、最新の1〜2枚に絞る
- 形式・画素・サイズの制限を確認し、元ファイルは保全する
- 人物・権利・個人情報の確認と、生成の記録をセットで残す

## 参考資料

- OpenAI「Image prompting」: [ページ](https://developers.openai.com/api/docs/guides/image-prompting) (確認日: 2026-12-15)
- OpenAI「Image generation」: [ページ](https://developers.openai.com/api/docs/guides/image-generation) (確認日: 2026-12-15)
- Google Cloud「Imagen prompt guide」: [ページ](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (確認日: 2026-12-15)
- 個人情報保護委員会「個人情報保護法等」: [ページ](https://www.ppc.go.jp/personalinfo/) (確認日: 2026-12-15)

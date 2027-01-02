---
redirect_from:
  - /2026/12/15/ai-source-verification-habit/
  - /2026/12/15/ai-generated-image-commercial-check/
layout: post
title: "AI画像生成で構図を指定するコツ — 主役・配置・比率を言葉にする"
description: "AI画像生成で思いどおりの構図にならないときに、主役の大きさ、配置、アスペクト比、視点、残したい要素を順に指定する考え方を整理します。"
category: ai
translation_key: iteration-180-ai-image-composition
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51036.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%A2%E3%83%8B%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

AI画像生成で「思った場所に主役がない」「背景に埋もれる」と感じたとき、原因はモデルの限界だけとは限りません。公式ドキュメントが共通して勧めるのは、構図を雰囲気の言葉ではなく、主役・配置・比率・視点といった具体的情報に分けて書くことです。仕事や資料づくりで画像を使う人向けに、指定する順序を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="構図の指定は用途と比率、主役と配置、視点と光、修正の順に進める">
<defs><marker id="arr180" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="85" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 用途と比率</text>
<path d="M165 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="215" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="290" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 主役と配置</text>
<path d="M370 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="420" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="495" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 視点と光</text>
<path d="M575 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="625" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="700" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 1つずつ修正</text>
</svg>
<figcaption>比率を決めてから主役と配置を書き、最後に視点を整えて、一度に一つの変更で直します。</figcaption>
</figure>

## 構図は「主役・配置・比率」に分けて書く

OpenAIの画像生成プロンプトガイドは、まず必要な画像を決め、被写体、構図、スタイル、制約を記述するよう勧めています。複雑な依頼は「場面・被写体・詳細・制約」のように見出しを付けると読みやすくなります。

| 要素 | 具体的に書くこと | 例 |
| --- | --- | --- |
| 主役 | 何を、画面のどれくらいの大きさで | 机の中央にノートPC、画面の3分の1程度 |
| 配置 | 何をどこに置くか | 人物は右寄り、窓は左奥 |
| 比率 | 出力の縦横比 | 横長の16:9 |
| 視点 | 高さ・距離・レンズ | 目線の高さ、50mm相当の寄り |
| 制約 | 入れたくないもの | 余計な文字やロゴなし |

## アスペクト比を先に決める

構図を考える前に、出力の縦横比を決めます。Google CloudのImagenのガイドでは、正方形（1:1、既定）、4:3、3:4、16:9、9:16の5種類が説明されています。Midjourneyは `--ar`、OpenAIのAPIは `size`（1024x1024、1536x1024、1024x1536など）で指定します。カスタムサイズは縦横とも16の倍数で、比率は1:3から3:1までです。

比率が変われば入る範囲も変わります。縦長にしたいのに横長の構図を押し込むと、要素が端で切れたり、主役が小さくなったりします。指定場所はツールごとに違うので、先に確認します。

## カメラの言葉は「見え方」の手がかりとして使う

「俯瞰」「ローアングル」「マクロレンズ」といった言葉は、構図を伝える助けになります。Imagenのガイドでは、カメラの近さ（寄り・引き）、位置（俯瞰・下から）、レンズ（35mm、50mm、魚眼、広角、マクロ）、照明が項目として整理されています。

ただし、OpenAIのガイドはカメラの仕様を「見え方の手がかり」として扱い、正確な物理シミュレーションは保証しないとしています。数値より、寄りか引きか、高い位置か低い位置かを意識すると扱いやすくなります。

## 主役の向き・視線・手足まで指定する

人物や物を置くときは、位置だけでなく大きさの関係、視線、物との関わり方まで書きます。OpenAIのガイドの例では「全身を入れ、足まで写す」「開いた本を見下ろしている」「ハンドルを自然に握っている」のように、ポーズと動作を具体的にします。

「テーブルの上にコーヒー」だけでは、カップの大きさも向きも決まりません。「手前のテーブルに白いカップ、取っ手は右、奥に開いたノート」と足すだけで、配置の曖昧さが減ります。

## 直すときは一度に一つ、残すものも書く

生成結果は一発で決めようとせず、前の画像を入力にして修正を重ねます。OpenAIのガイドは、一度に一つの変更だけを頼み、保ちたい詳細を毎回書き直すことを勧めています。人物の顔、配置、照明など残す要素を列挙し、「変えるのはXだけ」と明確にします。

避けたい要素は、否定の命令ではなく、見えたくないものをそのまま書くのがコツです。Imagenのガイドでは「壁、額縁」のような素直な記述を勧め、「壁なし」「壁を写さないで」のような命令口調は避けるよう説明しています。

## それでも崩れるときの見直し

OpenAIのガイドは、モデルの限界として、レイアウトに敏感な構図では要素を正確に置くのが難しいこと、文字の位置と可読性を上げるのはまだ苦手なことを挙げています。次の順で見直すと切り分けやすくなります。

- 比率と構図が矛盾していないか（縦長の比率に横長の場面を詰めていないか）
- 要素を欲張っていないか（主役、脇役、背景、文字を一度に入れていないか）
- 位置の言葉が曖昧でないか（「右寄り」を「画面の右3分の1」にする）
- 文字やロゴは、生成後の編集で重ねられないか

日常のプロンプトの基本は[AIへのプロンプトを書く前に確認する6つのこと](/sns-affiliate-loop/2026/12/12/ai-prompt-basics-checklist/)。仕事での画像生成の確認項目はAI画像生成を仕事で使うチェックリスト、権利や安全面はAIで画像を作る前の安全チェックリストも参考にしてください。

## まとめ

- 構図は主役、配置、比率、視点、制約に分けて書く
- アスペクト比を先に決め、入る範囲と矛盾しない構図にする
- 直すときは一度に一つの変更にし、残したい要素を明示する


## 統合した関連記事の要点

関連する記事の要点をここにまとめました。

### AIの回答の出典確認を習慣にする方法 — 一次情報に戻る手順

- 出典表示があるかを見る
- 一次情報を自分で開く
- 引用部分と数値を照合する
- 機密情報と個人情報を確認の外に出す

### AI生成画像の商用利用を確認するときの注意 — サービスごとに規約を見る

- 利用するサービスごとに規約を確認する
- 権利元・商標・人物などの表示を確認する
- 症状・状況から確認する

## 参考資料

- OpenAI「Image prompting」: [ページ](https://developers.openai.com/api/docs/guides/image-prompting) (確認日: 2026-12-15)
- Google Cloud「Imagen prompt guide」: [ページ](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (確認日: 2026-12-15)
- Midjourney「Parameter List」: [ページ](https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameters) (確認日: 2026-12-15)
- OpenAI「Image generation」: [ページ](https://platform.openai.com/docs/guides/image-generation) (確認日: 2026-12-15)

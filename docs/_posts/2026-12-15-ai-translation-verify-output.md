---
layout: post
title: "全文読むか、サンプルを抜くか：AI翻訳の出力評価の始め方"
description: "AI翻訳の訳文をどこまで許すかを先に決め、誤りを分類して数え、サンプルの選び方と記録方法をそろえて、同じ条件で比べられるようにする手順を整理します。"
category: ai
translation_key: ai-translation-verify-output
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52179.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B1PKVM+1JUK+1HL85U"
affiliate_advertiser: "Value AI Writer"
---

AI翻訳の訳文は、自然に見えても意味が反転していたり、数字が一つ抜けていたりします。逆に少しくだけた言い回しでも、読み手が理解して正しく行動できるなら十分です。そこで「良さそうか」ではなく、用途ごとの合格基準を先に決め、誤りを分類して数え、毎回同じ手順で比べられる形にします。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AI翻訳の検証は、合格基準を決める、誤りを分類する、サンプルを確認する、記録して比較する順に進める">
<defs><marker id="arr-ai-translation-verify-output" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 基準を決める</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 誤りを分類</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. サンプル確認</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 記録して比較</text>
</svg>
<figcaption>検証は基準から始め、数えた誤りと条件を記録して、次回と同じ物差しで比べます。</figcaption>
</figure>

## 先に「合格」の基準を決める

最初に評価の基準を決めます。誰が読む文書か、間違えると何が起きるか、どこまでの誤りを許すかを、訳文を見る前に言葉にします。契約・医療・安全に関わる文は、重大な誤りが1件でもあれば不合格、案内メールなら軽い誤りが数件まで、といった線を引きます。基準を後から決めると、訳文の印象に合わせて線が動きます。原文の渡し方はAI翻訳を使う前の確認チェックリストで整理しています。

## 誤りを分類して数える

「ところどころ変」とだけ記録すると、次に比べられません。MQMの誤り類型は、用語、正確さ、言語的な慣習（流暢さ）、様式、ロケール慣習、読み手への適合、デザインとマークアップの7つの大きな次元で構成されています。用途に合わせて項目を絞り、毎回同じ項目を使います。正確さは「抜け・追加・誤訳」、用語は「指定した訳語と違う」のように、症状を短く添えます。同じ箇所に複数の誤りを重ねると件数が膨らむので、最も重いものを1つにします。原文自体が怪しいときは、訳文の誤りとは別の欄に分けます。

| 次元 | 見る例 | 見落としやすい点 |
| --- | --- | --- |
| 正確さ | 否定の反転、条件の抜け、主語の取り違え | 流暢に読めるため、意味のずれが目立たない |
| 用語 | 製品名、役職、業務用語の訳語がばらばら | 類語に言い換えられて別物に見える |
| ロケール慣習 | 日付、通貨、住所、単位の形式 | 原文の形式をそのまま残してしまう |
| デザインとマークアップ | 見出し、表の行、リンク、Markdown記号 | 訳文だけを貼り付けて構造が壊れる |

## 全文を読むか、サンプルを抜くか

MQMのガイドラインは、全文評価が最も安全だが、費用の面からサンプル評価が多いと説明しています。抜き方は無作為と層別があります。層別では、見出しや冒頭、表・キャプション・脚注、機械翻訳のままの区間など、リスクの偏りを意識して選びます。抜き方と範囲は記録し、次回も同じ条件にします。毎回違う箇所を読むと、改善したのか、簡単だったのかを区別できません。

## 数字・固有名詞・構造は機械的に照合する

人による読みの前に、決まった照合を済ませます。原文と訳文の数字を並べ、金額、日付、型番、割合が一致するかを見ます。URL、コード、製品名が訳文で変化していないかも検索で確かめます。見出しの数、表の行と列、箇条書きの項目数も数えます。表の数値の検算は[AIが作った表の数値を検算する手順](/sns-affiliate-loop/2026/12/15/iteration-184-ai-check-table-numbers/)がそのまま使えます。この段階の誤りは「機械チェック」として人による評価と分けて記録すると、訳文の質と作業の質を分けて見られます。

## 比較できる形で記録する

1回の評価では、モデル名とバージョン、日付、プロンプト、用語集やスタイル指定、原文、訳文、判定者、各誤りの分類と重大度、合否を残します。用語集やスタイルルールを直した場合は、同じテストセットで訳し直して前後を比べます。DeepLのAPIは、用語集で訳語を固定し、スタイルルールで日付や数字、句読点の形式を指定でき、翻訳メモリで承認済みの訳を再利用できます。設定を変えたら、良くなった箇所と悪くなった箇所を両方見て採用を決めます。訳し直すか手で直すかも誤りの種類で分けます。用語は用語集へ、文体は手で直し、意味が崩れる区間は条件を変えて訳し直します。

## よくある落とし穴

- 流暢さに引っ張られ、意味の誤りを見落とす
- AIに自分の訳を採点させ、その結果をそのまま合格にする
- 逆翻訳で戻した文が似ていることだけを根拠にする
- テストセットを毎回変えて、改善を比較できなくする

最後は、[AI翻訳文の確認手順](/sns-affiliate-loop/2026/12/15/ai-translation-review-check/)のように原文と訳文を並べて仕上げます。

## まとめ

- 合格基準は、訳文を見る前に決める
- 誤りは同じ分類と重大度で数える
- サンプルは抜き方を記録し、毎回同じ条件にする
- 数字と構造は機械的に照合し、人の評価と分けて残す
- 設定を変えたら同じテストセットで前後を比べる

## あわせて読みたい

- [テストが失敗しないと信じるな、AIコーディング出力の検証](/sns-affiliate-loop/2026/12/15/ai-coding-verify-output/)
- [耳だけで良くていいの？AI音楽生成の出力を確かめる順](/sns-affiliate-loop/2026/12/15/ai-music-verify-output/)
- [尺や連続性のズレ、AI動画生成の出力はどこから見る？](/sns-affiliate-loop/2026/12/15/ai-video-verify-output/)

## 参考資料

- MQM Council「The MQM Error Typology」: [ページ](https://themqm.org/mqm-pillars/typology/) (確認日: 2026-12-15)
- MQM Council「Sampling」: [ページ](https://themqm.org/guidance/sampling/) (確認日: 2026-12-15)
- 日本翻訳連盟「翻訳品質評価ガイドライン」: [ページ](https://www.jtf.jp/tips/translation_quality_guidelines) (確認日: 2026-12-15)
- DeepL「Customize」: [ページ](https://developers.deepl.com/docs/customize/overview.md) (確認日: 2026-12-15)

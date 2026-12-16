---
layout: post
title: "AI音楽生成の出力を検証する — 耳・波形・数値・権利の順に確かめる"
description: "AI音楽生成の出力を、用途の基準、耳での構成確認、波形とラウドネス、歌詞と指示の照合、権利と来歴の記録の順に検証する手順を整理します。"
category: ai
translation_key: ai-music-verify-output
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52249.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIGBC+EQH8S2+4LJQ+5ZMCH"
affiliate_advertiser: "クリエイターズジャパン"
---

AI音楽生成は数秒でそれらしい曲が返るぶん、間違いが「不快な音」として現れにくい道具です。音割れや歌詞のずれがあっても、曲として成立して聞こえます。動画素材や配信のBGMに使う前に、確かめる順番を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AI音楽の検証は、用途と基準、耳での確認、波形と数値、指示との照合、権利と記録の順に行う">
<defs><marker id="arr-ai-music-verify-output" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 用途と基準</text>
<path d="M152 75H163" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-music-verify-output)"/>
<rect x="165" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. 耳で確認</text>
<path d="M307 75H318" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-music-verify-output)"/>
<rect x="320" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="390" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. 波形・数値</text>
<path d="M462 75H473" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-music-verify-output)"/>
<rect x="475" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="545" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 指示と照合</text>
<path d="M617 75H628" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-music-verify-output)"/>
<rect x="630" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="700" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 権利・記録</text>
</svg>
<figcaption>前の段階で問題が見つかったら、次の段階に進まず作り直すか修正します。</figcaption>
</figure>

## 合格の条件を、聴く前に決める

「なんとなく良さそう」で採用すると、後から長さ不足や話し声とのぶつかり、ループのつなぎ目の問題が出ます。用途を一行で書き、合格条件を決めます。動画の背景なら「話し声を邪魔しない・30秒ループ・ボーカルなし」、配信のオープニングなら「10秒・明るい・終わりが自然」のように、長さ・ボーカル・雰囲気・使う場所を並べます。

音声はWAVでダウンロードでき、Lyriaのドキュメントではlyria-002のクリップは1本32.8秒と説明されています。足りない長さは、つなぎ方とループ位置を先に決めます。

## 耳で聴く：冒頭・末尾・継ぎ目・ループ

最初は何も編集せず、最後まで通して聴きます。冒頭の不自然な始まり、末尾の切れ方や余った無音、継ぎ目のノイズやテンポのずれ、ループ境目のクリック音に注意します。ボーカル入りなら、言葉と発音も確かめます。

ヘッドホン、PCスピーカー、スマートフォンの順に聴くと、低音の出しゃばりや小音量で消えるパートに気づけます。小音量はノイズ確認にも向きます。

## 波形と数値で裏付ける

違和感のあった箇所は波形と数値で確かめます。上下が平らに張り付いていればクリッピング（音割れ）です。頭と尻、曲中の不自然な無音も見ます。

音量はピークメーターではなくラウドネスメーターで測ります。EBU R128は、番組全体の平均ラウドネスを-23 LUFSとし、ラウドネスレンジと最大トゥルーピークレベルで表すことを勧めています。放送向けの目安なので、配信サービスの指定があれば優先します。

形式も用途に合わせます。動画編集には48kHzのWAV、配布用にはMP3やAACを使い分け、低いレートから上げ直したファイルでないかをスペクトログラムの高域の壁で確かめます。

| 確認項目 | 見るポイント | よくある崩れ |
| --- | --- | --- |
| 波形の天井 | 平らに張り付いていないか | 音割れ、歪み |
| 無音 | 頭・尻・曲中 | 不自然な切れ、残った無音 |
| ラウドネス | 平均値とトゥルーピーク | 大きすぎ、曲ごとのばらつき |
| 形式・レート | 用途と一致するか | 低レートの上げ直し |

## 歌詞と指示を照合する

生成に使ったプロンプトは出力と一緒に保存します。ジャンル、ムード、楽器、テンポ、声、歌詞、除外要素を分けて書くと照合しやすくなります。歌詞入りの曲は聞き取った内容を書き起こし、渡した歌詞や指示と一行ずつ比べます。声の言語も確認し、自然かどうかは耳で判断します。

タイムスタンプ付きの指示を出した場合は、セクションの順番と長さを見ます。シードを指定できるモデルなら、同じ条件で作り直して比べます。

## 権利・来歴・記録を残す

最後に、曲をどう扱ってよいかを確認して記録します。GoogleのSynthIDは、Lyriaで生成した音声に聞こえない透かしを入れ、ノイズ付加、MP3圧縮、速度変更などの加工に耐えるよう設計されていると説明されています。ただし、透かしが見つからないことは「AI生成ではない」証拠になりません。編集で失われることもあるからです。

利用条件は規約で、商用利用の可否や生成物の扱いを確認します。米国著作権局のAIレポートはPart 2でAI生成物の著作権性を扱っており、自分で加えた歌詞・編集・演奏の工夫も別に記録します。

残すのは、プロンプト、モデル名と版、日付、シード、長さ、元ファイル、加えた編集、確認したライセンスです。ファイル名に用途と日付を入れると探しやすくなります。画像は[AI画像生成の出力を検証する](/sns-affiliate-loop/2026/12/15/ai-image-verify-output/)、文章は[AIチャットの出力を検証する](/sns-affiliate-loop/2026/12/15/ai-chat-verify-output/)も参考になります。

## まとめ

- 用途と合格条件は、聴く前に一行で決める
- 冒頭・末尾・継ぎ目・ループを、複数の機器と音量で聴く
- 波形・ラウドネス・形式は、耳で見つけた違和感の裏付けに使う
- 歌詞・言語・セクションは、保存したプロンプトと照合する
- 透かしと規約を確認し、作った条件を記録する

あわせて読みたい: [動画編集のBGM選びの確認項目](/sns-affiliate-loop/2026/12/12/video-editing-music-selection-checklist/)、[AI画像生成の出力を検証する](/sns-affiliate-loop/2026/12/15/ai-image-verify-output/)、[AIチャットの出力を検証する](/sns-affiliate-loop/2026/12/15/ai-chat-verify-output/)

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Google Cloud「Lyria music generation」: [ページ](https://cloud.google.com/vertex-ai/generative-ai/docs/music/generate-music) (確認日: 2026-12-15)
- Google DeepMind「SynthID」: [ページ](https://deepmind.google/technologies/synthid/) (確認日: 2026-12-15)
- EBU「R 128 Loudness normalisation and permitted maximum level of audio signals」: [ページ](https://tech.ebu.ch/publications/r128) (確認日: 2026-12-15)
- U.S. Copyright Office「Copyright and Artificial Intelligence」: [ページ](https://www.copyright.gov/ai/) (確認日: 2026-12-15)

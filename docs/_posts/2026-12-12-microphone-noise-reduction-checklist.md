---
layout: post
title: マイクのノイズ対策チェックリスト ― 在宅オフィスで「ブーン」「サー」「割れ」を切り分ける
description: 在宅ワークの通話や録音でマイクにノイズが乗るときに、ハム・ヒス・打鍵音・反響・クリッピングを聞き分け、ケーブル、ゲイン、ファントム電源、サンプルレート、USB給電、置き方、ソフト処理、部屋の順に確認する手順を整理します。
category: device
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-864.svg
translation_key: microphone-noise-reduction-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E3%2583%259E%25E3%2582%25A4%25E3%2582%25AF%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: 楽天市場
head_cta_text: 今すぐ公式サイトを見る →
head_cta_variant: variant_b
---


マイクのノイズは、マイク本体よりケーブル、給電、設定、置き方、部屋で出ることが多くあります。買い替える前に、どのノイズかを決めて一つずつ消していきます。

### 1. ノイズの種類を決める

Shureの「Noise Identifier」では、ハムやクリッピングなどの例を実際に聞けます。

| 聞こえ方 | よくある原因 | 見る場所 |
| --- | --- | --- |
| ブーン・ハム（低く連続） | 電源、接地、充電アダプター | 電源とUSB |
| ジー・ブザー（断続的） | 充電中のスマホ、USB給電 | 周辺機器 |
| サー・ヒス（高く連続） | ゲイン過大、マイク感度、ケーブル | ゲイン |
| カタカタ | キーボード、机の振動 | 設置 |
| 反響・こもり | 壁や窓の反射 | 距離と吸音 |
| パリパリ・割れ | 入力過大（クリッピング） | ゲイン |

電源由来のハムは、日本では東日本50Hz・西日本60Hzの商用電源なので、低い唸りはまず電源系を疑います（境目は富士川と糸魚川付近）。

### 2. ケーブルと端子を替える

XLRケーブルを別のものに替え、USBはケーブルとポートを替えてハブを外します。端子はコネクター部分を持って抜き差しします。メッシュの埃や湿気もノイズの原因になるため、コンデンサーマイクは特に保管に注意します。

### 3. ゲインとファントム電源

Focusriteは、録音のピークを0dBFSぎりぎりではなく-12dBFS前後にするよう勧めています。上げすぎると暗騒音まで大きくなり、下げすぎると声が埋もれます。使わない入力のゲインは最小にします。コンデンサーマイクはファントム電源（+48V）が必要で、つないでからON、OFFにしてから抜きます。ダイナミックマイクは通常不要ですが、説明書で確認します。

### 4. サンプルレートとUSB給電

OS、アプリ、インターフェースのサンプルレートを揃えます。48kHzなら24kHzまで記録でき、44.1kHzか48kHzで音声用途は足ります。USB給電では、ノートPCの充電ケーブルを外すとハムが消えることがあります。別のポートで試す、充電中のスマホを離す、USB電源アダプターを替える、といった手順が有効です。

### 5. 距離・角度・固定

RØDEは、口元から5〜10cmに置き、そのぶんゲインを下げる方法を説明しています。指向性マイクは口元に向けます。カーディオイドはオムニより周囲の音に強く、近づけると低音が増える近接効果もあります。机の振動を拾うので、アームと防振マウントを使い、キーボードとは別の面に固定します。マイク本体は[在宅ワーク用マイクの導入前確認](/sns-affiliate-loop/2026/12/12/microphone-selection-checklist/)、アームは[マイクアームの選び方の導入前確認](/sns-affiliate-loop/2026/12/12/microphone-arm-selection-checklist/)も参考にしてください。

### 6. ソフト処理は最後

ノイズゲートは無音時の暗騒音を消しますが、息継ぎや語尾も切ります。ノイズ抑制は声以外の音をこもらせることがあります。Windows 11の「オーディオ強調」も、必要ならデバイスごとに無効にして比べます。発生源を減らしてから、一つだけ入れて前後を録音で比べます。

### 7. 部屋の基本

厚手のカーテン、本棚、ラグは高音の反射を減らします。Shureによると、吸音パネルは100mm以上の厚みがないと低音まで吸収しにくく、低音は角にたまりやすいため、貼りすぎにも注意します。吸音は室内の反響、遮音は外への音漏れへの対策で、目的が違います。

### 8. A/Bテスト

1. 距離と角度を固定して同じ文章を読む。
2. 無音・普通の声・大きめの声を15秒ずつ録る。
3. 一度に一つだけ変える。
4. ヘッドホンで暗騒音と割れを比べ、会議アプリでも試す。
5. 条件と結果をメモする。

### まとめ

- ノイズの種類を決めてから直す。
- ケーブルとポート、ゲイン、ファントム電源の順番を確認する。
- サンプルレートを揃え、USB給電と充電器を切り分ける。
- マイクは口元に近づけ、机の振動から離す。
- ソフト処理は最後。部屋の吸音は限界を理解して使う。

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Shure「Noise Identifier」: [ページ](https://www.shure.com/ja-JP/support/tools/noise-identifier) (確認日: 2026-12-12)
- Shure「What's That Noise? And How to Fix It!」: [ページ](https://www.shure.com/en-US/insights/whats-that-noise-and-how-to-fix-it) (確認日: 2026-12-12)
- Shure「What is Phantom Power & Why Do I Need It?」: [ページ](https://www.shure.com/en-US/insights/what-is-phantom-power-why-do-i-need-it) (確認日: 2026-12-12)
- Shure「Microphone Directionality and Polar Pattern Basics」: [ページ](https://www.shure.com/en-EU/insights/microphone-directionality-polar-pattern-basics) (確認日: 2026-12-12)
- Shure「Sounding Out Home Studio Acoustics」: [ページ](https://www.shure.com/en-US/insights/sounding-out-home-studio-acoustics) (確認日: 2026-12-12)
- RØDE「USBマイクのノイズトラブルシューティング」: [ページ](https://help.rode.com/hc/ja/articles/9121263541647-USB%E3%83%9E%E3%82%A4%E3%82%AF%E3%81%AE%E3%83%8E%E3%82%A4%E3%82%BA%E3%83%88%E3%83%A9%E3%83%96%E3%83%AB%E3%82%B7%E3%83%A5%E3%83%BC%E3%83%86%E3%82%A3%E3%83%B3%E3%82%B0) (確認日: 2026-12-12)
- RØDE「Why Does My Microphone Pick Up Background Noise and Keyboard Clicks?」: [ページ](https://help.rode.com/hc/en-us/articles/7927789799823-Why-Does-My-Microphone-Pick-Up-Background-Noise-and-Keyboard-Clicks) (確認日: 2026-12-12)
- RØDE「XLR Microphone Troubleshooting」: [ページ](https://help.rode.com/hc/en-us/articles/6964228078095-XLR-Microphone-Troubleshooting) (確認日: 2026-12-12)
- RØDE「What is Noise Isolation and How to Use It with RØDE Microphones?」: [ページ](https://help.rode.com/hc/en-us/articles/8918573470607-What-is-Noise-Isolation-and-How-to-Use-It-with-R%C3%98DE-Microphones) (確認日: 2026-12-12)
- RØDE「Windows 11におけるノイズ抑制とボーカルアイソレーションの理解」: [ページ](https://help.rode.com/hc/ja/articles/14263964951311-Windows-11%E3%81%AB%E3%81%8A%E3%81%91%E3%82%8B%E3%83%8E%E3%82%A4%E3%82%BA%E6%8A%91%E5%88%B6%E3%81%A8%E3%83%9C%E3%83%BC%E3%82%AB%E3%83%AB%E3%82%A2%E3%82%A4%E3%82%BD%E3%83%AC%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AE%E7%90%86%E8%A7%A3) (確認日: 2026-12-12)
- Focusrite「How high should I set the gain control on my interface?」: [ページ](https://support.focusrite.com/hc/en-gb/articles/208958089-How-high-should-I-set-the-gain-control-on-my-interface) (確認日: 2026-12-12)
- Focusrite「サンプルレート、ビット深度、バッファサイズの解説」: [ページ](https://support.focusrite.com/hc/ja-jp/articles/115004120965-%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E3%83%AC%E3%83%BC%E3%83%88-%E3%83%93%E3%83%83%E3%83%88%E6%B7%B1%E5%BA%A6-%E3%83%90%E3%83%83%E3%83%95%E3%82%A1%E3%82%B5%E3%82%A4%E3%82%BA%E3%81%AE%E8%A7%A3%E8%AA%AC) (確認日: 2026-12-12)
- 中部電力「地域と周波数」: [ページ](https://www.chuden.co.jp/energy/ene_about/electric/chishiki/mame_area/) (確認日: 2026-12-12)
- オーディオテクニカ「マイクの『正しい扱い方』、知っていますか？」: [ページ](https://www.audio-technica.co.jp/always-listening/articles/microphone-care/) (確認日: 2026-12-12)
- オーディオテクニカ「オーディオミキサー使用中にノイズが発生する場合の対処方法【AT-UMX3】」: [ページ](https://support.audio-technica.co.jp/answer/69dd94606b008984220c36a6/) (確認日: 2026-12-12)

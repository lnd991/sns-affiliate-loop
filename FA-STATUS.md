# fa 翻訳状況（2026-12-18 セッション）

## 進捗
- fa 記事数: **222 / 300**（開始時 102、今回作成 120）— 全ファイル verify-fa-file.js + check-posts.js 検証済み、fa エラー 0
- 第1段階（エラー修正）: **完了** — check-posts.js の fa エラー 0 件
  - broken internal link 54件 → プレーンテキスト化（リンク先 fa 記事不存在）
  - 誤アンラップ234件 → 200件復元、残32件はプレーンテキストまま（checker エラーなし）
  - iteration-130-home-office-self-management-fa.md → 原文（ja）から再翻訳完了
  - iteration-134-home-office-invoicing-fa.md の不正 permalink（/fa/2026-12/09/）→ 標準 /fa/2026/12/09/ に修正
- 第2段階（作成）: バッチ1（50本）完了、バッチ2（50本）完了、バッチ3進行中（20/50: japanese-dictionary〜logistics-warehouse 完了）。**次は items 121-130: loose-leaf, magnet, magnetic-board, magnetic-clip, mail-delivery, masking-film-tape, masking-tape, mechanical-pencil, meeting-scheduling, memo-stand**
- 作成済み120本: cable-tie〜logistics-warehouse（日付・スラッグ順、2026-12-11 の checklist 群 + iteration-143/144）
- バッチ3残り: items 131-150（mesh-wifi〜online-printing）、その後バッチ4（151-200）、バッチ5（201-250 items… 正確は再計算コマンド参照）、最終的に300本到達まで items 順に続行

## 次バッチ（バッチ3 = items 101-150）
`R:\Temp\opencode\fa-untranslated.json` の items 101-150（0-based index 100-149）。
先頭予想: notebook-checklist 付近（2026-12-11、辞書順）。正確なリストは再計算:
```
node -e "const fs=require('fs');const d='docs/_posts';const langRe=/(?:-(?:am|ar|bn|de|en|es|fa|fr|hi|id|it|ko|pt-br|ru|sw|tr|ur|zh|zh-tw|pl|th|vi|ha|tl|ne|mn|kk|ky|uz|he|ka|nl|sv|mg|gn|qu|dz|si))\.md$/i;const ja=fs.readdirSync(d).filter(n=>/^\d{4}-\d{2}-\d{2}-.+\.md$/.test(n)&&!langRe.test(n)).sort();const faSet=new Set(fs.readdirSync(d).filter(n=>n.endsWith('-fa.md')).map(n=>n.slice(0,-6)));const un=ja.filter(n=>!faSet.has(n.slice(0,-3)));console.log('untranslated:',un.length);un.slice(0,50).forEach((n,i)=>console.log((i+1)+'. '+n));"
```

## 検証方法（各グループ10本ごと）
1. 書き込み後: `node R:\Temp\opencode\verify-fa-file.js docs/_posts/<file>` — 残留スキャン（CJK/キリル/ベトナム/タイ/ギリシャ、FM の ellipsis/CJK、本文 Latin 語）+ CRLF→LF 正規化
   - 注意: 正当な Latin 製品名（USB/HDMI/PBX/NAS/SSD/HDD/DVD/SD/IP/VPN/HP/FAX/Stylus/KVM/Ringi/Awl/DM/DisplayPort/A4/B5 等）は ISSUES に出るが無視してよい
   - inline SVG（iteration-144 等）の HTML 属性も同様に無視してよい
2. グループ完了時: `node scripts/check-posts.js` — fa エラー 0 を確認（-sw/-tl/-ne エラーは並行セッションのものでスコープ外）
3. fa 数: `fs.readdirSync('docs/_posts').filter(n=>n.endsWith('-fa.md')).length`

## 翻訳ルール（重要・残留防止）
- 生成時に he/han/cyrillic 等が混入する傾向あり。特に注意: 「placed」→「قرار داده/قرارگرفته」、「organize」→「مرتب/ارائه」、「marking」→「علامت‌گذاری」、「retrieval」→「جست‌وجو」、「absence」→「نبود」、「summarizing」→「خلاصه‌کردن」。description 行末尾に「整理…」「organize…」等を残さないこと
- front matter 順序: layout / title / description / category（原文まま）/ translation_key=<slug> / lang: fa / permalink: /fa/YYYY/MM/DD/<slug>/（スラッシュ区切り）/ date（原文まま）/ image（原文まま。原文に image が無い headset-stand 等では書かない）
- affiliate フィールド書かない。原文に affiliate_link がある導入文に: 「این مقاله شامل تبلیغاتوابسته (لینک‌های محصول) می‌باشد.」→ 正確には「این مقاله شامل تبلیغات وابسته (لینک‌های محصول) می‌باشد.」
- 内部リンク: 実在する fa 記事のみ `/sns-affiliate-loop/fa/YYYY/MM/DD/<slug>/`。同一グループ内で先行作成分にはリンク可。未作成はプレーンテキスト（カギ括弧 «» 付き記事名でも可）
- 参照: `## منابع`、`- <出典ペルシャ語>: [صفحه](<URL原文>) (تاریخ بررسی: <原文の確認日>)`、出典順は原文まま
- 見出し: 導入前の確認項目→「موارد بررسی پیش از راه‌اندازی」、導入後の確認→「بررسی پس از راه‌اندازی」、まとめ→「خلاصه」、利用前→「پیش از استفاده」等、原文の構造を mirror
- テーブルは原文の列数を保持
- UTF-8（BOMなし）・LF（verify スクリプトが正規化）

## 既知の事項
- 元の102本は CJK/キリル/ベトナム語等の残留多数（checker エラーではない・スコープ外）。parent の判断-needed
- 並行セッションが sw/tl/ne 作業中（checker の無関連エラーはこれら。fa に影響なし）
- 復元スクリプト: `R:\Temp\opencode\apply-restoration.js`（実行済み、R: はキャッシュ Drive）

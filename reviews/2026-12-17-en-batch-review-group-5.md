# 英文レビュー: グループ5（15本）

- 実施日: 2026-12-17
- 対象パケット: R:\Temp\opencode\en_group_5.md
- 対象: docs/_posts/<原名>-en.md と日本語原文
- 判定基準: front matter / 本文 / 図（インラインSVG）/ 参考資料 / 内部リンク / 日本語の残存

## 総合

- PASS: 15
- FAIL: 0

## 共通の確認結果

- front matter: 15本すべて title/description は原文の意味を英訳、category・date・image は原文と一致、translation_key は原文と一致、lang: en、permalink は /en/2026/12/15/<slug>/。affiliate / affiliate_link / affiliate_advertiser / utm_campaign / sns_links はなし。
- 本文: 見出し・段落・表・リスト・まとめ・キャプションの欠落なし。数値・固有名詞・注意事項は原文と一致。
- 図: aria-label・<text>・figcaption は英訳済み。marker の id、rect/path の座標・寸法、font-size などの属性は原文と同一。
- 参考資料: 見出しはすべて `## References`。URL は原文と完全一致、各行に (checked: 2026-12-15)。
- 内部リンク: パケットの KEEP/DROP 指示どおり。DROP はプレーンテキスト化。日本語URL（/sns-affiliate-loop/2026/...）へのリンクは0件。
- 日本語の残存: 15本すべて0文字（機械チェックで確認）。
- 注記: 各本文の冒頭末尾にある "This English edition does not carry the Japanese edition's affiliate link." はアフィリエイト広告表記の代替となるサイト共通の一文であり、アフィリエイト設定そのものではない。原文にない主張の追加には当たらないと判断した。全記事で同一の定型。

## 記事ごとの判定

1. 2026-12-15-invoice-mistake.md / -en.md: PASS
   - 表・5段階SVG・まとめ・参考文献（国税庁 Q32/Q33/Q92/目次）すべて一致。invoice-document-check はプレーンテキスト化、他4本は /en/ で KEEP。

2. 2026-12-15-invoice-trouble.md / -en.md: PASS
   - 症状表・4段階SVG・箇条書き・参考文献一致。KEEP 5本は /en/、DROP 5本（estimate/withholding/contract/e-tax/accounting-software）はプレーンテキスト。

3. 2026-12-15-iteration-149-device-headset-mic-not-used.md / -en.md: PASS
   - 表・SVG（id arr149）・参考文献一致。touchpad と pc-boot-slow は DROP でプレーンテキスト、他は KEEP。

4. 2026-12-15-iteration-151-device-bsod-record.md / -en.md: PASS
   - ダンプ表（256KB / %SystemRoot% 各パス）・数値（約70%/10%/5%/15%、空き10〜15%）一致。pc-disk-space はプレーンテキスト、他3本は KEEP。参考文献3件一致。

5. 2026-12-15-iteration-175-business-reissue-invoice.md / -en.md: PASS
   - 依頼理由の表・SVG（id arr175）・国税庁の記載6項目の説明一致。freelance-invoice-numbering と business-document-retention はプレーンテキスト、iteration-071 は KEEP。参考文献4件一致。

6. 2026-12-15-iteration-180-ai-image-composition.md / -en.md: PASS
   - 要素表、比率（1:1 / 4:3 / 3:4 / 16:9 / 9:16、1024x1024 等、16の倍数、1:3〜3:1）一致。ai-prompt-basics は KEEP、他2本はプレーンテキスト。参考文献4件一致。

7. 2026-12-15-keyboard-tray-layout.md / -en.md: PASS
   - 表、2インチ（約5cm）、脚元50〜72cm 一致。keyboard-tray-cleaning はプレーンテキスト、他4本は KEEP。参考文献（OSHA 2件・厚労省）一致。

8. 2026-12-15-keyboard-tray-long-life.md / -en.md: PASS
   - 表、角度0〜-15度、MIL-STD-810H 一致。keyboard-cleaning はプレーンテキスト、他3本は KEEP。参考文献4件一致。

9. 2026-12-15-laptop-battery-swelling.md / -en.md: PASS
   - 症状表・SVG（id arr52009）・参考文献3件一致。iteration-079 と iteration-066 は KEEP。

10. 2026-12-15-laptop-long-life.md / -en.md: PASS
    - 数値（16〜22°C、35°C、50%、32°C、6か月、powercfg コマンド）一致。laptop-battery-swelling / iteration-100 / mobile-battery / power-strip は KEEP、laptop-replacement-timing と projector-long-life はプレーンテキスト。参考文献4件（Apple / Microsoft Learn / 経産省 / 消費者庁）URL一致。

11. 2026-12-15-learn-course-finish-check.md / -en.md: PASS
    - 表、30〜60分、SVG（id arr54036）一致。learn-course-enrollment-check はプレーンテキスト、online-course-restart と learn-study-time-recording は KEEP。参考文献3件一致。

12. 2026-12-15-learn-review-notes-method.md / -en.md: PASS
    - 3行の型・表・SVG（id arr52040）一致。iteration-140 と iteration-114 は KEEP。参考文献3件一致。

13. 2026-12-15-learn-study-note-method.md / -en.md: PASS
    - 表・SVG（id arr52037）一致。iteration-140 と iteration-114 は KEEP、learn-vocabulary-notebook-method と learn-note-photo-organizing はプレーンテキスト。参考文献2件一致。

14. 2026-12-15-learn-study-time-recording.md / -en.md: PASS
    - 表・SVG（id arr53033）一致。iteration-114 と iteration-140 は KEEP。参考文献2件一致。

15. 2026-12-15-mesh-device-settings-review.md / -en.md: PASS
    - 5段階SVG（id arr-mesh-device-settings-review）、RFC 1918/2131/8375、WPA3/WPA2 の記述一致。router-settings-review / mesh-wifi-checklist / wifi-dead-zone は KEEP。参考文献4件一致。

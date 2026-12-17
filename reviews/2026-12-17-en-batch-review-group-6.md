# Group 6 英語版 独立レビュー（2026-12-17）

対象: `R:\Temp\opencode\en_group_6.md` に列挙された15本の英語版（`docs/_posts/<原名>-en.md`）と日本語原文。
方法: 原文と英語版を全通しで読み比べ、front matter・見出し/段落/表/リスト/まとめ・図（インラインSVG）・参考資料・内部リンク・日本語残存を確認した。数値・固有名詞・注意事項は原文と照合。

## 結果一覧

| # | slug | 判定 |
|---|---|---|
| 1 | microphone-before-reset | PASS |
| 2 | microphone-not-detected | PASS |
| 3 | mobile-battery-long-life | PASS |
| 4 | mobile-battery-replacement-timing | PASS |
| 5 | mobile-battery-summer-heat | PASS |
| 6 | mobile-data-usage-check | PASS |
| 7 | monitor-arm-layout | PASS |
| 8 | monitor-before-reset | PASS |
| 9 | monitor-cleaning | PASS |
| 10 | monitor-stand-layout | PASS |
| 11 | monitor-too-dark | PASS |
| 12 | mouse-disconnects | PASS |
| 13 | mouse-not-detected | PASS |
| 14 | note-before-start | PASS |
| 15 | online-course-keep-going | PASS |

合計: **15本 PASS / 0本 FAIL**

## 記事ごとのレビュー

### 1. microphone-before-reset → PASS
- front matter: title/description は原文どおり英訳。category=device、date、image（post-52018.svg）、translation_key 一致。lang: en、permalink `/en/2026/12/15/microphone-before-reset/`。affiliate 系・utm_campaign・sns_links なし。
- 本文: 見出し7（まとめ含む）・表5行・まとめ3項目が原文と対応。Microsoft/Google のサポートに基づく記述、ミュート→入力先→許可→ドライバーの順序が一致。
- 図: aria-label・4つの `<text>`・figcaption を英訳。viewBox・id（arr-microphone-before-reset）・座標・marker を保持。
- 参考資料: `## References`、URL 4件が原文と完全一致、各行に (checked: 2026-12-15)。
- 内部リンク: KEEP 4件（headset-before-reset / microphone-not-detected / iteration-144-web-meeting-audio-check / monitor-before-reset）すべて `/sns-affiliate-loop/en/...` で正しい。
- 日本語残存: なし。

### 2. microphone-not-detected → PASS
- front matter: 同上。image=post-52005.svg、permalink `/en/2026/12/15/microphone-not-detected/`。
- 本文: 見出し7・症状表4行・まとめ4項目が原文と対応。ピンク=マイク入力/緑=音声出力、デスクトップアプリの許可などの注意点が一致。
- 図: aria-label・4 text・caption 英訳。id=arr-microphone-not-detected、座標保持。
- 参考資料: `## References`、URL 4件一致、(checked: 2026-12-15)。
- 内部リンク: KEEP 3件（headset-not-detected / iteration-149-device-headset-mic-not-used / pc-microphone-checklist）正しい。
- 日本語残存: なし。

### 3. mobile-battery-long-life → PASS
- front matter: 同上。image=post-52013.svg、permalink `/en/2026/12/15/mobile-battery-long-life/`。
- 本文: 見出し7・表5行・まとめ4項目対応。35°C、32°C、50%、6か月などの数値、PSEマーク・リコール、NITE の消火・119番の注意が一致。
- 図: aria-label・4 text・caption 英訳。id=arr-mobile-battery-long-life、座標保持。
- 参考資料: `## References`、URL 4件一致、(checked: 2026-12-15)。
- 内部リンク: KEEP 3件（mobile-battery-summer-heat / mobile-battery-checklist / mobile-battery-replacement-timing）はリンク。DROP 2件（tablet-stand-long-life / power-cord-long-life）は「See also」でプレーンテキスト化されておりパケットどおり。
- 日本語残存: なし。

### 4. mobile-battery-replacement-timing → PASS
- front matter: 同上。image=post-56001.svg、permalink `/en/2026/12/15/mobile-battery-replacement-timing/`。
- 本文: 見出し7・表5行・まとめ4項目対応。事故1,860件・約85%・500回/1,000回・80% などの数値が原文と一致。
- 図: aria-label・4 text・caption 英訳。id=arr-mobile-battery-replacement-timing、座標保持。
- 参考資料: `## References`、URL 4件一致、(checked: 2026-12-15)。
- 内部リンク: KEEP 3件（mobile-battery-summer-heat / smartphone-charging-slow / mobile-battery-checklist）はリンク。DROP 2件（power-strip-replacement-timing / tablet-stand-replacement-timing）はプレーンテキストで保持。
- 日本語残存: なし。

### 5. mobile-battery-summer-heat → PASS
- front matter: 同上。image=post-56009.svg、permalink `/en/2026/12/15/mobile-battery-summer-heat/`。
- 本文: 見出し8・表5行・まとめ4項目対応。0℃〜35℃/−20℃〜45℃、6〜8月のピーク、119番などの記述が一致。
- 図: aria-label・4 text・caption 英訳。id=arr-mobile-battery-summer-heat、座標保持。
- 参考資料: `## References`、URL 4件一致、(checked: 2026-12-15)。
- 内部リンク: KEEP 2件（mobile-battery-checklist / laptop-battery-swelling）はリンク。DROP 2件（smartphone-battery-charging-checklist / smartphone-summer-heat）はプレーンテキストで保持。
- 日本語残存: なし。

### 6. mobile-data-usage-check → PASS
- front matter: 同上。category=network、image=post-55011.svg、permalink `/en/2026/12/15/mobile-data-usage-check/`。
- 本文: 見出し7・症状表4行・まとめ4項目対応。Pixel/iPhone の設定経路、データセーバーの説明が一致。
- 図: aria-label・4 text・caption 英訳。id=arr55011、座標保持。
- 参考資料: `## References`、URL 3件一致、(checked: 2026-12-15)。
- 内部リンク: KEEP 4件（wifi-slow-at-night / wifi-5ghz-invisible / iteration-068-home-internet-line / internet-contract-renewal-check）はリンク。DROP 1件（smartphone-wifi-auto-connect-off）はプレーンテキストで保持。
- 日本語残存: なし。

### 7. monitor-arm-layout → PASS
- front matter: 同上。category=desk、image=post-52044.svg、permalink `/en/2026/12/15/monitor-arm-layout/`。
- 本文: 見出し8・表5行・まとめ4項目対応。VESA、肘が直角、画面の上端=目の高さなどの記述が一致。
- 図: aria-label・5 text・caption 英訳。viewBox 0 0 800 160、id=arr-monitor-arm-layout、座標保持。
- 参考資料: `## References`、URL 2件一致、(checked: 2026-12-15)。
- 内部リンク: KEEP 6件すべて `/sns-affiliate-loop/en/...` で正しい。
- 日本語残存: なし。

### 8. monitor-before-reset → PASS
- front matter: 同上。image=post-56014.svg、permalink `/en/2026/12/15/monitor-before-reset/`。
- 本文: 見出し7・表4行・まとめ3項目対応。OSD と OS 設定の区別、BenQ FAQ の説明が一致。
- 図: aria-label・5 text・caption 英訳。id=arr-monitor-before-reset、座標（幅140/100/95など）保持。
- 参考資料: `## References`、URL 3件一致、(checked: 2026-12-15)。
- 内部リンク: KEEP 2件（monitor-too-dark / microphone-before-reset）はリンク。DROP 4件（monitor-not-detected / monitor-calibration-checklist / keyboard-before-reset / mouse-before-reset）はプレーンテキストで保持。
- 日本語残存: なし。

### 9. monitor-cleaning → PASS
- front matter: 同上。image=post-56003.svg、permalink `/en/2026/12/15/monitor-cleaning/`。
- 本文: 見出し8・禁止行為表5行・まとめ5項目対応。70% イソプロピルアルコールとモニター向け案内の差、保証対象外の注意が一致。
- 図: aria-label・4 text・caption 英訳。id=monitor-cleaning-arrow、座標保持。
- 参考資料: `## References`、URL 4件一致、(checked: 2026-12-15)。
- 内部リンク: KEEP 3件（desk-light-cleaning / projector-cleaning / external-hdd-cleaning）はリンク。DROP 3件（screen-cleaning-checklist / monitor-cleaning-kit-checklist / smart-speaker-cleaning）はプレーンテキストで保持。
- 日本語残存: なし。

### 10. monitor-stand-layout → PASS
- front matter: 同上。category=desk、image=post-52213.svg、permalink `/en/2026/12/15/monitor-stand-layout/`。
- 本文: 見出し8・表5行・まとめ5項目対応。20インチ（約50cm）、35度、15〜20度、10〜20度、50〜100cm、20〜40インチの数値が一致。
- 図: aria-label・5 text・caption 英訳。id=arr-monitor-stand-layout、座標保持。
- 参考資料: `## References`、URL 3件一致、(checked: 2026-12-15)。
- 内部リンク: KEEP 3件（iteration-106-home-office-posture / monitor-riser-checklist / monitor-arm-layout）正しい。
- 日本語残存: なし。

### 11. monitor-too-dark → PASS
- front matter: 同上。image=post-54002.svg、permalink `/en/2026/12/15/monitor-too-dark/`。
- 本文: 見出し7・表4行・まとめ4項目対応。ナイトライトは明るさを下げない、デスクトップでは PC 側スライダーが効かない場合がある、などの注意が一致。
- 図: aria-label・4 text・caption 英訳。id=arr54002、座標保持。
- 参考資料: `## References`、URL 2件一致、(checked: 2026-12-15)。
- 内部リンク: KEEP 2件（monitor-checklist / display-resolution-changed）はリンク。DROP 2件（monitor-not-detected / monitor-speaker-no-sound）はプレーンテキストで保持。
- 日本語残存: なし。

### 12. mouse-disconnects → PASS
- front matter: 同上。image=post-56026.svg、permalink `/en/2026/12/15/mouse-disconnects/`。
- 本文: 見出し7・表4行・まとめ4項目対応。2.4GHz 干渉、USB 3.0、ポインター精度などの記述が一致。
- 図: aria-label・4 text・caption 英訳。id=arr52002、座標保持。
- 参考資料: `## References`、URL 3件一致、(checked: 2026-12-15)。
- 内部リンク: KEEP 3件（iteration-105-home-office-peripherals / iteration-079-home-office-pc-maintenance / speaker-hum-noise）はリンク。DROP 5件（mouse-pointer-drift / keyboard-key-repeat / mouse-scroll-jump / mouse-double-click / pc-time-drift）は「See also」でプレーンテキスト化。
- 日本語残存: なし。

### 13. mouse-not-detected → PASS
- front matter: 同上。image=post-56021.svg、permalink `/en/2026/12/15/mouse-not-detected/`。
- 本文: 見出し7・症状表4行・リスト（10秒待つ、ポート、ハブ、電池など）・デバイスマネージャーのコード10/28/43/22・まとめ5項目対応。
- 図: aria-label・4 text・caption 英訳。id=arr-mouse-not-detected、座標保持。
- 参考資料: `## References`、URL 4件一致、(checked: 2026-12-15)。
- 内部リンク: KEEP 3件（usb-device-not-recognized / mouse-disconnects / microphone-not-detected）はリンク。DROP 1件（keyboard-not-detected）はプレーンテキストで保持。
- 日本語残存: なし。

### 14. note-before-start → PASS
- front matter: 同上。category=learn、image=post-52118.svg、permalink `/en/2026/12/15/note-before-start/`。
- 本文: 見出し7・手書き/デジタル比較表4行・まとめ5項目・締めの一文が原文と対応。UNC と Cornell LSC の説明が一致。
- 図: aria-label・4 text・caption 英訳。id=arr-note-before-start、座標保持。
- 参考資料: `## References`、URL 3件一致、(checked: 2026-12-15)。
- 内部リンク: KEEP 5件（reading-before-start / learn-study-note-method / learn-review-notes-method / audiobook-before-start / ebook-before-start）正しい。
- 日本語残存: なし。

### 15. online-course-keep-going → PASS
- front matter: 同上。category=learn、image=post-52106.svg、permalink `/en/2026/12/15/online-course-keep-going/`。
- 本文: 見出し8・つまずき表4行・まとめ4項目対応。20〜30分/最大60分、15分〜1時間、週2〜3回、教育訓練給付金の説明が一致。
- 図: aria-label・10 text（補助ラベル含む）・caption 英訳。id=arr-online-course-keep-going、座標保持。
- 参考資料: `## References`、URL 4件一致、(checked: 2026-12-15)。
- 内部リンク: KEEP 2件（learn-study-time-recording / online-course-restart）はリンク。DROP 1件（online-course-playback-speed-checklist）はプレーンテキストで保持。
- 日本語残存: なし。

## 補足（非ブロッキング）
- 全15本で、日本語版の「この記事にはアフィリエイト広告を含みます。」に代えて、導入文末尾に "This English edition does not carry the Japanese edition's affiliate link." が追加されている。アフィリエイトのない英語版での表記置き換えであり、他の英語版記事全体でも同じ慣例が使われているため、欠落・追加主張としては扱わない。
- 参考資料中の外部リンクには日本語サイト（meti.go.jp、apple.com/jp、eizo.co.jp、benq.com/ja-jp、mhlw.go.jp など）が含まれるが、いずれも原文と同一 URL であり、内部リンクではない。

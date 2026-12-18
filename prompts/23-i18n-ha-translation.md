# Prompt: i18n translation (Japanese article → Hausa edition)

対象範囲: 以下の300本（日本語記事の短い順から選定。先頭の chair-mat-checklist はテンプレート作成済み）。
形式の正本テンプレート: `docs/_posts/2026-12-11-chair-mat-checklist-ha.md`。
言語レジストリと公開ルール: `I18N.md` と `docs/_data/locales.yml`。UI文字列: `docs/_data/ui/ha.yml`。

## 1本ごとの手順

1. 原文（日本語.md）とテンプレート（chair-matのハウサ語版）を読む。
2. ハウサ語版ファイル `docs/_posts/<原文ファイル名ベース>-ha.md` を新規作成する。
   - front matter: `layout: post`、タイトルと説明文を自然なハウサ語に翻訳、
     `category` は原文のまま、`translation_key: <スラッグ>`（日付プレフィックスなし）、
     `lang: ha`、`permalink: /ha/<原文の日付YYYY/MM/DD>/<スラッグ>/`、日付と画像は原文のまま。
   - 原文に `affiliate` / `affiliate_link` / `affiliate_advertiser` がある場合はそのまま引き継ぎ、
     導入文の末尾に開示文 "Wannan labarin ya ƙumshi tallace-tallacen haɗin gwiwa (hanyoyin samfura)." を付ける。
     原文本文末尾の開示行はその位置で同じ文に翻訳する（重複する場合は導入文側の付加を省略してよい）。
     ない場合は付けない。
3. 本文は見出し・表・リスト・まとめまで完全に翻訳する。原文にない主張・価格・仕様を加えない。
   日本固有の制度・機関・税制等は一般化せずハウサ語で忠実に訳す
   （例: Hukumar Kare Masu Amfani ta Japan、Ma'aikatar Lafiya, Aiki da Jin Daɗin Jama'a ta Japan）。
   数値・単位・日付は原文どおり西暦数字で保持する。
4. 内部リンク: 日本語URLへはリンクしない。ハウサ語版が既に存在するスラッグへのリンクだけ
   `/sns-affiliate-loop/ha/<そのスラッグの原文日付YYYY/MM/DD>/<スラッグ>/` にハウサ語アンカーでリンクする
   （baseurl接頭辞 `/sns-affiliate-loop` が必須。front matter の permalink には付けない）。
   存在しないスラッグへのリンクは外してプレーンテキストとして残す。
   「完了済みスラッグ」一覧はこのプロンプト末尾に統合側が追記する。
5. 参考資料は見出しを `## Manazarta` とし、出典名をハウサ語化、URLは原文のまま、
   各行末尾を `(ranar tabbatarwa: YYYY-MM-DD)`（原文の日付）とする。
   注意: 本文の他のh2見出しを `Manazarta...` で始めない（検証ツールが誤検出する）。
6. 原文（日本語版）は編集しない。
7. 他ファイルは編集しない。コミット・pushはしない（統合側がまとめて行う）。

## 完了前チェック

- front matter一式があり `lang: ha` と正しい permalink（`/ha/...`）になっている
- `TODO` / プレースホルダーがない
- `## Manazarta` があり、全出典行にMarkdownリンクURLと ranar tabbatarwa 日付がある
- 日本語URLへのリンクが残っていない（`](/2026/` がない）
- affiliate_link を付けた場合は開示文があること

## エンコーディング必須ルール（文字化け防止）

- 書き込みは **UTF-8（BOM なし）・LF 改行** で行う。読み書き時に `encoding='utf-8'` を明示し、OS 既定のコードページ（Windows の CP932 等）に依存しない。
- 一度書いたテキストを別コードページで再デコードしない（二重デコード禁止）。
- 出力ファイルに文字化けシグネチャ（`U+FFFD` / 私用領域 `U+E000–U+F8FF` / 半角カナ `U+FF61–U+FF9F` / `U+2001` / `U+2181` / `ÁE` / `ﾂｫﾂｻ`）が無いことを確認する。
- ハウサ語の特殊文字（ɓ ɗ ƴ ƙ）とアポストロフィ（'）は正しい文字としてそのまま使う（文字化けではない）。特に文字化けシグネチャに含まれる文字との混同に注意する。
- 詳細: `I18N.md` の「文字化け（エンコーディング破損）の防止策」を参照。

## 対象300本（スラッグ|原文日付）

chair-mat-checklist|2026/12/11
eraser-checklist|2026/12/11
memo-stand-checklist|2026/12/11
desk-shelf-checklist|2026/12/11
stamp-pad-checklist|2026/12/11
ring-notebook-checklist|2026/12/11
masking-tape-checklist|2026/12/11
kraft-paper-checklist|2026/12/11
daily-report-checklist|2026/12/11
report-checklist|2026/12/11
ringi-checklist|2026/12/11
rubber-stamp-checklist|2026/12/11
notice-letter-checklist|2026/12/11
clip-light-checklist|2026/12/11
safety-pin-checklist|2026/12/11
online-printing-checklist|2026/12/11
curve-ruler-checklist|2026/12/11
writing-board-checklist|2026/12/11
pencil-cap-checklist|2026/12/11
push-pin-checklist|2026/12/11
weekly-report-checklist|2026/12/11
highlighter-checklist|2026/12/11
bookmark-checklist|2026/12/11
paper-cutter-checklist|2026/12/11
cable-cover-checklist|2026/12/11
copy-paper-checklist|2026/12/11
electronic-memo-pad-checklist|2026/12/11
awl-checklist|2026/12/11
oil-marker-checklist|2026/12/11
book-cover-checklist|2026/12/11
cloud-pbx-checklist|2026/12/11
cutting-mat-checklist|2026/12/11
desk-tray-checklist|2026/12/11
trackpad-checklist|2026/12/11
easel-checklist|2026/12/11
ring-light-checklist|2026/12/11
adapter-checklist|2026/12/11
work-history-checklist|2026/12/11
business-card-case-checklist|2026/12/11
correction-tape-checklist|2026/12/11
outlet-cover-checklist|2026/12/11
hole-punch-checklist|2026/12/11
planner-checklist|2026/12/11
glue-stick-checklist|2026/12/11
resume-checklist|2026/12/11
card-stand-checklist|2026/12/11
clipboard-checklist|2026/12/11
cork-board-checklist|2026/12/11
projector-checklist|2026/12/11
letter-opener-checklist|2026/12/11
printer-checklist|2026/12/11
ballpoint-refill-checklist|2026/12/11
seal-case-checklist|2026/12/11
video-production-ordering-checklist|2026/12/11
paperweight-checklist|2026/12/11
screen-film-checklist|2026/12/11
graphics-tablet-checklist|2026/12/11
pen-holder-checklist|2026/12/11
seal-mat-checklist|2026/12/11
desk-trash-bin-checklist|2026/12/11
mouse-pad-checklist|2026/12/11
smartwatch-checklist|2026/12/11
hdmi-splitter-checklist|2026/12/11
earphone-checklist|2026/12/11
monitor-cleaner-checklist|2026/12/11
notebook-cover-checklist|2026/12/11
project-file-checklist|2026/12/11
document-case-checklist|2026/12/11
numeric-keypad-checklist|2026/12/11
direct-mail-shipping-checklist|2026/12/11
displayport-cable-checklist|2026/12/11
expense-sheet-checklist|2026/12/11
handheld-cleaner-checklist|2026/12/11
mobile-wifi-router-checklist|2026/12/11
cable-clip-checklist|2026/12/11
calculator-checklist|2026/12/11
cellophane-tape-checklist|2026/12/11
case-file-checklist|2026/12/11
desk-partition-checklist|2026/12/11
ring-file-checklist|2026/12/11
mouse-checklist|2026/12/11
security-camera-checklist|2026/12/11
kvm-switch-checklist|2026/12/11
monitor-riser-checklist|2026/12/11
portable-power-checklist|2026/12/11
thermo-hygrometer-checklist|2026/12/11
wireless-keyboard-checklist|2026/12/11
colored-pencil-checklist|2026/12/12
clip-case-checklist|2026/12/11
letter-case-checklist|2026/12/11
loose-leaf-checklist|2026/12/11
pen-case-checklist|2026/12/11
clear-holder-checklist|2026/12/11
shredder-checklist|2026/12/11
tablet-checklist|2026/12/11
book-stand-checklist|2026/12/11
keyboard-cover-checklist|2026/12/11
headset-stand-checklist|2026/12/11
lan-tester-checklist|2026/12/11
paper-clip-checklist|2026/12/11
seal-ink-checklist|2026/12/11
audiobook-learning-habit|2026/12/11
sound-absorption-panel-checklist|2026/12/11
document-camera-checklist|2026/12/11
technical-course-learning-habit|2026/12/11
tape-dispenser-checklist|2026/12/11
pc-speaker-checklist|2026/12/11
hdmi-cable-checklist|2026/12/11
compass-checklist|2026/12/11
ups-checklist|2026/12/11
usb-extension-checklist|2026/12/11
utility-knife-checklist|2026/12/11
lan-cable-checklist|2026/12/11
cover-letter-checklist|2026/12/11
keyboard-tray-checklist|2026/12/11
laptop-cooling-pad-checklist|2026/12/11
business-opening-notification-checklist|2026/12/11
external-dvd-drive-checklist|2026/12/11
laminator-checklist|2026/12/11
usb-c-cable-checklist|2026/12/11
laptop-stand-checklist|2026/12/11
cup-warmer-checklist|2026/12/11
sd-card-reader-checklist|2026/12/11
security-key-checklist|2026/12/11
power-tap-checklist|2026/12/11
external-hdd-checklist|2026/12/11
online-shop-setup-checklist|2026/12/11
correction-fluid-checklist|2026/12/11
desk-calendar-checklist|2026/12/11
monitor-light-bar-checklist|2026/12/11
bookshelf-checklist|2026/12/11
desk-fan-checklist|2026/12/11
scissors-checklist|2026/12/11
string-file-checklist|2026/12/11
microphone-arm-checklist|2026/12/11
tack-index-checklist|2026/12/11
online-course-playback-speed-checklist|2026/12/13
cable-box-checklist|2026/12/11
stylus-pen-checklist|2026/12/11
usb-c-hub-checklist|2026/12/11
usb-memory-checklist|2026/12/11
voice-recorder-meeting-notes-checklist|2026/12/11
wifi-repeater-checklist|2026/12/11
wireless-charger-checklist|2026/12/11
mail-delivery-checklist|2026/12/11
minutes-checklist|2026/12/11
mobile-battery-checklist|2026/12/11
payroll-outsourcing-checklist|2026/12/11
air-purifier-checklist|2026/12/11
usb-charger-checklist|2026/12/11
scanner-checklist|2026/12/11
ballpoint-pen-checklist|2026/12/11
internet-fax-usage-checklist|2026/12/11
pencil-sharpener-checklist|2026/12/11
smartphone-tripod-checklist|2026/12/11
dehumidifier-checklist|2026/12/11
wireless-lan-adapter-checklist|2026/12/11
learning-note-index-checklist|2026/12/13
rental-space-checklist|2026/12/11
portable-monitor-checklist|2026/12/11
printer-stand-checklist|2026/12/11
webcam-cover-checklist|2026/12/11
electronic-dictionary-checklist|2026/12/11
label-printer-checklist|2026/12/11
external-ssd-checklist|2026/12/11
business-card-folder-checklist|2026/12/11
binder-checklist|2026/12/11
flash-card-checklist|2026/12/11
qualification-learning-habit|2026/12/11
wall-clock-checklist|2026/12/12
app-development-ordering-checklist|2026/12/11
kitchen-timer-checklist|2026/12/12
rental-office-meeting-checklist|2026/12/11
exam-score-weighting-study-priority-checklist|2026/12/13
sandpaper-checklist|2026/12/11
smart-home-device-checklist|2026/12/11
box-file-checklist|2026/12/11
pencil-holder-checklist|2026/12/11
pipe-file-checklist|2026/12/11
tablet-case-checklist|2026/12/11
floor-cushion-checklist|2026/12/12
meeting-scheduling-checklist|2026/12/11
file-stand-checklist|2026/12/11
sales-report-checklist|2026/12/11
desk-whiteboard-checklist|2026/12/11
keyboard-checklist|2026/12/11
phone-forwarding-checklist|2026/12/11
meeting-recording-retention-checklist|2026/12/12
cushion-envelope-checklist|2026/12/11
fixed-ip-vpn-checklist|2026/12/11
smartphone-gimbal-checklist|2026/12/11
iteration-137-home-office-digital-detox|2026/12/09
air-duster-checklist|2026/12/11
pen-pot-checklist|2026/12/11
procedure-checklist|2026/12/11
iteration-133-home-office-invoice|2026/12/09
vga-cable-checklist|2026/12/11
commute-time-learning-checklist|2026/12/13
cable-tray-checklist|2026/12/11
desk-clock-checklist|2026/12/11
tracing-paper-checklist|2026/12/11
whiteboard-eraser-checklist|2026/12/11
triangle-ruler-checklist|2026/12/11
footrest-checklist|2026/12/11
proofreading-writing-checklist|2026/12/11
page-marker-checklist|2026/12/11
clear-book-checklist|2026/12/11
magnetic-clip-checklist|2026/12/11
document-tray-checklist|2026/12/11
masking-film-tape-checklist|2026/12/11
mesh-wifi-checklist|2026/12/11
rubber-band-checklist|2026/12/11
liquid-glue-checklist|2026/12/11
ipv4-over-ipv6-method-checklist|2026/12/13
book-light-checklist|2026/12/11
electronic-contract-checklist|2026/12/11
online-exam-environment-checklist|2026/12/13
iteration-141-home-office-hp|2026/12/09
hanging-file-checklist|2026/12/11
desk-heater-checklist|2026/12/11
mechanical-pencil-checklist|2026/12/11
ipv6-connection-checklist|2026/12/12
desk-humidifier-checklist|2026/12/11
laptop-checklist|2026/12/11
smartphone-stand-checklist|2026/12/11
under-monitor-storage-checklist|2026/12/11
iteration-121-home-office-knowledge|2026/12/09
flashcard-checklist|2026/12/11
trackball-checklist|2026/12/11
exam-application-procedure-checklist|2026/12/13
drawing-paper-checklist|2026/12/11
ai-article-writing-checklist|2026/12/11
graph-paper-checklist|2026/12/11
external-drive-safe-removal-checklist|2026/12/13
binder-clip-checklist|2026/12/11
home-nas-backup-checklist|2026/12/11
japanese-dictionary-checklist|2026/12/11
virtual-office-address-checklist|2026/12/11
letter-file-checklist|2026/12/11
laptop-lock-checklist|2026/12/11
whiteboard-marker-checklist|2026/12/11
gadget-pouch-checklist|2026/12/11
ruler-checklist|2026/12/11
pocket-file-checklist|2026/12/11
desk-mat-checklist|2026/12/11
mouse-bungee-checklist|2026/12/11
fountain-pen-ink-checklist|2026/12/11
staple-refill-checklist|2026/12/11
card-ring-checklist|2026/12/11
desk-mirror-checklist|2026/12/11
stapler-checklist|2026/12/11
scale-checklist|2026/12/12
business-new-year-card-printing|2026/12/11
drafting-pen-checklist|2026/12/11
internet-contract-penalty-checklist|2026/12/13
hourglass-checklist|2026/12/12
iteration-125-home-office-quality|2026/12/09
bookend-checklist|2026/12/11
magnetic-board-checklist|2026/12/11
red-sheet-checklist|2026/12/11
usb-wifi-adapter-checklist|2026/12/13
document-file-checklist|2026/12/11
laptop-bag-checklist|2026/12/11
headphone-stand-checklist|2026/12/11
laptop-battery-gauge-checklist|2026/12/13
wood-glue-checklist|2026/12/11
freelance-payment-terms-checklist|2026/12/12
cable-tie-checklist|2026/12/11
cable-holder-checklist|2026/12/11
audio-interface-checklist|2026/12/11
sketchbook-checklist|2026/12/12
proposal-checklist|2026/12/11
name-card-stand-checklist|2026/12/11
english-app-practice-habit|2026/12/11
monitor-refresh-rate-checklist|2026/12/13
online-english-conversation-habit|2026/12/11
charging-station-checklist|2026/12/11
iteration-135-home-office-security-policy|2026/12/09
keyboard-jis-us-layout-checklist|2026/12/13
cpi-digital-cost-data|2026/12/17
staple-remover-checklist|2026/12/11
greeting-letter-checklist|2026/12/11
index-tab-checklist|2026/12/11
wireless-pointer-checklist|2026/12/11
protractor-checklist|2026/12/11
webcam-light-checklist|2026/12/11
double-sided-tape-checklist|2026/12/11
iteration-128-home-office-marketing|2026/12/09
inquiry-form-checklist|2026/12/11
consumption-tax-taxable-status-checklist|2026/12/13
desk-light-checklist|2026/12/11
under-desk-storage-checklist|2026/12/11
foot-warmer-checklist|2026/12/11
screen-flicker-checklist|2026/12/13
japanese-ime-conversion-checklist|2026/12/12
thank-you-letter-checklist|2026/12/11
file-box-checklist|2026/12/11
pencil-checklist|2026/12/11
headphone-checklist|2026/12/11
iteration-078-home-office-pc-choice|2026/12/09

## 完了済みスラッグ

chair-mat-checklist|2026/12/11
eraser-checklist|2026/12/11
memo-stand-checklist|2026/12/11
desk-shelf-checklist|2026/12/11
stamp-pad-checklist|2026/12/11
ring-notebook-checklist|2026/12/11
masking-tape-checklist|2026/12/11
kraft-paper-checklist|2026/12/11
daily-report-checklist|2026/12/11
report-checklist|2026/12/11
ringi-checklist|2026/12/11
rubber-stamp-checklist|2026/12/11
notice-letter-checklist|2026/12/11
clip-light-checklist|2026/12/11
safety-pin-checklist|2026/12/11
online-printing-checklist|2026/12/11
curve-ruler-checklist|2026/12/11
writing-board-checklist|2026/12/11
pencil-cap-checklist|2026/12/11
push-pin-checklist|2026/12/11
weekly-report-checklist|2026/12/11
highlighter-checklist|2026/12/11
bookmark-checklist|2026/12/11
paper-cutter-checklist|2026/12/11
cable-cover-checklist|2026/12/11
copy-paper-checklist|2026/12/11
electronic-memo-pad-checklist|2026/12/11
awl-checklist|2026/12/11
oil-marker-checklist|2026/12/11
book-cover-checklist|2026/12/11
cloud-pbx-checklist|2026/12/11
cutting-mat-checklist|2026/12/11
desk-tray-checklist|2026/12/11
correction-tape-checklist|2026/12/11
trackpad-checklist|2026/12/11
easel-checklist|2026/12/11

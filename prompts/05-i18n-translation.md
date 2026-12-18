# Prompt: i18n translation (Japanese article → English edition)

対象範囲: `docs/_posts/` の日本語記事すべて（固定200本＋2026-12-11以降の新規記事を含む）。新規記事の未翻訳は `node scripts/translation-status.js --lang=<code>` で確認して追加する。
形式の正本テンプレート: `docs/_posts/2026-12-11-chair-mat-checklist-en.md`。
言語レジストリと公開ルール: `I18N.md` と `docs/_data/locales.yml`。

## 1本ごとの手順

1. 原文（日本語.md）とテンプレート（chair-mat英語版）を読む。
2. 英語版ファイル `docs/_posts/<原文ファイル名ベース>-en.md` を新規作成する。
   - front matter: `layout: post`、タイトルと説明文を自然な英語に翻訳、
     `category` は原文のまま、`translation_key: <スラッグ>`（日付プレフィックスなし）、
     `lang: en`、`permalink: /en/2026/12/11/<スラッグ>/`、日付と画像は原文のまま。
   - アフィリエイト欄は原文からコピーしない。広告は `ADS.md` の選定記録に従い、記事テーマに合う既存プログラムを別工程で割り当てる（2026-12-17変更）。
     割り当て済みの記事には英語の開示文 `This article contains affiliate advertising (product links).` が本文冒頭に入っている。原文の日本語開示文は訳さない。
3. 本文は見出し・表・リスト・まとめまで完全に翻訳する。原文にない主張・価格・仕様を加えない。
4. 内部リンク: 日本語URLへはリンクしない。英語版が存在する（または今回のバッチで作成される）
   スラッグへのリンクは `/en/2026/12/11/<スラッグ>/` に英語アンカーでリンクする。
   それ以外はリンクを外してプレーンテキストとして残す。
   英語版スラッグ一覧（このリストと担当割り当て内のバッチ内スラッグへのリンク可）:
   audiobook-learning-habit, binder-checklist, bookend-checklist, business-card-case-checklist,
   business-opening-notification-checklist, calculator-checklist, chair-mat-checklist,
   cloud-pbx-checklist, data-entry-outsourcing-checklist, desk-clock-checklist, desk-mat-checklist,
   desk-mirror-checklist, desk-trash-bin-checklist, desk-tray-checklist, desk-whiteboard-checklist,
   direct-mail-shipping-checklist, document-case-checklist, electronic-memo-pad-checklist,
   english-app-practice-habit, external-hdd-checklist, foot-warmer-checklist, handheld-cleaner-checklist,
   hdmi-cable-checklist, hdmi-splitter-checklist, headphone-checklist, internet-fax-usage-checklist,
   kvm-switch-checklist, lan-cable-checklist, lan-tester-checklist, logistics-warehouse-checklist,
   mail-delivery-checklist, mesh-wifi-checklist, mobile-wifi-router-checklist, monitor-riser-checklist,
   numeric-keypad-checklist, online-printing-checklist, online-shop-setup-checklist, paper-cutter-checklist,
   payroll-outsourcing-checklist, pc-microphone-checklist, pen-holder-checklist, portable-power-checklist,
   projector-checklist, ring-light-checklist, screen-film-checklist, shredder-checklist,
   sound-absorption-panel-checklist, stylus-pen-checklist, tablet-checklist,
   technical-course-learning-habit, thermo-hygrometer-checklist, trackball-checklist, ups-checklist,
   usb-c-cable-checklist, usb-c-hub-checklist, video-production-ordering-checklist,
   voice-recorder-meeting-notes-checklist, wireless-charger-checklist,
   app-development-ordering-checklist, book-light-checklist, book-stand-checklist,
   charging-station-checklist, desk-partition-checklist, footrest-checklist,
   graphics-tablet-checklist, keyboard-cover-checklist, pc-speaker-checklist, power-tap-checklist,
   printer-stand-checklist, qualification-learning-habit, rental-space-checklist, usb-charger-checklist,
   usb-memory-checklist, webcam-cover-checklist,
   cable-holder-checklist, desk-fan-checklist, desk-humidifier-checklist, headphone-stand-checklist,
   inquiry-form-checklist, laminator-checklist, laptop-cooling-pad-checklist, meeting-scheduling-checklist,
   microphone-arm-checklist, rental-office-meeting-checklist, rental-server-contract-checklist,
   sd-card-reader-checklist, smart-home-device-checklist, smartphone-stand-checklist,
   switching-hub-checklist, wireless-keyboard-checklist,
   cup-warmer-checklist, desk-calendar-checklist, electronic-dictionary-checklist,
   external-ssd-checklist, fixed-ip-vpn-checklist, iteration-133-home-office-invoice (12/09),
   iteration-137-home-office-digital-detox (12/09), keyboard-tray-checklist, laptop-lock-checklist,
   monitor-light-bar-checklist, phone-forwarding-checklist, scanner-checklist, security-key-checklist,
   smartphone-tripod-checklist, tablet-case-checklist, tablet-stand-checklist,
   ai-article-writing-checklist, air-purifier-checklist, electronic-contract-checklist,
   file-stand-checklist, home-nas-backup-checklist, iteration-121-home-office-knowledge (12/09),
   iteration-125-home-office-quality (12/09), iteration-141-home-office-hp (12/09),
   label-printer-checklist, laptop-stand-checklist, mobile-battery-checklist,
   portable-monitor-checklist, proofreading-writing-checklist, smartphone-gimbal-checklist,
   virtual-office-address-checklist, wireless-pointer-checklist,
   domain-registration-checklist, ebook-learning-habit, iteration-089-home-office-lighting (12/09),
   iteration-090-standing-desk-converter (12/09), iteration-101-home-office-plants (12/09),
   iteration-103-home-office-drawer-organization (12/09), iteration-104-home-office-productivity (12/09),
   iteration-105-home-office-peripherals (12/09), iteration-107-home-office-communication (12/09),
   iteration-108-home-office-scheduling (12/09), iteration-120-home-office-finance (12/09),
   iteration-124-home-office-stress (12/09), iteration-126-home-office-data (12/09),
   iteration-066-used-pc-windows11 (12/09), iteration-069-video-school-checklist (12/09),
   iteration-070-home-office-expenses (12/09), iteration-082-home-office-line-switch (12/09),
   iteration-083-home-office-power (12/09), iteration-114-home-office-learning (12/09),
   iteration-115-home-office-freelance-business (12/09), iteration-117-home-office-focus (12/09),
   iteration-118-home-office-side-business (12/09), iteration-122-home-office-environment (12/09),
   iteration-139-home-office-network (12/09), iteration-142-affiliate-advertising-checklist (12/10),
   iteration-143-work-start-check (12/11), iteration-144-web-meeting-audio-check (12/11)
   iteration-131-home-office-collaboration (12/09), iteration-136-home-office-motivation (12/09),
   iteration-138-home-office-device-maintenance (12/09),
   business-card-ordering-checklist, business-new-year-card-printing, cloud-storage-sharing-checklist,
   fixed-ip-vpn-checklist, iteration-072-telework-work-hours (12/09), iteration-073-home-wifi-security (12/09),
   iteration-078-home-office-pc-choice (12/09), iteration-079-home-office-pc-maintenance (12/09),
   iteration-080-home-office-website-checklist (12/09), iteration-102-home-office-stretch (12/09),
   iteration-110-home-office-workstation-assessment (12/09), iteration-128-home-office-marketing (12/09),
   iteration-129-home-office-tool (12/09), iteration-130-home-office-self-management (12/09),
   iteration-135-home-office-security-policy (12/09), online-english-conversation-habit,
   printer-ink-cost-management,
   freelance-work-ordering-checklist, iteration-074-video-edit-pc (12/09),
   iteration-075-home-office-security (12/09), iteration-076-home-office-fraud (12/09),
   iteration-077-home-office-chair (12/09), iteration-086-home-office-monitor-arm (12/09),
   iteration-087-home-office-desk-organization (12/09), iteration-091-home-office-chair (12/09),
   iteration-092-home-office-webcam (12/09), iteration-093-home-office-wrist-rest (12/09),
   iteration-099-home-office-blue-light (12/09), iteration-100-home-office-pc-maintenance (12/09),
   iteration-127-home-office-client (12/09), iteration-132-home-office-content-marketing (12/09),
   iteration-134-home-office-invoicing (12/09), vpn-for-remote-work-checklist,
   iteration-067-home-desk-checklist (12/09), iteration-068-home-internet-line (12/09),
   iteration-071-invoice-practice (12/09), iteration-081-home-office-backup (12/09),
   iteration-085-home-office-cable-management (12/09), iteration-088-home-office-input-devices (12/09),
   iteration-097-home-office-privacy-filter (12/09), iteration-098-home-office-headset (12/09),
   iteration-106-home-office-posture (12/09), iteration-109-home-office-communication-tools (12/09),
   iteration-112-home-office-ergonomics-accessories (12/09), iteration-113-home-office-work-life-balance (12/09),
   iteration-116-home-office-network-security (12/09), iteration-119-home-office-research (12/09),
   iteration-123-home-office-productivity (12/09), iteration-140-home-office-learning-plan (12/09)
5. 参考資料は見出しを `## References` とし、出典名を英語化、URLは原文のまま、
   各行末尾を `(checked: YYYY-MM-DD)`（原文の日付）とする。
6. 原文の front matter に `translation_key: <スラッグ>` を `category:` の直後へ追加する。
   原文の他は変更しない。
7. 他ファイルは編集しない。コミット・pushはしない（統合側がまとめて行う）。

## 完了前チェック

- front matter一式があり `lang: en` と正しい permalink になっている
- アフィリエイト欄はテーマに合う既存プログラムのもの（`ADS.md` に記録済み）、`TODO` / プレースホルダーがない
- `## References` があり、全出典行にMarkdownリンクURLと checked 日付がある
- 日本語URLへのリンクが残っていない（`](/2026/` がない）

## エンコーディング必須ルール（文字化け防止）

- 書き込みは **UTF-8（BOM なし）・LF 改行** で行う。読み書き時に `encoding='utf-8'` を明示し、OS 既定のコードページ（Windows の CP932 等）に依存しない。
- 一度書いたテキストを別コードページで再デコードしない（二重デコード禁止）。
- 出力ファイルに文字化けシグネチャ（`U+FFFD` / 私用領域 `U+E000–U+F8FF` / 半角カナ `U+FF61–U+FF9F` / `U+2001` / `U+2181` / `ÁE` / `ﾂｫﾂｻ`）が無いことを確認する。
- 詳細: `I18N.md` の「文字化け（エンコーディング破損）の原因と防止策」を参照。

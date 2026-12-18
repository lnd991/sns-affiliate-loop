# Prompt: i18n translation (Japanese article → Italian edition)

対象範囲: `docs/_posts/` の日本語記事200本（固定範囲。201本目以降の新規記事は保留・翻訳しない）。
形式の正本テンプレート: `docs/_posts/2026-12-11-chair-mat-checklist-it.md`。
言語レジストリと公開ルール: `I18N.md` と `docs/_data/locales.yml`。UI文字列: `docs/_data/ui/it.yml`。

## 1本ごとの手順

1. 原文（日本語.md）とテンプレート（chair-matイタリア語版）を読む。
2. イタリア語版ファイル `docs/_posts/<原文ファイル名ベース>-it.md` を新規作成する。
   - front matter: `layout: post`、タイトルと説明文を自然なイタリア語（標準的なイタリア語文体、ラテン文字）に翻訳、
     `category` は原文のまま、`translation_key: <スラッグ>`（日付プレフィックスなし）、
     `lang: it`、`permalink: /it/<原文の日付YYYY/MM/DD>/<スラッグ>/`、日付と画像は原文のまま。
   - `affiliate` / `affiliate_link` / `affiliate_advertiser` は付けない。
   - 原文に `affiliate_link` がある場合、導入文の末尾に
     "Questa edizione italiana non include il link di affiliazione dell'edizione giapponese." を付け、
     原文のアフィリエイト開示文は省く。ない場合は付けない。
3. 本文は見出し・表・リスト・まとめまで完全に翻訳する（イタリア語）。原文にない主張・価格・仕様を加えない。
   日本固有の制度・機関・税制等は、一般化せず原文のままイタリア語で忠実に訳す
   （例: Agenzia giapponese per i consumatori (Consumer Affairs Agency)、Ministero giapponese della salute, del lavoro e del welfare、Agenzia nazionale giapponese delle entrate）。数字・単位は原文どおり西暦数字で保持する。
4. 内部リンク: 日本語URLへはリンクしない。イタリア語版が存在する（または今回のバッチで作成される）
   スラッグへのリンクは `/it/<そのスラッグの原文日付YYYY/MM/DD>/<スラッグ>/` にイタリア語アンカーでリンクする。
   それ以外はリンクを外してプレーンテキストとして残す。
   イタリア語版スラッグ一覧（このリストと担当割り当て内のバッチ内スラッグへのリンク可）:
   chair-mat-checklist
   第1バッチ（2026-12-11日付のスラッグ、`it`に追加）:
     online-printing-checklist, cloud-pbx-checklist, bookend-checklist, paper-cutter-checklist,
     video-production-ordering-checklist, direct-mail-shipping-checklist,
     thermo-hygrometer-checklist, business-card-case-checklist, calculator-checklist,
     desk-tray-checklist, foot-warmer-checklist, binder-checklist, hdmi-splitter-checklist,
     pen-holder-checklist, data-entry-outsourcing-checklist
   第2バッチ（2026-12-11日付のスラッグ、`it`に追加）:
     electronic-memo-pad-checklist, ring-light-checklist, tablet-checklist,
     logistics-warehouse-checklist, audiobook-learning-habit, numeric-keypad-checklist,
     ups-checklist, document-case-checklist, projector-checklist, desk-trash-bin-checklist,
     kvm-switch-checklist, business-opening-notification-checklist, usb-c-cable-checklist,
     headphone-checklist, trackball-checklist, desk-mirror-checklist
   第3バッチ（2026-12-11日付のスラッグ、`it`に追加）:
     desk-whiteboard-checklist, monitor-riser-checklist, desk-mat-checklist,
     desk-clock-checklist, technical-course-learning-habit, lan-tester-checklist,
     online-shop-setup-checklist, screen-film-checklist, english-app-practice-habit,
     pc-microphone-checklist, stylus-pen-checklist, usb-c-hub-checklist,
     voice-recorder-meeting-notes-checklist, wireless-charger-checklist,
     mail-delivery-checklist, shredder-checklist
   第4バッチ（2026-12-11日付のスラッグ、`it`に追加）:
     sound-absorption-panel-checklist, hdmi-cable-checklist, portable-power-checklist,
     lan-cable-checklist, payroll-outsourcing-checklist, footrest-checklist,
     pc-speaker-checklist, usb-charger-checklist, external-hdd-checklist,
     mobile-wifi-router-checklist, internet-fax-usage-checklist, book-stand-checklist,
     handheld-cleaner-checklist, mesh-wifi-checklist, rental-space-checklist,
     usb-memory-checklist
   第5バッチ（2026-12-11日付のスラッグ、`it`に追加）:
     graphics-tablet-checklist, power-tap-checklist, printer-stand-checklist,
     book-light-checklist, keyboard-cover-checklist, webcam-cover-checklist,
     laminator-checklist, charging-station-checklist, desk-partition-checklist,
     cable-holder-checklist, desk-fan-checklist, inquiry-form-checklist,
     qualification-learning-habit, wireless-keyboard-checklist,
     laptop-cooling-pad-checklist, switching-hub-checklist
   第6バッチ（2026-12-11日付のスラッグ、`it`に追加）:
     desk-humidifier-checklist, smartphone-stand-checklist, app-development-ordering-checklist,
     rental-server-contract-checklist, rental-office-meeting-checklist, microphone-arm-checklist,
     sd-card-reader-checklist, smart-home-device-checklist, headphone-stand-checklist,
     keyboard-tray-checklist, tablet-case-checklist, external-ssd-checklist,
     meeting-scheduling-checklist, desk-calendar-checklist, scanner-checklist,
     cup-warmer-checklist
   第7バッチ（`it`に追加。iteration-133とiteration-137は2026-12-09日付）:
     laptop-lock-checklist, security-key-checklist, electronic-dictionary-checklist,
     smartphone-tripod-checklist, phone-forwarding-checklist, tablet-stand-checklist,
     fixed-ip-vpn-checklist, air-purifier-checklist, monitor-light-bar-checklist,
     iteration-133-home-office-invoice (12/09), wireless-pointer-checklist,
     laptop-stand-checklist, proofreading-writing-checklist, mobile-battery-checklist,
     label-printer-checklist, iteration-137-home-office-digital-detox (12/09)
   第8バッチ（日付は各スラッグの原文日付。iteration-* は 12/09、その他は 12/11）:
     iteration-121-home-office-knowledge (12/09), electronic-contract-checklist,
     portable-monitor-checklist, file-stand-checklist, ai-article-writing-checklist,
     iteration-141-home-office-hp (12/09), smartphone-gimbal-checklist,
     home-nas-backup-checklist, virtual-office-address-checklist,
     iteration-125-home-office-quality (12/09), cloud-storage-sharing-checklist,
     online-english-conversation-habit, iteration-073-home-wifi-security (12/09),
     iteration-072-telework-work-hours (12/09), iteration-128-home-office-marketing (12/09),
     business-new-year-card-printing
   第9バッチ（iteration-* は原則12/09、business-card-ordering / printer-ink-cost-management / domain-registration は12/11）:
     iteration-135-home-office-security-policy (12/09), business-card-ordering-checklist,
     iteration-129-home-office-tool (12/09), iteration-078-home-office-pc-choice (12/09),
     iteration-079-home-office-pc-maintenance (12/09), printer-ink-cost-management,
     iteration-130-home-office-self-management (12/09), iteration-080-home-office-website-checklist (12/09),
     iteration-102-home-office-stretch (12/09), iteration-126-home-office-data (12/09),
     iteration-110-home-office-workstation-assessment (12/09), iteration-136-home-office-motivation (12/09),
     iteration-101-home-office-plants (12/09), domain-registration-checklist,
     iteration-131-home-office-collaboration (12/09), iteration-108-home-office-scheduling (12/09)
   第10バッチ（iteration-* は12/09、ebook-learning-habit は12/11）:
     iteration-103-home-office-drawer-organization (12/09), ebook-learning-habit,
     iteration-089-home-office-lighting (12/09), iteration-120-home-office-finance (12/09),
     iteration-090-standing-desk-converter (12/09), iteration-105-home-office-peripherals (12/09),
     iteration-138-home-office-device-maintenance (12/09), iteration-124-home-office-stress (12/09),
     iteration-107-home-office-communication (12/09), iteration-104-home-office-productivity (12/09),
     iteration-127-home-office-client (12/09), iteration-074-video-edit-pc (12/09),
     iteration-086-home-office-monitor-arm (12/09), iteration-075-home-office-security (12/09),
     iteration-134-home-office-invoicing (12/09), iteration-093-home-office-wrist-rest (12/09)
   第11バッチ（iteration-* は12/09、freelance-work-ordering / vpn-for-remote-work は12/11）:
     iteration-077-home-office-chair (12/09), iteration-076-home-office-fraud (12/09),
     freelance-work-ordering-checklist, iteration-100-home-office-pc-maintenance (12/09),
     iteration-132-home-office-content-marketing (12/09), iteration-092-home-office-webcam (12/09),
     vpn-for-remote-work-checklist, iteration-091-home-office-chair (12/09),
     iteration-098-home-office-headset (12/09), iteration-071-invoice-practice (12/09),
     iteration-099-home-office-blue-light (12/09), iteration-087-home-office-desk-organization (12/09),
     iteration-106-home-office-posture (12/09), iteration-109-home-office-communication-tools (12/09),
     iteration-088-home-office-input-devices (12/09), iteration-068-home-internet-line (12/09)
   第12バッチ（すべて2026-12-09日付の iteration-*）:
     iteration-116-home-office-network-security, iteration-097-home-office-privacy-filter,
     iteration-123-home-office-productivity, iteration-112-home-office-ergonomics-accessories,
     iteration-067-home-desk-checklist, iteration-081-home-office-backup,
     iteration-119-home-office-research, iteration-085-home-office-cable-management,
     iteration-140-home-office-learning-plan, iteration-113-home-office-work-life-balance,
     iteration-139-home-office-network, iteration-066-used-pc-windows11,
     iteration-115-home-office-freelance-business, iteration-083-home-office-power,
     iteration-114-home-office-learning, iteration-122-home-office-environment
   第13バッチ（最終8本。iteration-070/117/082/069/118 は12/09、iteration-143/144 は12/11、iteration-142 は12/10）:
     iteration-070-home-office-expenses (12/09), iteration-143-work-start-check (12/11),
     iteration-117-home-office-focus (12/09), iteration-082-home-office-line-switch (12/09),
     iteration-069-video-school-checklist (12/09), iteration-118-home-office-side-business (12/09),
     iteration-144-web-meeting-audio-check (12/11), iteration-142-affiliate-advertising-checklist (12/10)
  （各バッチは挿入順に累積する。最終バッチ完了時点で全200本）
5. 参考資料は見出しを `## Fonti` とし、出典名をイタリア語化、URLは原文のまま、
   各行末尾を `(verificato il: YYYY-MM-DD)`（原文の日付）とする。
6. 原文（日本語版）は編集しない。`translation_key` は英語フェーズで全200本に付与済み。
7. 他ファイルは編集しない。コミット・pushはしない（統合側がまとめて行う）。

## 完了前チェック

- front matter一式があり `lang: it` と正しい permalink `/it/...` になっている
- `affiliate_link` がない、`TODO` / プレースホルダーがない
- `## Fonti` があり、全出典行にMarkdownリンクURLと verificato il 日付がある
- 日本語URLへのリンクが残っていない（`](/2026/` がない）
- 本文に日本語URLへのリンクや日本語のアンカーが残っていない

## エンコーディング必須ルール（文字化け防止）

- 書き込みは **UTF-8（BOM なし）・LF 改行** で行う。読み書き時に `encoding='utf-8'` を明示し、OS 既定のコードページ（Windows の CP932 等）に依存しない。
- 一度書いたテキストを別コードページで再デコードしない（二重デコード禁止）。
- 出力ファイルに文字化けシグネチャ（`U+FFFD` / 私用領域 `U+E000–U+F8FF` / 半角カナ `U+FF61–U+FF9F` / `U+2001` / `U+2181` / `ÁE` / `ﾂｫﾂｻ`）が無いことを確認する。
- 詳細: `I18N.md` の「文字化け（エンコーディング破損）の原因と防止策」を参照。

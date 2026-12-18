# Prompt: i18n translation (Japanese article → Portuguese (Brazil) edition)

対象範囲: `docs/_posts/` の日本語記事すべて（固定200本＋2026-12-11以降の新規記事を含む）。新規記事の未翻訳は `node scripts/translation-status.js --lang=<code>` で確認して追加する。
形式の正本テンプレート: `docs/_posts/2026-12-11-chair-mat-checklist-pt-br.md`。
言語レジストリと公開ルール: `I18N.md` と `docs/_data/locales.yml`。UI文字列: `docs/_data/ui/pt-BR.yml`。
手順書: `prompts/07-next-languages-handoff.md`。

## 1本ごとの手順

1. 原文（日本語.md）とテンプレート（chair-matポルトガル語版）を読む。
2. ポルトガル語（ブラジル）版ファイル `docs/_posts/<原文ファイル名ベース>-pt-br.md` を新規作成する。
   - front matter: `layout: post`、タイトルと説明文を自然なブラジルポルトガル語に翻訳、
     `category` は原文のまま、`translation_key: <スラッグ>`（日付プレフィックスなし）、
     `lang: pt-BR`、`permalink: /pt-br/<原文の日付YYYY/MM/DD>/<スラッグ>/`、日付と画像は原文のまま。
   - `affiliate` / `affiliate_link` / `affiliate_advertiser` は付けない。
   - 原文に `affiliate_link` がある場合、導入文の末尾に
     "Esta edição em português não inclui o link de afiliado da edição japonesa."
     を付け、原文のアフィリエイト開示文は省く。ない場合は付けない。
3. 本文は見出し・表・リスト・まとめまで完全に翻訳する。原文にない主張・価格・仕様を加えない。
   日本固有の制度・機関・税制等は、一般化せず原文のままポルトガル語で忠実に訳す
   （例: Agência de Assuntos do Consumidor do Japão、Ministério da Saúde, Trabalho e Bem-Estar do Japão）。
   数値・単位・日付は原文どおり西暦数字で保持する。
4. 内部リンク: 日本語URLへはリンクしない。ポルトガル語版が存在する（または今回のバッチで作成される）
   スラッグへのリンクは `/pt-br/<そのスラッグの原文日付YYYY/MM/DD>/<スラッグ>/` にポルトガル語アンカーでリンクする。
   それ以外はリンクを外してプレーンテキストとして残す。
   ポルトガル語版スラッグ一覧（このリストと担当割り当て内のバッチ内スラッグへのリンク可）:
   chair-mat-checklist
 第1バッチ（2026-12-11日付のスラッグ）:
    bookend-checklist, paper-cutter-checklist, desk-tray-checklist,
    business-card-case-checklist, online-printing-checklist, ring-light-checklist,
    electronic-memo-pad-checklist, calculator-checklist, pen-holder-checklist,
    thermo-hygrometer-checklist, hdmi-splitter-checklist,
    video-production-ordering-checklist, binder-checklist,
    desk-whiteboard-checklist, ups-checklist, tablet-checklist
 第2バッチ（2026-12-11日付のスラッグ）:
    desk-trash-bin-checklist, numeric-keypad-checklist, cloud-pbx-checklist,
    projector-checklist, desk-mirror-checklist, foot-warmer-checklist,
    trackball-checklist, usb-c-cable-checklist, monitor-riser-checklist,
    screen-film-checklist, kvm-switch-checklist, mobile-wifi-router-checklist,
    handheld-cleaner-checklist, sound-absorption-panel-checklist,
    desk-partition-checklist, document-case-checklist
 第3バッチ（2026-12-11日付のスラッグ）:
    shredder-checklist, keyboard-cover-checklist, pc-speaker-checklist,
    desk-mat-checklist, headphone-checklist, desk-clock-checklist,
    audiobook-learning-habit, portable-power-checklist, webcam-cover-checklist,
    lan-tester-checklist, graphics-tablet-checklist,
    business-opening-notification-checklist, wireless-charger-checklist,
    pc-microphone-checklist, direct-mail-shipping-checklist, footrest-checklist
 第4バッチ（2026-12-11日付のスラッグ）:
    lan-cable-checklist, usb-c-hub-checklist, stylus-pen-checklist,
    book-stand-checklist, wireless-keyboard-checklist, hdmi-cable-checklist,
    printer-stand-checklist, data-entry-outsourcing-checklist,
    charging-station-checklist, mesh-wifi-checklist, smartphone-stand-checklist,
    external-hdd-checklist, english-app-practice-habit, usb-charger-checklist,
    keyboard-tray-checklist, cable-holder-checklist
 第5バッチ（2026-12-11日付のスラッグ）:
    laptop-cooling-pad-checklist, headphone-stand-checklist,
    logistics-warehouse-checklist, laminator-checklist, switching-hub-checklist,
    book-light-checklist, voice-recorder-meeting-notes-checklist,
    usb-memory-checklist, cup-warmer-checklist, laptop-stand-checklist,
    payroll-outsourcing-checklist, power-tap-checklist,
    desk-humidifier-checklist, microphone-arm-checklist,
    wireless-pointer-checklist, technical-course-learning-habit
 第6バッチ（2026-12-11日付のスラッグ）:
    desk-calendar-checklist, sd-card-reader-checklist, laptop-lock-checklist,
    tablet-stand-checklist, security-key-checklist, tablet-case-checklist,
    rental-space-checklist, qualification-learning-habit, desk-fan-checklist,
    rental-office-meeting-checklist, monitor-light-bar-checklist,
    app-development-ordering-checklist, air-purifier-checklist,
    internet-fax-usage-checklist, external-ssd-checklist, smartphone-tripod-checklist
 第7バッチ（online-shop-setup ほかは12/11、iteration-133 は12/09）:
    online-shop-setup-checklist, scanner-checklist, smart-home-device-checklist,
    electronic-dictionary-checklist, mobile-battery-checklist, mail-delivery-checklist,
    portable-monitor-checklist, label-printer-checklist, meeting-scheduling-checklist,
    inquiry-form-checklist, iteration-133-home-office-invoice (12/09),
    proofreading-writing-checklist, fixed-ip-vpn-checklist,
    phone-forwarding-checklist, file-stand-checklist,
    rental-server-contract-checklist
 第8バッチ（iteration-* は12/09、他は12/11）:
    iteration-137-home-office-digital-detox (12/09), smartphone-gimbal-checklist,
    ai-article-writing-checklist, iteration-125-home-office-quality (12/09),
    iteration-121-home-office-knowledge (12/09), electronic-contract-checklist,
    iteration-141-home-office-hp (12/09), iteration-128-home-office-marketing (12/09),
    home-nas-backup-checklist, online-english-conversation-habit,
    virtual-office-address-checklist, iteration-129-home-office-tool (12/09),
    iteration-078-home-office-pc-choice (12/09), iteration-126-home-office-data (12/09),
    iteration-130-home-office-self-management (12/09),
    iteration-136-home-office-motivation (12/09)
 第9バッチ（iteration-* は12/09、他は12/11）:
    cloud-storage-sharing-checklist, iteration-079-home-office-pc-maintenance (12/09),
    iteration-131-home-office-collaboration (12/09),
    iteration-135-home-office-security-policy (12/09), iteration-074-video-edit-pc (12/09),
    iteration-110-home-office-workstation-assessment (12/09),
    iteration-102-home-office-stretch (12/09), iteration-073-home-wifi-security (12/09),
    iteration-138-home-office-device-maintenance (12/09),
    business-card-ordering-checklist, business-new-year-card-printing,
    iteration-120-home-office-finance (12/09), printer-ink-cost-management,
    iteration-080-home-office-website-checklist (12/09),
    iteration-101-home-office-plants (12/09),
    iteration-103-home-office-drawer-organization (12/09)
 第10バッチ（iteration-* は12/09、他は12/11）:
    iteration-124-home-office-stress (12/09), iteration-108-home-office-scheduling (12/09),
    ebook-learning-habit, iteration-072-telework-work-hours (12/09),
    iteration-127-home-office-client (12/09), iteration-105-home-office-peripherals (12/09),
    domain-registration-checklist, iteration-123-home-office-productivity (12/09),
    iteration-104-home-office-productivity (12/09),
    iteration-107-home-office-communication (12/09),
    iteration-090-standing-desk-converter (12/09), iteration-089-home-office-lighting (12/09),
    freelance-work-ordering-checklist, vpn-for-remote-work-checklist,
    iteration-093-home-office-wrist-rest (12/09),
    iteration-134-home-office-invoicing (12/09)
 第11バッチ（すべて2026-12-09日付の iteration-*）:
    iteration-132-home-office-content-marketing, iteration-119-home-office-research,
    iteration-106-home-office-posture, iteration-109-home-office-communication-tools,
    iteration-086-home-office-monitor-arm, iteration-087-home-office-desk-organization,
    iteration-116-home-office-network-security, iteration-092-home-office-webcam,
    iteration-098-home-office-headset, iteration-100-home-office-pc-maintenance,
    iteration-099-home-office-blue-light, iteration-071-invoice-practice,
    iteration-068-home-internet-line, iteration-088-home-office-input-devices,
    iteration-081-home-office-backup, iteration-140-home-office-learning-plan
 第12バッチ（すべて2026-12-09日付の iteration-*）:
    iteration-091-home-office-chair, iteration-077-home-office-chair,
    iteration-112-home-office-ergonomics-accessories,
    iteration-097-home-office-privacy-filter, iteration-066-used-pc-windows11,
    iteration-122-home-office-environment, iteration-075-home-office-security,
    iteration-139-home-office-network, iteration-076-home-office-fraud,
    iteration-085-home-office-cable-management, iteration-067-home-desk-checklist,
    iteration-115-home-office-freelance-business,
    iteration-113-home-office-work-life-balance, iteration-117-home-office-focus,
    iteration-070-home-office-expenses, iteration-083-home-office-power
 第13バッチ（最終7本。iteration-114/118/069/082 は12/09、iteration-143/144 は12/11、iteration-142 は12/10）:
    iteration-114-home-office-learning (12/09), iteration-118-home-office-side-business (12/09),
    iteration-069-video-school-checklist (12/09), iteration-082-home-office-line-switch (12/09),
    iteration-143-work-start-check (12/11), iteration-144-web-meeting-audio-check (12/11),
    iteration-142-affiliate-advertising-checklist (12/10)
5. 参考資料は見出しを `## Referências` とし、出典名をポルトガル語化、URLは原文のまま、
   各行末尾を `(verificado em: YYYY-MM-DD)`（原文の日付）とする。
   注意: 本文の他のh2見出しを `Referências...` で始めない（参考資料見出しと前方一致して
   検証ツールが誤検出する）。
6. 原文（日本語版）は編集しない。`translation_key` は英語フェーズで全200本に付与済み。
7. 他ファイルは編集しない。コミット・pushはしない（統合側がまとめて行う）。

## 完了前チェック

- front matter一式があり `lang: pt-BR` と正しい permalink（`/pt-br/...`）になっている
- `affiliate_link` がない、`TODO` / プレースホルダーがない
- `## Referências` があり、全出典行にMarkdownリンクURLとverificado em日付がある
- 日本語URLへのリンクが残っていない（`](/2026/` がない）
- 日本語文字が残っていない

## エンコーディング必須ルール（文字化け防止）

- 書き込みは **UTF-8（BOM なし）・LF 改行** で行う。読み書き時に `encoding='utf-8'` を明示し、OS 既定のコードページ（Windows の CP932 等）に依存しない。
- 一度書いたテキストを別コードページで再デコードしない（二重デコード禁止）。
- 出力ファイルに文字化けシグネチャ（`U+FFFD` / 私用領域 `U+E000–U+F8FF` / 半角カナ `U+FF61–U+FF9F` / `U+2001` / `U+2181` / `ÁE` / `ﾂｫﾂｻ`）が無いことを確認する。
- 詳細: `I18N.md` の「文字化け（エンコーディング破損）の原因と防止策」を参照。

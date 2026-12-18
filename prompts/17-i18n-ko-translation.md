# Prompt: i18n translation (Japanese article → Korean edition)

언어 레지스트리와 공개 규칙: `I18N.md` 와 `docs/_data/locales.yml`. UI 문자열: `docs/_data/ui/ko.yml`.
형식 기준 템플릿: `docs/_posts/2026-12-11-chair-mat-checklist-ko.md`.

## 기사 1건 절차

1. 원문(일본어.md)과 템플릿(chair-mat 한국어판)을 읽는다.
2. 한국어판 파일 `docs/_posts/<원문 파일명 기반>-ko.md` 를 새로 만든다.
   - front matter: `layout: post`, 제목과 설명을 자연스러운 한국어로 번역,
     `category` 는 원문 그대로, `translation_key: <슬러그>`(날짜 접두어 없음),
     `lang: ko`, `permalink: /ko/<원문 날짜 YYYY/MM/DD>/<슬러그>/`, 날짜와 이미지는 원문 그대로.
   - `affiliate` / `affiliate_link` / `affiliate_advertiser` 는 넣지 않는다.
   - 원문에 `affiliate_link` 가 있으면 도입부 끝에
     "이 한국어판에는 일본어판의 제휴 링크가 포함되어 있지 않습니다." 를 붙이고,
     원문의 제휴 고지 문장은 뺀다. 없으면 붙이지 않는다.
3. 본문은 제목·표·목록·정리까지 완전히 번역한다(한국어). 원문에 없는 주장·가격·사양을 더하지 않는다.
   일본 특유의 제도·기관·세제 등은 일반화하지 말고 구체적으로 번역한다
   (예: 일본 소비자청 (Consumer Affairs Agency), 일본 후생노동성). 숫자·단위는 원문대로 유지한다.
4. 내부 링크: 일본어 URL로 링크하지 않는다. 한국어판이 존재하는 슬러그는
   `/sns-affiliate-loop/ko/<해당 슬러그의 원문 날짜 YYYY/MM/DD>/<슬러그>/` 로 한국어 앵커를 달아 링크한다.
   그 외에는 링크를 제거하고 일반 텍스트로 남긴다. 담당 배치에서 이미 만든 슬러그만 링크할 수 있다.
5. 출처는 제목을 `## 출처` 로 하고, 출처 이름을 한국어로 옮기며, URL은 원문 그대로,
   각 줄 끝에 `(확인일: YYYY-MM-DD)`(원문 날짜)를 붙인다.
6. 원문(일본어판)은 수정하지 않는다. 다른 파일도 수정하지 않는다. 커밋·푸시하지 않는다.

## 완료 전 점검

- front matter가 모두 있고 `lang: ko` 와 올바른 permalink `/ko/...` 인가
- `affiliate_link` 가 없고 `TODO` / 플레이스홀더가 없는가
- `## 출처` 가 있고 모든 출처 줄에 Markdown 링크 URL과 확인일이 있는가
- 일본어 URL 링크나 일본어 앵커가 남아 있지 않은가
- `node scripts/check-posts.js` 에서 자기 기사에 오류가 없는가

## エンコーディング必須ルール（文字化け防止）

- 書き込みは **UTF-8（BOM なし）・LF 改行** で行う。読み書き時に `encoding='utf-8'` を明示し、OS 既定のコードページ（Windows の CP932 等）に依存しない。
- 一度書いたテキストを別コードページで再デコードしない（二重デコード禁止）。
- 出力ファイルに文字化けシグネチャ（`U+FFFD` / 私用領域 `U+E000–U+F8FF` / 半角カナ `U+FF61–U+FF9F` / `U+2001` / `U+2181` / `ÁE` / `ﾂｫﾂｻ`）が無いことを確認する。
- 詳細: `I18N.md` の「文字化け（エンコーディング破損）の原因と防止策」を参照。

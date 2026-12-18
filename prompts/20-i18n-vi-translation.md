# Prompt: i18n translation (Japanese article → Vietnamese edition)

Đăng ký ngôn ngữ và quy tắc xuất bản: `I18N.md` và `docs/_data/locales.yml`. Chuỗi giao diện: `docs/_data/ui/vi.yml`.
Mẫu định dạng: `docs/_posts/2026-12-11-chair-mat-checklist-vi.md`.

## Quy trình cho một bài viết

1. Đọc bản gốc (tệp .md tiếng Nhật) và mẫu (bản tiếng Việt của chair-mat).
2. Tạo tệp mới `docs/_posts/<tên tệp gốc>-vi.md`.
   - front matter: `layout: post`, tiêu đề và mô tả dịch tự nhiên sang tiếng Việt,
     `category` giữ nguyên, `translation_key: <slug>` (không có tiền tố ngày),
     `lang: vi`, `permalink: /vi/<ngày gốc YYYY/MM/DD>/<slug>/`, ngày và hình ảnh giữ nguyên.
   - không sao chép các trường `affiliate` / `affiliate_link` / `affiliate_advertiser` (việc gán quảng cáo là bước riêng).
3. Dịch toàn bộ nội dung (tiêu đề, bảng, danh sách, tóm tắt) sang tiếng Việt. Không thêm khẳng định, giá cả hay thông số không có trong bản gốc.
   Các cơ quan và luật của Nhật Bản phải dịch cụ thể, không khái quát hóa. Giữ nguyên số liệu và đơn vị.
4. Liên kết nội bộ: không liên kết đến URL tiếng Nhật. Nếu bản tiếng Việt tồn tại trong lô của bạn,
   dùng `/sns-affiliate-loop/vi/<ngày gốc YYYY/MM/DD>/<slug>/` với neo tiếng Việt.
   Nếu không, hãy bỏ liên kết và để lại văn bản thường. Chỉ liên kết đến tệp được tạo trong lô này.
5. Tài liệu tham khảo: tiêu đề `## Tài liệu tham khảo`, dịch tên nguồn sang tiếng Việt, giữ nguyên URL,
   cuối mỗi dòng có `(đã kiểm tra: YYYY-MM-DD)` (ngày từ bản gốc).
6. Không sửa bản gốc hay tệp khác. Không commit hay push.

## Kiểm tra trước khi hoàn thành

- front matter đầy đủ, `lang: vi`, permalink `/vi/...` đúng
- không có trường `affiliate_*`, không có `TODO` / placeholder
- có `## Tài liệu tham khảo` và mỗi dòng nguồn có liên kết Markdown cùng ngày kiểm tra
- không còn liên kết hoặc văn bản liên kết tiếng Nhật
- `node scripts/check-posts.js` không báo lỗi cho bài viết của bạn

## エンコーディング必須ルール（文字化け防止）

- 書き込みは **UTF-8（BOM なし）・LF 改行** で行う。読み書き時に `encoding='utf-8'` を明示し、OS 既定のコードページ（Windows の CP932 等）に依存しない。
- 一度書いたテキストを別コードページで再デコードしない（二重デコード禁止）。
- 出力ファイルに文字化けシグネチャ（`U+FFFD` / 私用領域 `U+E000–U+F8FF` / 半角カナ `U+FF61–U+FF9F` / `U+2001` / `U+2181` / `ÁE` / `ﾂｫﾂｻ`）が無いことを確認する。
- 詳細: `I18N.md` の「文字化け（エンコーディング破損）の原因と防止策」を参照。

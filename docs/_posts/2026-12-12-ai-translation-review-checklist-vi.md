---
layout: post
title: "Danh sách kiểm tra trước khi dùng dịch máy AI"
description: "Sắp xếp quy trình khi dùng dịch AI: cách đưa bản gốc, chỉ định thuật ngữ và văn phong, đối chiếu danh từ riêng và con số, dịch ngược, cách nói mang tính văn hóa, và con người kiểm tra lần cuối."
category: ai
translation_key: ai-translation-review-checklist
lang: vi
permalink: /vi/2026/12/12/ai-translation-review-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1307.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20review&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---
Bài viết này có chứa liên kết tiếp thị (liên kết sản phẩm).


Dịch AI tạo được bản nháp tài liệu, email nhanh, nhưng vẫn còn sót nghĩa, thuật ngữ không thống nhất, cách nói thiếu tự nhiên. Với văn bản gửi đối tác hay bài đăng công khai, nếu định sẵn thứ tự kiểm tra trước khi dùng thì ít bỏ sót hơn. Việc chọn công cụ tham khảo bài cách chọn công cụ viết văn AI, xử lý thông tin mật tham khảo danh sách kiểm tra sử dụng AI chat an toàn.

## 1. Quyết định mục đích và người đọc

- Bản nháp nội bộ, văn bản gửi khách hàng, hay bài công khai
- Người đọc hiểu sâu lĩnh vực đó hay đọc lần đầu
- Chỗ nào không được phép sai: số tiền, ngày tháng, điều kiện hợp đồng, chỉ dẫn liên quan an toàn

Trước hết hãy quyết định "dùng làm nháp hay thành phẩm".

## 2. Đưa bản gốc nguyên vẹn

- Giữ nguyên cấu trúc tiêu đề, đoạn, bảng, gạch đầu dòng
- Kèm bối cảnh trước sau hoặc giải thích nghĩa thuật ngữ
- Tách rõ chỉ dẫn và bản gốc, ví dụ "dưới đây là bản gốc"
- Văn bản dài thì chia theo phần, nhưng mỗi lần vẫn kèm cùng bảng thuật ngữ
- Không tự sửa lỗi chính tả bản gốc. Sửa đổi làm thay đổi nghĩa thì hỏi tác giả

Thông tin mật hay cá nhân không dán nguyên văn, mà thay thế hoặc dùng công cụ có hợp đồng không dùng dữ liệu để học.

## 3. Chỉ định thuật ngữ và văn phong

- Quyết định thuật ngữ dịch và không dịch (tên sản phẩm, mã, URL)
- Thống nhất cùng thuật ngữ cùng bản dịch (ví dụ: workspace là "không gian làm việc")
- Chỉ định văn phong (trang trọng hay thân mật, mức kính ngữ, ngôi thứ nhất)
- Chỉ định hình thức và quy ước (giữ Markdown, ngày 13 tháng 12 năm 2026, 1.000 yên)

API của DeepL có thể cố định cách diễn đạt bằng bảng thuật ngữ, quy tắc phong cách và bộ nhớ dịch; Google Cloud Translation cũng chỉ định được bản dịch tên sản phẩm hay từ mơ hồ bằng bảng thuật ngữ.

Ví dụ yêu cầu:

> Hãy dịch đoạn tiếng Nhật sau sang tiếng Anh. Người đọc là đối tác nước ngoài, văn phong văn bản kinh doanh lịch sự. Thống nhất "見積書" là quotation, "納品" là delivery, không đổi số tiền, ngày tháng, mã sản phẩm. Không dịch URL và tên sản phẩm, chỗ không rõ thì ghi "[cần xác nhận]".

## 4. Đối chiếu danh từ riêng và số liệu

Không chỉ đọc bản dịch, mà đặt song song với bản gốc để đối chiếu từng mục.

| Mục kiểm tra | Chỗ cần xem |
| --- | --- |
| Tên người, công ty, sản phẩm | Cách viết có thay đổi không, có khớp cách viết chính thức không |
| Mã sản phẩm, code, URL | Có bị dịch, có mất ký hiệu không |
| Số tiền, tỷ lệ | Chữ số, dấu thập phân, ký hiệu tiền tệ, chữ toàn khổ và nửa khổ có đổi không |
| Ngày tháng, thời hạn | Thứ tự năm-tháng-ngày, trước sau hạn chót, thứ trong tuần có lệch không |
| Phủ định, điều kiện | "không ...", "trong trường hợp ..." có bị đảo không |

Với số liệu, tìm cùng giá trị ở bản gốc và bản dịch; với tên người, tên sản phẩm, xác nhận cách viết trên trang chính thức.

## 5. Xác nhận bằng dịch ngược

Dịch ngược là dịch bản dịch trở lại ngôn ngữ gốc và xem nghĩa có khớp bản gốc không.

- Chỉ làm với đoạn quan trọng như hợp đồng, số tiền, quy trình
- Xem chủ ngữ, phủ định, điều kiện, thì, số lượng có bị đổi không
- Không cần thành câu hoàn toàn giống bản gốc. Hãy tìm chỗ lệch nghĩa
- Không dùng để đánh giá văn phong hay độ tự nhiên

Chỗ lệch thì quay lại bản gốc dịch lại, hoặc nhờ người kiểm tra.

## 6. Xem cách nói mang tính văn hóa

- Tục ngữ, thành ngữ: giải thích nghĩa hoặc thay bằng cách nói gần nghĩa
- Lời chào theo mùa, sự kiện, cách nói tôn giáo: kiểm tra có hợp văn hóa người đọc
- Danh xưng, cách gọi: theo phong tục địa phương, kể cả thứ tự tên
- Ví von, đùa, câu quảng cáo: ưu tiên ý định thay vì dịch sát
- Kiểm tra liên tưởng về màu sắc, con số, con vật có bị hiểu nghĩa khác không

Khi phân vân, hãy để AI giải thích "cách nói này sẽ được người đọc bản địa hiểu thế nào", rồi con người quyết định.

## 7. Con người kiểm tra lần cuối

- Người đọc được cả bản gốc và bản dịch kiểm tra lỗi nghĩa, thiếu sót, bổ sung thừa
- Xem thuật ngữ, văn phong có thống nhất không, cách diễn đạt có ổn để công khai, gửi không
- Đưa thuật ngữ đã chốt trở lại bảng thuật ngữ, ghi ai đã sửa chỗ nào

ISO 17100:2015 là tiêu chuẩn quy định yêu cầu chất lượng dịch vụ dịch thuật, không áp dụng cho đầu ra thô của dịch máy. Bản dịch AI nên được coi là bản nháp, dùng sau khi con người kiểm tra.

## Tóm tắt

- Quyết định mục đích, người đọc, dùng với tiền đề con người kiểm tra cuối
- Giữ cấu trúc và bối cảnh khi đưa bản gốc, chỉ định thuật ngữ, văn phong, quy ước
- Đối chiếu danh từ riêng, số liệu song song với bản gốc
- Dịch ngược để xác nhận lệch nghĩa, không dùng để đánh giá văn phong
- Với cách nói văn hóa, xem đến mức người đọc địa phương hiểu ra sao

## Tài liệu tham khảo

- ISO, "ISO 17100:2015 Dịch vụ dịch thuật — Yêu cầu đối với dịch vụ dịch thuật": [trang](https://www.iso.org/standard/59149.html) (đã kiểm tra: 2026-12-13)
- DeepL, "Tài liệu API": [trang](https://developers.deepl.com/docs) (đã kiểm tra: 2026-12-13)
- Google Cloud, "Tạo và sử dụng bảng thuật ngữ (Nâng cao)": [trang](https://cloud.google.com/translate/docs/advanced/glossary) (đã kiểm tra: 2026-12-13)

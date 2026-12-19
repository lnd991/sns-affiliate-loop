---
layout: post
title: "Xác nhận đầu ra của dịch AI — thủ tục đánh giá bắt đầu từ tiêu chuẩn đạt và phân loại lỗi"
description: "Trước hết quyết định mức chấp nhận của bản dịch AI, phân loại và đếm lỗi, thống nhất cách chọn mẫu và cách ghi chép để có thể so sánh trong cùng điều kiện — bài viết sắp xếp thủ tục đó."
category: ai
translation_key: ai-translation-verify-output
date: 2026-12-15 00:00:00 +0900
lang: vi
permalink: /vi/2026/12/15/ai-translation-verify-output/
image: /assets/img/post-52179.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIGBC+EQH8S2+4LJQ+5ZMCH"
affiliate_advertiser: "CJ School"

---

Bản dịch của dịch AI dù trông tự nhiên vẫn có thể nghĩa bị đảo ngược hay thiếu một con số. Ngược lại, dù cách diễn đạt hơi bình dân nhưng người đọc hiểu và hành động đúng là đủ. Vì vậy thay vì hỏi "có vẻ tốt không", hãy quyết định trước tiêu chuẩn đạt theo từng mục đích, phân loại và đếm lỗi, tạo hình thức có thể so sánh bằng cùng thủ tục mỗi lần.

Phiên bản tiếng Việt này không chứa các liên kết tiếp thị liên kết từ phiên bản tiếng Nhật.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Xác nhận dịch AI tiến hành theo thứ tự: quyết định tiêu chuẩn đạt, phân loại lỗi, kiểm tra mẫu, ghi chép và so sánh">
<defs><marker id="arr-ai-translation-verify-output" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Quyết định tiêu chuẩn</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Phân loại lỗi</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Kiểm tra mẫu</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Ghi chép và so sánh</text>
</svg>
<figcaption>Xác nhận bắt đầu từ tiêu chuẩn, ghi lại lỗi đã đếm và điều kiện, so sánh bằng thước đo giống như lần sau.</figcaption>
</figure>

## Quyết định trước tiêu chuẩn "đạt"

Trước hết quyết định tiêu chuẩn đánh giá. Trước khi xem bản dịch, nói rõ bằng lời: tài liệu do ai đọc, sai thì điều gì xảy ra, cho phép lỗi đến mức nào. Với văn bản liên quan đến hợp đồng, y tế, an toàn, một lỗi nghiêm trọng là không đạt; với email hướng dẫn thì vài lỗi nhẹ được chấp nhận — vẽ ranh giới như vậy. Nếu quyết định tiêu chuẩn sau, ranh giới sẽ dịch chuyển theo ấn tượng về bản dịch. Cách đưa văn bản gốc được sắp xếp trong bài Danh mục kiểm tra xác nhận trước khi dùng dịch AI.

## Phân loại và đếm lỗi

Nếu chỉ ghi "chỗ này chỗ kia kỳ lạ" thì lần sau không so sánh được. Phân loại lỗi MQM gồm 7 chiều lớn: thuật ngữ, độ chính xác, thông lệ ngôn ngữ (tính trôi chảy), hình thức, thông lệ bản địa, phù hợp người đọc, thiết kế và đánh dấu. Thu hẹp mục theo mục đích và dùng cùng mục mỗi lần. Kèm diễn giải ngắn về hiện tượng, như độ chính xác là "thiếu, thêm, dịch sai", thuật ngữ là "khác từ dịch đã chỉ định". Nếu chồng nhiều lỗi vào cùng một chỗ thì số lượng phình to, nên chọn 1 lỗi nặng nhất. Khi bản thân văn bản gốc đáng ngờ, tách sang cột khác với lỗi của bản dịch.

| Chiều | Ví dụ cần xem | Điểm dễ bỏ sót |
| --- | --- | --- |
| Độ chính xác | Đảo phủ định, thiếu điều kiện, nhầm chủ ngữ | Đọc trôi chảy nên lệch nghĩa không nổi bật |
| Thuật ngữ | Từ dịch của tên sản phẩm, chức danh, thuật ngữ nghiệp vụ không nhất quán | Bị diễn giải bằng từ gần nghĩa nên trông như khác |
| Thông lệ bản địa | Định dạng ngày, tiền tệ, địa chỉ, đơn vị | Giữ nguyên định dạng của văn bản gốc |
| Thiết kế và đánh dấu | Tiêu đề, dòng bảng, liên kết, ký hiệu Markdown | Chỉ dán bản dịch làm cấu trúc hỏng |

## Đọc toàn văn hay rút mẫu

Hướng dẫn MQM giải thích: đánh giá toàn văn an toàn nhất, nhưng xét về chi phí thì đánh giá mẫu là phổ biến. Cách rút có ngẫu nhiên và phân tầng. Phân tầng là chọn có ý thức đến sự lệch rủi ro, như tiêu đề, phần mở đầu, bảng, chú thích ảnh, chú thích chân trang, đoạn còn nguyên máy dịch. Ghi lại cách rút và phạm vi, lần sau cũng để cùng điều kiện. Nếu mỗi lần đọc chỗ khác nhau thì không phân biệt được là đã cải thiện hay chỉ đơn giản.

## Đối chiếu cơ học số liệu, tên riêng, cấu trúc

Trước khi người đọc, hoàn tất đối chiếu cố định. Đặt số liệu của văn bản gốc và bản dịch cạnh nhau, xem số tiền, ngày tháng, kiểu máy, tỷ lệ có khớp không. Cũng dùng tìm kiếm để xác nhận URL, mã, tên sản phẩm có thay đổi trong bản dịch không. Đếm cả số tiêu đề, dòng và cột bảng, số mục của danh sách. Việc kiểm tra số liệu trong bảng dùng được nguyên trạng Thủ tục kiểm tra số liệu trong bảng do AI tạo ra. Nếu ghi lỗi ở giai đoạn này là "kiểm tra cơ học" tách riêng với đánh giá của người, có thể xem riêng chất lượng bản dịch và chất lượng công việc.

## Ghi chép theo hình thức có thể so sánh

Mỗi lần đánh giá, để lại tên và phiên bản mô hình, ngày tháng, prompt, bảng thuật ngữ hay chỉ định phong cách, văn bản gốc, bản dịch, người phán đoán, phân loại và mức độ nghiêm trọng của từng lỗi, đậu hay không. Nếu sửa bảng thuật ngữ hoặc quy tắc phong cách, dịch lại trên cùng bộ kiểm thử và so trước sau. API của DeepL có thể cố định từ dịch bằng bảng thuật ngữ, chỉ định định dạng ngày tháng, số, dấu câu bằng quy tắc phong cách, và tái sử dụng bản dịch đã duyệt bằng bộ nhớ dịch. Nếu thay cài đặt, xem cả chỗ tốt lên và chỗ xấu đi rồi quyết định áp dụng. Cũng phân theo loại lỗi để dịch lại hay sửa tay: thuật ngữ vào bảng thuật ngữ, văn phong sửa tay, đoạn nghĩa bị hỏng dịch lại với điều kiện khác.

## Những bẫy thường gặp

- Bị kéo theo tính trôi chảy, bỏ sót lỗi nghĩa
- Cho AI chấm bản dịch của mình rồi lấy kết quả đó làm đậu nguyên trạng
- Chỉ dựa vào sự giống nhau của câu đã dịch ngược
- Đổi bộ kiểm thử mỗi lần nên không so sánh được cải thiện

Cuối cùng, hoàn thiện bằng cách đặt văn bản gốc cạnh bản dịch như bài [Thủ tục kiểm tra bản dịch AI](/sns-affiliate-loop/vi/2026/12/15/ai-translation-review-check/).

## Tóm tắt

- Tiêu chuẩn đạt quyết định trước khi xem bản dịch
- Lỗi đếm bằng cùng phân loại và mức độ nghiêm trọng
- Mẫu ghi lại cách rút, mỗi lần cùng điều kiện
- Số liệu và cấu trúc đối chiếu cơ học, ghi tách riêng với đánh giá của người
- Nếu thay cài đặt, so trước sau trên cùng bộ kiểm thử

## Tài liệu tham khảo

- MQM Council, "Phân loại lỗi MQM": [trang](https://themqm.org/mqm-pillars/typology/) (đã kiểm tra: 2026-12-15)
- MQM Council, "Lấy mẫu": [trang](https://themqm.org/guidance/sampling/) (đã kiểm tra: 2026-12-15)
- Liên đoàn Dịch thuật Nhật Bản, "Hướng dẫn đánh giá chất lượng dịch": [trang](https://www.jtf.jp/tips/translation_quality_guidelines) (đã kiểm tra: 2026-12-15)
- DeepL, "Tùy chỉnh": [trang](https://developers.deepl.com/docs/customize/overview.md) (đã kiểm tra: 2026-12-15)

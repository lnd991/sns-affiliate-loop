---
layout: post
title: "Sắp xếp dữ liệu đưa vào tạo ảnh AI — chuẩn bị theo thứ tự tư liệu, định dạng, quyền và bản ghi"
description: "Trước khi đưa ảnh tham chiếu hoặc tư liệu vào tạo ảnh AI, sắp xếp trình tự quyết định mục đích sử dụng và định dạng đầu ra, phân vai tư liệu, thống nhất định dạng và kích thước tệp, xác nhận quyền và thông tin cá nhân, cách để lại bản ghi tạo ảnh."
category: ai
translation_key: ai-image-data-prep
date: 2026-12-15 00:00:00 +0900
lang: vi
permalink: /vi/2026/12/15/ai-image-data-prep/
image: /assets/img/post-52187.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIGBC+EQH8S2+4LJQ+5ZMCH"
affiliate_advertiser: "CJ School"

---

Tạo ảnh AI không phải chỉ đưa prompt là xong. Những trường hợp dùng tư liệu sẵn có làm đầu vào như chỉnh sửa ảnh hiện có hay kết hợp ảnh tham chiếu của nhân vật, sản phẩm đang tăng lên. Nếu tên và định dạng tư liệu lộn xộn thì không biết ảnh nào đảm nhiệm vai trò gì, việc làm lại tăng lên. Chúng tôi tổng hợp thủ tục chia và sắp dữ liệu thành bốn phần "mục đích và đầu ra, vai trò của tư liệu, định dạng và kích thước, quyền và bản ghi" trước khi đưa vào.

Phiên bản tiếng Việt này không chứa các liên kết tiếp thị liên kết từ phiên bản tiếng Nhật.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Việc sắp dữ liệu đưa vào tạo ảnh tiến hành theo thứ tự: mục đích và đầu ra, vai trò của tư liệu, định dạng và kích thước, quyền và bản ghi">
<defs><marker id="arraidataprep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Mục đích, đầu ra</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Vai trò tư liệu</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Định dạng, cỡ</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Quyền, bản ghi</text>
</svg>
<figcaption>Quyết định mục đích rồi chọn tư liệu, chỉnh định dạng, và gộp quyền cần xác nhận cùng bản ghi thành một bộ.</figcaption>
</figure>

## Quyết định trước mục đích và định dạng đầu ra

Trước hết, quyết định dùng ảnh vào việc gì. Ảnh đại diện (eyecatch) của blog, hình minh họa tài liệu, bài đăng SNS, ảnh cắt nền sản phẩm đều khác nhau về tỷ lệ dọc ngang lẫn độ phân giải cần thiết. Hướng dẫn tạo ảnh của OpenAI nêu các cỡ đầu ra như 1024x1024 (vuông), 1536x1024 (ngang), 1024x1536 (dọc), cỡ tùy chỉnh là bội số của 16 cho cả chiều dọc và ngang, tỷ lệ từ 1:3 đến 3:1. Hướng dẫn của Imagen trên Google Cloud cũng sắp xếp các tỷ lệ 1:1, 4:3, 3:4, 16:9, 9:16. Nếu cần trong suốt thì chọn PNG hoặc WebP. Quyết định ảnh gì nên dùng AI được sắp xếp trong bài [Cách dùng riêng tạo ảnh AI](/sns-affiliate-loop/vi/2026/12/15/ai-image-when-to-use/).

## Chia tư liệu theo vai trò

Ảnh tham chiếu không đưa gộp lại mà quyết định vai trò từng ảnh một. Hướng dẫn prompt của OpenAI khuyến nghị việc xác định từng ảnh đầu vào bằng số và mục đích (đối tượng, phong cách, trang phục, bối cảnh, v.v.) và giải thích cách kết hợp, yếu tố nào chuyển đến đâu. Thư mục chia thành "đối tượng", "phong cách", "bối cảnh", "chữ", và cả tên tệp cũng đưa vai trò vào. Để không trộn lẫn trùng lặp hay bản cũ, mỗi vai trò thu hẹp còn 1–2 ảnh mới nhất.

| Tư liệu | Ví dụ vai trò | Xác nhận trước khi đưa |
| --- | --- | --- |
| Ảnh người | Đối tượng, trang phục | Sự đồng thuận của chính người đó, người lọt vào bối cảnh |
| Ảnh sản phẩm | Hình dáng, chất liệu | Mã sản phẩm có mới nhất không, bối cảnh |
| Logo, chữ | Cảm giác, ràng buộc | Quyền sử dụng, có thể chồng lên sau khi tạo không |
| Ảnh tham khảo | Phong cách, phối màu | Nguồn thu thập, có thể dùng thương mại không |

## Thống nhất định dạng và kích thước tệp

Trước khi đưa cho AI, xác nhận định dạng, số điểm ảnh, tỷ lệ dọc ngang, kích thước tệp. Hướng dẫn tạo ảnh của OpenAI nói đầu vào chỉnh sửa là ảnh raster như PNG, JPEG, WebP, và ngay cả khi xuất SVG thì đầu vào cũng mặc định là raster. Khi dùng markup (ảnh trong suốt để chỉ thị khoanh tròn), hãy tạo PNG trong suốt có cùng chiều rộng và chiều cao với ảnh gốc. Ảnh gốc và ảnh chú thích mỗi loại đến 16,777,216 điểm ảnh, tệp chú thích đến 50MB. Định dạng và kích thước mặt nạ (mask) khác nhau theo mô hình và điểm cuối (endpoint) nên hãy xác nhận thông số dịch vụ. Nếu muốn trong suốt, chuẩn bị PNG đã cắt nền, và sau khi xuất kiểm tra bằng mắt xem có trở thành đục không. Tên tệp đặt dạng "ngày_mục đích_vai trò_số thứ tự" thì dễ đối chiếu với bản ghi hơn. Mẹo chỉ định bố cục được tham khảo thêm trong bài Mẹo chỉ định bố cục khi tạo ảnh AI.

## Xác nhận quyền và thông tin cá nhân

Tư liệu liên quan đến sự đồng thuận của người chụp và giấy phép sử dụng ảnh. Ảnh có người thì chỉ dùng ảnh đã được sự đồng thuận của chính người đó, và nguyên tắc là không dùng ảnh nhặt từ SNS hay kết quả tìm kiếm. Ảnh khách hàng, tài liệu bảo mật công ty, tác phẩm hay logo của người khác cũng vậy, hãy xác nhận quy tắc nội bộ và điều khoản dịch vụ. Cách xử lý thông tin cá nhân có thể xác nhận trong "Luật Bảo vệ thông tin cá nhân và các luật liên quan" của Ủy ban Bảo vệ Thông tin Cá nhân Nhật Bản. Vì ảnh còn lưu thông tin kèm theo như nơi chụp, ngày giờ, hãy loại thông tin không cần ra khỏi bản sao để đưa, và lưu giữ nguyên tệp gốc riêng. Khi dùng đám mây, cũng xác nhận cài đặt không dùng cho huấn luyện hay thời gian lưu giữ. Thủ tục vô danh hóa được tổng hợp trong bài Danh mục kiểm tra vô danh hóa dữ liệu trước khi đưa cho AI.

## Để lại bản ghi tạo ảnh

Để giảm làm lại, hãy để lại việc đã đưa gì và kết quả ra sao. Trước khi so sánh, nếu lưu sẵn prompt tiêu biểu, ảnh tham chiếu, đầu ra làm chuẩn thì dễ so sánh sự khác nhau về sau. Khi so sánh, thống nhất prompt, ảnh tham chiếu, kích thước, chất lượng, định dạng đầu ra, rồi thay đổi điều kiện từng cái một. Trong bảng, ghi lại ngày, mục đích, tên mô hình, prompt, tên tệp ảnh tham chiếu và nguồn thu thập, tỷ lệ dọc ngang, tên tệp đầu ra, lý do chọn. Khi muốn tái hiện cùng một đầu ra, hãy xác nhận ở tài liệu chính thức xem có dùng được cài đặt số ngẫu nhiên như seed hay không (hỗ trợ khác nhau theo dịch vụ).

## Tóm tắt

- Quyết định trước mục đích và định dạng đầu ra (tỷ lệ, kích thước, trong suốt)
- Ảnh tham chiếu chia theo vai trò, thu hẹp còn 1–2 ảnh mới nhất
- Xác nhận giới hạn định dạng, điểm ảnh, kích thước, và bảo toàn tệp gốc
- Xác nhận người, quyền, thông tin cá nhân và bản ghi tạo ảnh để lại thành một bộ

## Tài liệu tham khảo

- OpenAI, "Kỹ thuật prompt cho hình ảnh": [trang](https://developers.openai.com/api/docs/guides/image-prompting) (đã kiểm tra: 2026-12-15)
- OpenAI, "Tạo hình ảnh": [trang](https://developers.openai.com/api/docs/guides/image-generation) (đã kiểm tra: 2026-12-15)
- Google Cloud, "Hướng dẫn prompt Imagen": [trang](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (đã kiểm tra: 2026-12-15)
- Ủy ban Bảo vệ Thông tin Cá nhân Nhật Bản, "Luật Bảo vệ thông tin cá nhân và các luật liên quan": [trang](https://www.ppc.go.jp/personalinfo/) (đã kiểm tra: 2026-12-15)

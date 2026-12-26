---
layout: post
title: "Xác nhận để dùng tạo ảnh AI an toàn — kiểm tra theo thứ tự đầu vào, chỉ thị, đầu ra, nguồn gốc"
description: "Sắp xếp theo các tình huống dùng trong công việc tại nhà và nghề phụ: điểm cần xem trước khi nhập tư liệu vào tạo ảnh AI, chỉ thị nên tránh, xác nhận đầu ra, cách để lại nguồn gốc và bản ghi."
category: ai
translation_key: ai-image-safety-check
date: 2026-12-15 00:00:00 +0900
lang: vi
permalink: /vi/2026/12/15/ai-image-safety-check/
image: /assets/img/post-52172.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20safety%20check&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

Tạo ảnh AI tuy tiện, nhưng ở đâu đó trong tư liệu nhập vào, chỉ thị, ảnh tạo ra và cách xử lý sau đó đều có điểm cần xác nhận. Khi tạo ảnh trong công việc tại nhà và nghề phụ, chúng tôi chia việc xác nhận gì trước và sau khi tạo thành bốn phần "đầu vào, chỉ thị, đầu ra, nguồn gốc" để sắp xếp.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Xác nhận an toàn của tạo ảnh AI tiến hành theo thứ tự: đầu vào, chỉ thị, đầu ra, nguồn gốc">
<defs><marker id="arr-ai-image-safety-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Đầu vào</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-safety-check)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Chỉ thị</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-safety-check)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Đầu ra</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-safety-check)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Nguồn gốc</text>
</svg>
<figcaption>Trước khi tạo xác nhận đầu vào và chỉ thị, sau khi tạo xác nhận đầu ra và nguồn gốc.</figcaption>
</figure>

| Giai đoạn | Điều cần xác nhận | Điểm dễ nhìn lọt |
| --- | --- | --- |
| Đầu vào | Quyền của tư liệu, sự đồng thuận của chính người đó, có thông tin cá nhân không | Gửi nguyên trạng ảnh khuôn mặt hay thẻ nhân viên |
| Chỉ thị | Tránh nhân vật, thương hiệu có thật, nội dung lừa dối | Định tạo cảm giác chung chung nhưng lại nghiêng về một người cụ thể |
| Đầu ra | Chữ, số, ngón tay, logo, sự lệch trong cách vẽ | Nhìn qua thì đẹp nên bỏ qua xác nhận |
| Nguồn gốc | Siêu dữ liệu (metadata), bản ghi tạo ảnh, xác nhận lại trước công bố | Siêu dữ liệu mất đi sau khi đăng bài |

## Trước khi nhập, xác nhận nguồn gốc và quyền của tư liệu

Ảnh tham chiếu, ảnh khuôn mặt, tài liệu khách hàng, ảnh có logo, một khi nhập là được gửi ra dịch vụ bên ngoài. Trước tiên, xác nhận có phải tư liệu do mình tạo ra không, có sự đồng thuận của chính người đó không, có thể gửi dữ liệu công việc ra bên ngoài không. Ảnh khuôn mặt, ảnh có trẻ em, ảnh có thẻ nhân viên đặc biệt xử lý thận trọng. Chính sách sử dụng của OpenAI cũng cấm cách dùng xâm phạm quyền riêng tư của người khác hay sử dụng hình dạng tương tự không có sự đồng thuận. Việc sắp xếp trước khi đưa được tổng hợp trong bài [Sắp xếp dữ liệu đưa vào tạo ảnh AI](/sns-affiliate-loop/vi/2026/12/15/ai-image-data-prep/).

## Chỉ thị quyết định từ "những thứ được phép tạo"

Tránh chỉ thị tái hiện nguyên trạng logo thương hiệu, nội dung vẽ người vị thành niên một cách khiêu dâm, ảnh giấy tờ giả để lừa dối người, ảnh giống nhân vật có thật. Chính sách sử dụng của OpenAI cấm việc dùng hình dạng tương tự hay giọng nói theo cách làm nhầm lẫn tính xác thật mà không có sự đồng thuận của chính người đó. Chính sách cấm sử dụng AI tạo sinh của Google cũng nêu việc giả mạo nhằm mục đích lừa dối hay nhầm lẫn nguồn gốc giả tạo là do con người tạo ra. Hãy viết ra trước nội dung muốn truyền, và nghĩ xem có thể biểu hiện mà không dựa vào nhân vật hay thương hiệu không.

## Khi bị chặn, thay đổi chỉ thị thay vì lách

Đôi khi việc tạo bị dừng lại do bộ lọc an toàn. Thay vì tìm lối thoát bằng cách diễn đạt lại từ ngữ, hãy quay về mục đích và dựng lại chỉ thị. Chính sách của Google cũng cấm hành vi lách bộ lọc an toàn hay biện pháp chống lạm dụng. Nếu là hình giải thích, chọn phương án thay thế như thay nhân vật có thật bằng hình khối trừu tượng, giải thích bằng bảng hay hình thay vì ảnh. Có trường hợp ngoại lệ được công nhận do cân nhắc giáo dục, ghi chép, khoa học, nghệ thuật, nhưng đừng tự quyết, hãy theo thủ tục dịch vụ nêu ra.

## Đầu ra xác nhận cả sự thật lẫn ngoại hình

Ảnh tạo ra dù nhìn qua thì đẹp, vẫn có trường hợp ngón tay hay chữ bị vỡ, số lượng không khớp, giống logo hay nhân vật có thật. Nếu dùng cho tài liệu hay bài viết, hãy xác nhận từng cái một người, bối cảnh, chữ, số có trong ảnh. Cả cách vẽ nhân vật cũng xem lại xem vai trò, độ tuổi, giới tính, quốc tịch có bị lệch vào một hình ảnh cụ thể nào đó không. Cũng có trường hợp không phù hợp với hình muốn chữ được đọc chính xác hay hình mà vị trí các yếu tố mang ý nghĩa. Việc quyết định dùng ở đâu, hãy tham khảo bài [Cách dùng riêng tạo ảnh AI](/sns-affiliate-loop/vi/2026/12/15/ai-image-when-to-use/).

## Để lại nguồn gốc và bản ghi, xem lại trước công bố

C2PA cung cấp tiêu chuẩn kỹ thuật "Content Credentials" để ghi lại nguồn gốc và biên tập của nội dung số. Ở dịch vụ hỗ trợ, sản phẩm tạo ra có gắn thông tin nguồn gốc, nhưng khi đăng lên SNS, v.v. thì siêu dữ liệu có thể mất đi. Để lại trong bảng tên dịch vụ, mô hình, ngày, prompt, tư liệu tham chiếu, lịch sử sửa, người xác nhận, và giữ trạng thái có thể thay thế hay xóa ảnh. Quan hệ với quyền tác giả, hãy tham khảo "Quan điểm về AI và quyền tác giả" và danh mục kiểm tra & hướng dẫn của Cơ quan Văn hóa Nhật Bản. Xác nhận quyền trước công bố hay bàn giao, hãy tiến hành theo [bài Danh mục kiểm tra an toàn trước khi tạo ảnh bằng AI](/sns-affiliate-loop/vi/2026/12/12/ai-image-generation-safety-checklist/).

## Tóm tắt

- Đầu vào: xác nhận trước quyền của tư liệu và có thông tin cá nhân không
- Đừng chỉ thị ảnh nhân vật, thương hiệu có thật, ảnh lừa dối người
- Khi bị chặn, đừng lách mà quay về mục đích và thay đổi chỉ thị
- Đầu ra: xem chữ, số, sự tương tự, sự lệch
- Để lại nguồn gốc và bản ghi tạo ảnh, xác nhận lại quyền trước công bố

Đọc thêm: [Xác nhận để dùng dịch AI an toàn — xem tách biệt thông tin đưa vào, bản dịch ra, căn cứ để lại](/sns-affiliate-loop/vi/2026/12/15/ai-translation-safety-check/), [Xác nhận để dùng biên bản họp AI an toàn — điểm cần xem trước khi đưa, sau khi có kết quả, trước khi chia sẻ](/sns-affiliate-loop/vi/2026/12/15/ai-minutes-safety-check/)

## Tài liệu tham khảo

- OpenAI, "Chính sách sử dụng": [trang](https://openai.com/policies/usage-policies/) (đã kiểm tra: 2026-12-15)
- Google, "Chính sách cấm sử dụng AI tạo sinh": [trang](https://policies.google.com/terms/generative-ai/use-policy) (đã kiểm tra: 2026-12-15)
- Cơ quan Văn hóa Nhật Bản, "Về AI và quyền tác giả": [trang](https://www.bunka.go.jp/seisaku/chosakuken/aiandcopyright.html) (đã kiểm tra: 2026-12-15)
- C2PA, "Trang chủ": [trang](https://c2pa.org/) (đã kiểm tra: 2026-12-15)

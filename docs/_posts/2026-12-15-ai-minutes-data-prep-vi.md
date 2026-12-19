---
layout: post
title: "Sắp xếp dữ liệu đưa vào biên bản họp AI — thủ tục chuẩn bị âm thanh, tài liệu, thông tin người tham dự"
description: "Độ chính xác của biên bản họp AI được quyết định bởi dữ liệu đầu vào. Tổng hợp thủ tục sắp xếp trước khi đưa vào: mục đích cuộc họp, âm thanh và bản ghi chép, tài liệu phát và tên người tham dự, thông tin cần che, ranh giới theo từng chủ đề."
category: ai
translation_key: ai-minutes-data-prep
date: 2026-12-15 00:00:00 +0900
lang: vi
permalink: /vi/2026/12/15/ai-minutes-data-prep/
image: /assets/img/post-52188.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIGBC+EQH8S2+4LJQ+5ZMCH"
affiliate_advertiser: "CJ School"

---

Nếu đưa nguyên trạng âm thanh hay tài liệu cuộc họp vào biên bản họp AI, điểm chính có thể bị mờ, hoặc nội dung không được nói đến lại được bổ sung. Chất lượng của biên bản họp AI thay đổi lớn bởi dữ liệu đầu vào hơn là chỉ thị tóm tắt. Ở đây, chúng tôi sắp xếp dữ liệu nên chuẩn bị trước và sau cuộc họp và thứ tự xem lại trước khi đưa vào.

Phiên bản tiếng Việt này không chứa các liên kết tiếp thị liên kết từ phiên bản tiếng Nhật.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Dữ liệu đưa vào biên bản họp AI sắp xếp theo thứ tự: mục đích và chủ đề, âm thanh và bản thảo, tài liệu và người tham dự, thông tin cần che và ranh giới">
<defs><marker id="arr-ai-minutes-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Mục đích, chủ đề</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-minutes-data-prep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Âm thanh, bản thảo</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-minutes-data-prep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Tài liệu, người tham dự</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-minutes-data-prep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Che, chia đoạn</text>
</svg>
<figcaption>Chuẩn bị dữ liệu theo thứ tự từ mục đích, cuối cùng che thông tin cá nhân và chia đoạn theo từng chủ đề.</figcaption>
</figure>

## Quyết định trước "giữ lại điều gì"

Trước khi đưa cho AI, quyết định mục đích cuộc họp và thứ muốn giữ lại trong một dòng. Dữ liệu cần thiết thay đổi tùy là quyết định hay việc phải làm (ToDo), dòng chảy thảo luận, hay nguyên văn phát ngôn. Nếu có chương trình (agenda) thì có thể lấy đề mục đó làm đơn vị chia đoạn nguyên trạng. Việc báo trước với người tham dự rằng "cuộc họp này được ghi lại bằng AI" cũng giảm các lần xác nhận về sau. Phù hợp hay không theo từng cuộc họp được sắp xếp trong bài [Cách dùng riêng biên bản họp AI](/sns-affiliate-loop/vi/2026/12/15/ai-minutes-when-to-use/).

## Chuẩn bị âm thanh và bản ghi chép

Âm thanh và bản thảo là dữ liệu trung tâm của biên bản họp AI. Ở trợ giúp của Google Meet, nội dung trong bản ghi chép chỉ là lời nói được nói trong cuộc họp, và phát ngôn trong chat không được bao gồm. Bản ghi chép được lưu vào Google Drive của người chủ trì, không thể tạm dừng, và mỗi lần bắt đầu lại tạo tệp khác. Được hướng dẫn cả điểm là cuộc họp càng dài thì xử lý càng tốn thời gian.

Ghi hình (recording) có giới hạn 8 giờ, và có thể lưu cùng phụ đề. Vì vậy, khi cuộc họp bị đứt giữa chừng hay tách thành nhiều tệp, hãy bổ sung quan hệ trước sau bằng ghi chú thời gian và chủ đề. Đánh dấu vào chỗ khó nghe, và nếu cần thì xác nhận nội dung bằng tài liệu phát.

## Đưa trước tài liệu và tên người tham dự

Lỗi của biên bản họp dễ sinh ra từ việc nghe nhầm danh từ riêng hay từ viết tắt. Nếu đưa cùng âm thanh tài liệu phát, chủ đề, tên và vai trò người tham dự, ý nghĩa từ viết tắt chỉ thông dụng nội bộ, AI khó nhầm bối cảnh hơn. Bảng hay biểu đồ có thể bị vỡ hình, nên chỉ trích xuất điểm chính bằng văn bản thì dễ xử lý hơn. Tên tệp cũng đưa vào ngày và tên cuộc họp để sau này có thể truy lại quan hệ tương ứng.

## Loại trừ thông tin cá nhân và thông tin mật

Ghi âm hay bản ghi chép cần xác nhận sự đồng thuận và phạm vi chia sẻ. Họ tên, liên lạc, sức khỏe, đánh giá, v.v., thông tin không cần cho tóm tắt thì che hay gọt bớt. Khi lo lắng về cách xử lý thông tin cá nhân, hãy xác nhận hướng dẫn (phần chung, v.v.) Ủy ban Bảo vệ Thông tin Cá nhân Nhật Bản công bố.

Khi đưa cho dịch vụ AI bên ngoài, cũng xác nhận có được dùng cho huấn luyện không và thời gian lưu giữ thế nào. Trong giải thích dành cho doanh nghiệp của OpenAI, mặc định dữ liệu khách hàng không được dùng cho huấn luyện mô hình, và ở một số gói như Enterprise thì có thể chọn thời gian lưu giữ. Tuy nhiên, điều kiện khác nhau tùy dành cho cá nhân hay doanh nghiệp và tùy gói, nên hãy đối chiếu nội dung hợp đồng với quy tắc công ty mình.

## Cuộc họp dài chia theo chủ đề

Nếu đưa tất cả cùng một lúc, điểm chính có thể trộn lẫn trước sau. Chia theo từng chủ đề, và ở đầu mỗi đoạn viết "ngày giờ, chủ đề, người tham dự, tên tài liệu". Nhờ mỗi đoạn như "chỉ quyết định", "chỉ ToDo", và tóm tắt toàn bộ ở cuối thì dễ xác nhận kết quả. Truyền trước cho AI rằng "đừng bổ sung điều không có trong tài liệu", "điểm không rõ thì viết là không rõ".

## Danh mục kiểm tra trước khi đưa

| Mục | Điều cần xác nhận |
| --- | --- |
| Mục đích | Cuộc họp giữ lại điều gì, có quyết định sản phẩm bàn giao chưa |
| Âm thanh, bản thảo | Phần thiếu hay nhiều tệp, dấu vào chỗ khó nghe |
| Tài liệu, tên | Tài liệu phát, tên người tham dự, ý nghĩa từ viết tắt |
| Thông tin mật | Sự đồng thuận, thông tin cần che, thời gian lưu giữ và phạm vi chia sẻ |
| Ranh giới | Chia theo từng chủ đề và đề mục mỗi đoạn |
| Chỉ thị | Tách dữ liệu và chỉ thị, chỉ định định dạng đầu ra |

Sau khi đưa, cả danh từ riêng và số liệu cũng người đối chiếu. Thủ tục khi sửa bản thảo được tổng hợp trong bài Xác nhận khi sửa bản thảo ghi chép AI, các mục kiểm tra toàn bộ biên bản họp được tổng hợp trong bài Danh mục kiểm tra dùng biên bản họp AI cho công việc.

## Tóm tắt

- Quyết định trước mục đích và sản phẩm bàn giao, lấy chủ đề làm đơn vị đề mục
- Bản ghi chép có thể thành nhiều tệp, nên bổ sung quan hệ trước sau bằng thời gian và chủ đề
- Đưa tài liệu, tên người tham dự, từ viết tắt để giảm lỗi danh từ riêng
- Che thông tin cá nhân, xác nhận sử dụng huấn luyện và thời gian lưu giữ của dịch vụ bên ngoài
- Cuộc họp dài chia đoạn, chỉ thị điểm không rõ thì viết là không rõ

Đọc thêm: Sắp xếp dữ liệu đưa vào dịch AI — thủ tục chuẩn bị văn bản gốc, thuật ngữ, ký hiệu

## Tài liệu tham khảo

- Trợ giúp Google Meet, "Dùng bản ghi chép (transcript) với Google Meet": [trang](https://support.google.com/meet/answer/12849897) (đã kiểm tra: 2026-12-15)
- Trợ giúp Google Meet, "Ghi lại cuộc họp video": [trang](https://support.google.com/meet/answer/9308681) (đã kiểm tra: 2026-12-15)
- OpenAI, "Quyền riêng tư doanh nghiệp tại OpenAI": [trang](https://openai.com/enterprise-privacy/) (đã kiểm tra: 2026-12-15)
- Ủy ban Bảo vệ Thông tin Cá nhân Nhật Bản, "Luật Bảo vệ thông tin cá nhân và các luật liên quan": [trang](https://www.ppc.go.jp/personalinfo/) (đã kiểm tra: 2026-12-15)

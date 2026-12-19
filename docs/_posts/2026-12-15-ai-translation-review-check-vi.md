---
layout: post
title: "Thủ tục kiểm tra bản dịch AI — đối chiếu thuật ngữ, số liệu, cách kết câu với văn bản gốc để sửa"
description: "Khi kiểm tra bản dịch AI, bài viết sắp xếp thủ tục sửa lần lượt: sự tương ứng với văn bản gốc, thống nhất thuật ngữ, số liệu và tên riêng, sự trộn lẫn giữa văn lịch sự và câu mệnh lệnh."
category: ai
translation_key: ai-translation-review-check
date: 2026-12-15 00:00:00 +0900
lang: vi
permalink: /vi/2026/12/15/ai-translation-review-check/
image: /assets/img/post-52032.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIGBC+EQH8S2+4LJQ+5ZMCH"
affiliate_advertiser: "CJ School"

---

Dịch AI tạo bản nháp dịch nhanh, nhưng trong hợp đồng hay văn bản hướng dẫn, sự lệch thuật ngữ và nhầm chủ ngữ vẫn còn nguyên. Đừng đánh giá chỉ bằng sự trôi chảy, hãy đặt cạnh văn bản gốc để xác nhận nghĩa có bị đảo hay không, thuật ngữ có đồng nhất hay không. Chia thành câu ngắn để so sánh sẽ dễ nhận ra lỗi hơn.

Phiên bản tiếng Việt này không chứa các liên kết tiếp thị liên kết từ phiên bản tiếng Nhật.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Kiểm tra bản dịch tiến hành theo thứ tự: tách văn bản gốc, thống nhất thuật ngữ, xác nhận số liệu, đọc to để xác nhận">
<defs><marker id="arr52032" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Tách văn bản gốc</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52032)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Thống nhất thuật ngữ</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52032)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Xác nhận số liệu</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52032)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Đọc to</text>
</svg>
<figcaption>Đặt văn bản gốc cạnh bản dịch, xác nhận sự tương ứng từng câu một.</figcaption>
</figure>

## Đặt văn bản gốc và bản dịch cạnh nhau từng câu một

Đặt văn bản gốc và bản dịch cạnh nhau theo đơn vị câu chứ không phải đoạn, xem chủ ngữ, vị ngữ, phủ định có tương ứng không. "Không làm ~", "cho đến khi ~ được", "trong trường hợp ~" là những chỗ dễ bị đảo. Chủ ngữ bị lược bỏ thì bổ sung để biết hành động của ai. Với bảng và tiêu đề, cũng xác nhận thứ tự các mục có bị hoán đổi không.

## Tạo bảng thống nhất thuật ngữ và cách ghi

Tên công ty, tên sản phẩm, chức danh, thuật ngữ nghiệp vụ: quyết định cách dịch ngay lần đầu xuất hiện và áp dụng cho toàn văn. Nếu từ đồng nghĩa lẫn vào sẽ trông như hai thứ khác nhau. Có bảng thuật ngữ thì theo bảng đó, không có thì lưu bảng đối chiếu cho riêng mình. Cả văn lịch sự, văn thường và mức độ mệnh lệnh cũng thống nhất theo người đọc. Google Translate Help có hướng dẫn cách dùng chức năng dịch tài liệu và trang web, nhưng với văn bản nghiệp vụ, hãy xác nhận thuật ngữ riêng.

## Sửa bắt đầu từ số liệu, tên riêng, hiện tượng

| Chỗ đáng chú ý | Điều nghi ngờ | Điều cần xác nhận |
| --- | --- | --- |
| Số tiền, ngày tháng không khớp | Đọc nhầm chữ số, đơn vị, cách ghi năm | Đối chiếu với bảng của văn bản gốc |
| Tên người bị thay đổi | Việc thay tên riêng | Cho khớp với chính tả của văn bản gốc |
| Đáng lẽ lịch sự nhưng nghe như mệnh lệnh | Chuyển đổi máy móc ở phần cuối câu | Sửa theo người đọc |
| Câu dài, chủ ngữ không rõ | Nhầm mệnh đề phụ | Tách câu và bổ sung chủ ngữ |

Với văn bản gốc chứa thông tin mật hoặc thông tin cá nhân, xác nhận quy định nội bộ trước khi dán vào dịch vụ bên ngoài. Điều khoản sử dụng của OpenAI cũng yêu cầu: vì kết quả đầu ra có thể không chính xác, đừng dựa vào nó như nguồn duy nhất của thông tin thực tế mà hãy đánh giá trước khi dùng. Với văn bản quan trọng về hợp đồng, y tế, pháp lý, lấy thông tin sơ cấp và xác nhận của chuyên gia làm tiền đề.

## Tóm tắt

- Đặt văn bản gốc và bản dịch theo đơn vị câu, xác nhận sự tương ứng của phủ định và chủ ngữ
- Tạo bảng đối chiếu cho tên riêng và thuật ngữ nghiệp vụ, thống nhất trong toàn văn
- Số liệu, ngày tháng, đơn vị quay về bảng của văn bản gốc để đối chiếu
- Xác nhận cách xử lý trước khi dán thông tin mật, văn bản quan trọng lấy thông tin sơ cấp làm căn cứ

Ở giai đoạn bản nháp, hãy tham khảo thêm Bài kiểm tra khi viết bài bằng AI, còn việc xem lại sau khi hoàn chỉnh là Kiểm tra chỉnh sửa bài viết bằng AI.

## Tài liệu tham khảo

- Google Translate Help, "Dịch tài liệu & trang web": [trang](https://support.google.com/translate/answer/2534559) (đã kiểm tra: 2026-12-15)
- OpenAI, "Điều khoản sử dụng": [trang](https://openai.com/policies/terms-of-use/) (đã kiểm tra: 2026-12-15)
- Google Gemini Apps Help, "Trung tâm quyền riêng tư Gemini Apps": [trang](https://support.google.com/gemini/answer/13594961) (đã kiểm tra: 2026-12-15)

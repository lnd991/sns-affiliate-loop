---
layout: post
title: "Sắp xếp dữ liệu đưa vào dịch AI — thủ tục chuẩn bị văn bản gốc, thuật ngữ, ký hiệu"
description: "Tổng hợp thủ tục sắp xếp: quyết định mục đích trước khi đưa văn bản gốc vào dịch AI, loại bỏ yếu tố không cần, chia câu ngắn, giữ bảng thuật ngữ và ký hiệu chèn (merge)."
category: ai
translation_key: ai-translation-data-prep
date: 2026-12-15 00:00:00 +0900
lang: vi
permalink: /vi/2026/12/15/ai-translation-data-prep/
image: /assets/img/post-52189.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20data%20prep&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

Khi kết quả dịch AI không tự nhiên, nguyên nhân không chỉ ở phía bản dịch mà nhiều trường hợp nằm ở văn bản gốc đã đưa. Chỉ cần chuẩn văn bản gốc ngắn gọn, quyết định thuật ngữ, giữ vị trí ký hiệu thì việc xác nhận bản dịch cũng nhẹ đi. Chúng tôi tổng hợp thủ tục sắp xếp trước khi đưa vào dịch AI.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Dữ liệu đưa vào dịch AI chuẩn theo thứ tự: mục đích, văn bản gốc, thuật ngữ, ký hiệu">
<defs><marker id="arrow-ai-translation-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Mục đích</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Văn bản gốc</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Thuật ngữ</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Ký hiệu</text>
</svg>
<figcaption>Đừng đưa nguyên trạng văn bản gốc, hãy chuẩn theo thứ tự mục đích, văn bản gốc, thuật ngữ, ký hiệu.</figcaption>
</figure>

## Quyết định trước mục đích và người đọc

Viết ra một câu "dịch để làm gì". Nếu chỉ đọc tài liệu thì ý chính là đủ, nhưng thư gửi khách hàng hay văn bản hướng dẫn công bố cần độ chính xác dùng được nguyên trạng. Cách bù giải thích khác nhau giữa dành cho nội bộ và dành cho khách hàng. Cả văn phong, cách viết ngày tháng và tiền tệ, tên sản phẩm lúng túng dịch hay không, nếu quyết định ở giai đoạn này thì sửa giảm đi. Cách chọn công cụ theo từng mục đích được sắp xếp trong bài [Cách dùng riêng dịch AI](/sns-affiliate-loop/vi/2026/12/15/ai-translation-when-to-use/).

## Loại khỏi văn bản gốc những thứ không cần dịch

Trong văn bản gốc chép từ PDF hay trang web lẫn vào các yếu tố không cần dịch như số trang, phần đầu trang, mục lục, quảng cáo, mảnh chú thích chân trang, nhận dạng sai của OCR. Nếu để nguyên, những mảnh ngắn được dịch số lượng lớn và sự liên kết của bản chính khó hiểu. Chỉ trích xuất bản chính, nối dòng giữa đoạn, và chia nhiều đoạn chen vào một dòng. Bảng xác nhận từng ô (cell), và đánh dấu ô gộp hay ô trống. Chú thích của hình hay đầu đề của bảng xử lý tách với bản chính.

## Chia câu ngắn, một đoạn một chủ đề

Dịch AI càng dễ đọc nhầm khi câu dài, chủ ngữ bị lược, đại từ chỉ thị nhiều. Nếu một câu chứa hai chủ đề trở lên, hãy chia tại chỗ ngắt nghĩa. Điều kiện "không làm ~" hay quan hệ tương ứng "trường hợp A thì B" hãy chia sao cho sau khi chia vẫn liên kết được. "Cái này", "cái đó", "công ty đó" thay bằng tên cụ thể. Một đoạn chỉ đặt một chủ đề, và quy trình chia thành danh sách. Đề mục đừng trộn với bản chính, nếu thành câu ngắn độc lập thì cấu trúc vẫn giữ được cả trong bản dịch.

## Tạo trước bảng thuật ngữ và quy tắc cách viết

Danh từ riêng hay thuật ngữ nghiệp vụ quyết định trước khi dịch. Bảng thuật ngữ (glossary) của Cloud Translation là từ điển dịch nhất quán thuật ngữ đặc thù lĩnh vực, phù hợp cho một từ hay cụm ngắn dưới 5 từ. Tệp dùng được TSV, CSV, TMX, TSV/CSV không có dòng đầu đề, ngôn ngữ chỉ định khi đăng ký. Mặc định phân biệt chữ hoa chữ thường. Bảng thuật ngữ của DeepL cũng đăng ký được đối dịch TSV/CSV, có giới hạn về kích thước hay độ dài một mục. Dịch tài liệu của Azure Translator cũng hỗ trợ bảng thuật ngữ CSV, XLIFF, TSV. Đưa vào tên sản phẩm, tên công ty, chức vụ, từ viết tắt không dịch, và tóm cả cách dùng từ tôn xưng hay định dạng ngày tháng, cách viết đơn vị vào bảng riêng.

## Đừng phá ký hiệu chèn và định dạng

Định dạng hay ký hiệu là phần dễ mất hay dịch chuyển trong bản dịch. Thẻ HTML, ký hiệu Markdown, biến chèn (như {name}), URL, địa chỉ email, mã, tên tệp không phải đối tượng dịch. Nếu lẫn vào, thay bằng token tạm duy nhất rồi dịch, và trả về nguyên vị trí sau khi dịch thì chắc chắn. Token tạm hãy dùng chuỗi không hiện trong bản chính, và để lại bảng tương ứng. Bảng sắp thứ tự cột, và xác nhận cả mã xuống dòng và mã ký tự (UTF-8).

## Danh mục kiểm tra trước khi gửi

Trước khi gửi, xác nhận các mục sau từ trên xuống.

| Nơi cần xác nhận | Dạng thường bị vỡ | Xử lý trước khi đưa |
| --- | --- | --- |
| Họ tên, liên lạc, tên khách hàng | Thông tin cá nhân hay thông tin mật còn trong văn bản gốc | Thay thế, xóa, và xác nhận cách xử lý phía dịch vụ |
| Đề mục, xuống dòng | Đoạn bị cắt giữa chừng | Trả về đơn vị đoạn, tách đề mục |
| Thuật ngữ | Cùng một từ thành bản dịch khác | Đưa vào bảng thuật ngữ, quyết định dịch hay không dịch |
| Ký hiệu, biến | Thẻ hay { } biến mất | Thay bằng token tạm duy nhất, trả lại sau khi dịch |
| Số, ngày tháng, đơn vị | Phân tách chữ số hay định dạng thay đổi | Quyết định định dạng, đối chiếu với văn bản gốc sau khi dịch |

Ủy ban Bảo vệ Thông tin Cá nhân Nhật Bản công bố cảnh báo liên quan đến việc sử dụng dịch vụ AI tạo sinh. Văn bản gốc chứa họ tên hay liên lạc, v.v., trước khi gửi hãy xác nhận cách xử lý phía dịch vụ, và nếu cần thì loại hay thay thế. Cũng hãy xác nhận tên tệp, người tạo, lịch sử thay đổi, dòng hay cột ẩn.

## Tóm tắt

- Quyết định mục đích và người đọc, thu hẹp phạm vi dịch
- Loại bỏ yếu tố không cần dịch, chia câu ngắn, một đoạn một chủ đề
- Tạo trước bảng thuật ngữ và quy tắc cách viết, bảo vệ ký hiệu chèn bằng token tạm
- Trước khi gửi xác nhận thông tin cá nhân, sau khi dịch đối chiếu cạnh văn bản gốc

Việc sắp xếp dữ liệu chung trước khi đưa cho AI hãy tham khảo bài Sắp xếp dữ liệu đưa vào AI chat, xác nhận bản dịch hãy tham khảo bài [Thủ tục xác nhận bản dịch AI](/sns-affiliate-loop/vi/2026/12/15/ai-translation-review-check/).

## Tài liệu tham khảo

- Ủy ban Bảo vệ Thông tin Cá nhân Nhật Bản, "Về cảnh báo, v.v. liên quan đến việc sử dụng dịch vụ AI tạo sinh": [trang](https://www.ppc.go.jp/news/careful_information/230602_AI_utilize_alert) (đã kiểm tra: 2026-12-15)
- Google Cloud, "Tạo và dùng bảng thuật ngữ (Nâng cao)": [trang](https://cloud.google.com/translate/docs/advanced/glossary) (đã kiểm tra: 2026-12-15)
- Microsoft Learn, "Dịch tài liệu Azure Translator là gì?": [trang](https://learn.microsoft.com/en-us/azure/ai-services/translator/document-translation/overview) (đã kiểm tra: 2026-12-15)
- DeepL, "Tạo bảng thuật ngữ": [trang](https://developers.deepl.com/docs/api-reference/glossaries) (đã kiểm tra: 2026-12-15)

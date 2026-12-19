---
layout: post
title: "Khi được yêu cầu phát hành lại hóa đơn — trình tự kiểm tra ngăn thanh toán trùng"
description: "Khi đối tác yêu cầu phát hành lại hóa đơn, sắp xếp theo thứ tự: xác nhận yêu cầu, đối chiếu với bản lưu, cách xử lý số hiệu, biểu thị phát hành lại, gửi và lưu trữ."
category: business
translation_key: iteration-175-business-reissue-invoice
date: 2026-12-15 00:00:00 +0900
lang: vi
permalink: /vi/2026/12/15/iteration-175-business-reissue-invoice/
image: /assets/img/post-51031.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5A+A1E4Z6+35XE+609HU"
affiliate_advertiser: "弥生シリーズ"

---

Khi có liên hệ "tháng trước mất hóa đơn nên mong phát hành lại", nếu cứ tạo lại cùng nội dung rồi gửi thì có thể trở thành gốc của ghi chép kép trong đối chiếu tiền vào hay xử lý thuế tiêu dùng. Phát hành lại là công việc đối chiếu hóa đơn gốc với yêu cầu và ghi chép để cùng một yêu cầu không bị xử lý hai lần. Ở đây sắp xếp trình tự từ khi nhận yêu cầu đến khi gửi.

Phiên bản tiếng Việt này không chứa các liên kết tiếp thị liên kết từ phiên bản tiếng Nhật.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Phát hành lại hóa đơn tiến theo thứ tự: xác nhận yêu cầu, đối chiếu bản lưu, quyết định số hiệu, biểu thị và ghi chép, gửi và lưu trữ">
<defs><marker id="arr175" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="5" y="45" width="145" height="60" rx="10" fill="#312e81"/>
<text x="77" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Xác nhận yêu cầu</text>
<path d="M155 75H180" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr175)"/>
<rect x="185" y="45" width="145" height="60" rx="10" fill="#312e81"/>
<text x="257" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Đối chiếu bản lưu</text>
<path d="M335 75H360" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr175)"/>
<rect x="365" y="45" width="145" height="60" rx="10" fill="#312e81"/>
<text x="437" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Quyết định số hiệu</text>
<path d="M515 75H540" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr175)"/>
<rect x="545" y="45" width="120" height="60" rx="10" fill="#312e81"/>
<text x="605" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Biểu thị và ghi chép</text>
<path d="M670 75H695" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr175)"/>
<rect x="700" y="45" width="95" height="60" rx="10" fill="#312e81"/>
<text x="747" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Gửi</text>
</svg>
<figcaption>Phát hành lại lấy việc đối chiếu với bản lưu gốc làm trung tâm. Trước khi quyết định số hiệu, đối chiếu yêu cầu và bản ghi.</figcaption>
</figure>

## Xác nhận nội dung yêu cầu và đối tượng

Đầu tiên, xác nhận người yêu cầu có thực là người của đối tác không, vì sao cần phát hành lại. Đừng chỉ tin địa chỉ trả lời email, mà xác nhận qua người phụ trách thường ngày hay số điện thoại. Lý do chủ yếu có bốn: mất・hư hỏng, thay đổi tên người nhận hay địa chỉ, sai số tiền hay số đăng ký, hạn chót kê khai hay thanh toán.

| Lý do yêu cầu | Điều cần kiểm tra |
| --- | --- |
| Mất・hư hỏng dữ liệu | Hóa đơn của tháng nào, số nào. Đã nhận tiền chưa |
| Thay đổi tên người nhận・địa chỉ | Có văn bản hay email chứng minh thay đổi không |
| Sai số tiền・ghi chép | Chênh lệch giữa hóa đơn gốc và bản ghi tiền vào |
| Hạn chót kê khai・thanh toán | Phát hành lại có thật sự kịp không, định dạng của nơi nộp |

Điều cần chú ý đặc biệt là khi nơi chuyển tiền thay đổi cùng lúc với liên hệ phát hành lại. Cho đến khi xác nhận được qua đầu mối liên hệ đã biết, không dùng nơi chuyển tiền mới, và cũng không gửi hóa đơn.

## Đối chiếu với bản lưu hóa đơn gốc

Mở bản lưu của công ty mình, sổ phát hành, bản ghi tiền vào, đối chiếu từng mục sau một qua một.

- Số hiệu hóa đơn, ngày phát hành, hạn thanh toán
- Tên người nhận, số tiền ghi, thuế theo từng thuế suất
- Số đăng ký doanh nghiệp phát hành hóa đơn hợp cách (invoice)
- Có hay không tiền vào và số tiền vào, có hay không khấu trừ tại nguồn
- Phương thức đã gửi (giấy, email, đám mây)

Nếu đã nhận tiền, hãy làm rõ phát hành lại là để lưu giữ hay để thanh toán. Nếu phát hành lại khi chưa nhận tiền thì có thể thành hai lần thanh toán, nên cũng báo tình trạng tiền vào cho người yêu cầu để xác nhận.

## Quyết định số hiệu là "cùng số hiệu" hay "số hiệu mới"

Cách xử lý số hiệu khi phát hành lại, ngoài các mục ghi chép theo pháp lệnh, có phần được quyết bằng thỏa thuận với đối tác hay vận hành của công ty mình. Khi băn khoăn, hãy hỏi chuyên viên tư vấn thuế (zeirishi).

- Chỉ thay đổi tên người nhận: giữ số hiệu gốc, ghi rõ "phát hành lại"
- Sửa số tiền hay thuế: ghi kèm số hiệu gốc, viết sao cho biết được là bản sửa
- Khi gán số hiệu mới: dùng số nhánh (-1 v.v.) cũng được, nhưng để lại mối quan hệ với số cũ trong sổ theo dõi
- Khi muốn tránh ghi chép kép: không xóa số hiệu gốc, chỉ bằng gạch ngang hay ghi chú

Nếu đổi số hiệu mà không ghi vào sổ theo dõi, sau này sẽ không đối chiếu được chênh lệch. Vận hành liên quan cũng tham khảo bài quản lý số hiệu hóa đơn của freelancer.

## Để lại biểu thị phát hành lại và bản ghi

Trong bản phát hành lại, đưa vào chữ "phát hành lại", số hiệu và ngày của hóa đơn gốc, ngày phát hành lại, lý do. Nếu thay số tiền hay tên người nhận, hãy liệt kê các điểm thay đổi thành danh sách.

Trong sổ theo dõi, để lại "ngày phát hành lại・người yêu cầu・lý do・số cũ・số mới・phương thức gửi". Bản lưu không ghi đè cùng tên tệp, mà lưu tách riêng với bản phát hành lại.

## Điều chỉnh phương thức gửi và lưu trữ

Cả trường hợp chuyển hóa đơn giấy thành PDF rồi gửi qua email đính kèm, cũng liên quan nghĩa vụ lưu theo Luật lưu trữ sổ sách điện tử của Nhật Bản (Electronic Books and Records Preservation Act) với tư cách giao dịch điện tử. Theo hướng dẫn của Cục Thuế Quốc gia Nhật Bản, dữ liệu giao dịch điện tử do người có nghĩa vụ lưu trữ lưu với những điều kiện nhất định. Không xóa email gửi, lưu cùng bộ với dữ liệu hóa đơn.

Các mục ghi trên hóa đơn là sáu mục Cục Thuế Quốc gia Nhật Bản chỉ ra (người nhận, tên và số đăng ký bên bán, ngày giao dịch, nội dung giao dịch, giá trị đối giá theo từng thuế suất, thuế theo từng thuế suất), không bao gồm đóng dấu. Bên bán cần phát hành invoice khi bên mua là hộ kinh doanh chịu thuế yêu cầu, và cũng được yêu cầu lưu bản sao đã phát hành. Bên nhận cũng cần lưu để khấu trừ thuế đầu vào (không cần khi dùng chế độ thuế tính đơn giản hay quy định đặc biệt). Kỳ lưu trữ được tóm tắt trong checklist kỳ lưu trữ sổ sách・hóa đơn・biên lai.

## Tóm tắt

- Phát hành lại bắt đầu sau khi xác nhận đối tượng và lý do của yêu cầu
- Đối chiếu bản lưu・sổ theo dõi・bản ghi tiền vào, xác nhận đã nhận tiền chưa
- Số hiệu ghi kèm số gốc hay quản lý bằng số nhánh, để lại mối quan hệ với số cũ trong sổ theo dõi
- Ghi rõ "phát hành lại" và số hiệu gốc, không ghi đè, lưu cả email gửi

Kiến thức cơ bản về hóa đơn và chế độ invoice cũng tham khảo bài về hóa đơn và chế độ invoice.

## Tài liệu tham khảo

- Cục Thuế Quốc gia Nhật Bản, "Về chế độ invoice": [trang](https://www.nta.go.jp/taxes/shiraberu/zeimokubetsu/shohi/keigenzeiritsu/invoice_about.htm) (đã kiểm tra: 2026-12-15)
- Cục Thuế Quốc gia Nhật Bản, "Q&A về chế độ invoice": [trang](https://www.nta.go.jp/taxes/shiraberu/zeimokubetsu/shohi/keigenzeiritsu/invoice_faq.htm) (đã kiểm tra: 2026-12-15)
- Cục Thuế Quốc gia Nhật Bản, "Các quy định liên quan Luật lưu trữ sổ sách điện tử": [trang](https://www.nta.go.jp/law/joho-zeikaishaku/sonota/jirei/index.htm) (đã kiểm tra: 2026-12-15)
- Cục Thuế Quốc gia Nhật Bản, "Tổng quan Luật lưu trữ sổ sách điện tử": [trang](https://www.nta.go.jp/law/joho-zeikaishaku/sonota/jirei/02.htm) (đã kiểm tra: 2026-12-15)

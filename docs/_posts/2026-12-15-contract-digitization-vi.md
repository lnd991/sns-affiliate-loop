---
layout: post
title: "Số hóa hợp đồng — phân tách hợp đồng điện tử, lưu bản quét và lưu giao dịch điện tử"
description: "Bài viết phân tách ba việc dễ nhầm khi số hóa hợp đồng: hợp đồng điện tử, lưu bản quét hợp đồng giấy và lưu dữ liệu giao dịch điện tử, đồng thời sắp xếp xác nhận sau khi nhận, tổ chức tệp, cách làm bản sao lưu và bảng liệt kê."
category: business
translation_key: contract-digitization
date: 2026-12-15 00:00:00 +0900
lang: vi
permalink: /vi/2026/12/15/contract-digitization/
image: /assets/img/post-52162.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=contract%20digitization&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

Số hóa hợp đồng là hỗn hợp của các công việc riêng biệt: hợp đồng điện tử, quét hợp đồng giấy, lưu dữ liệu nhận được. Vì các mục xác nhận cần thiết khác nhau, bài viết sắp xếp theo thứ tự cho đến khâu tổ chức sau khi nhận, dành cho người xử lý hợp đồng trong công việc tại nhà hay công việc phụ.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Hợp đồng khi nhận được thì phân biệt giấy hay điện tử, xác nhận yêu cầu lưu trữ rồi mới tổ chức và sao lưu">
<defs><marker id="arrcontractdigitization" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Nhận</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrcontractdigitization)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Phân loại</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrcontractdigitization)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Xác nhận yêu cầu</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrcontractdigitization)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Tổ chức và lưu</text>
</svg>
<figcaption>Ở bước vừa nhận, hãy phân biệt hợp đồng giấy hay điện tử, xác nhận yêu cầu lưu trữ rồi mới tiến hành tổ chức và sao lưu.</figcaption>
</figure>

## Trước hết phân tách ba tình huống

Nếu chia số hóa hợp đồng thành 3 mục sau để suy nghĩ thì sẽ ít phân vân hơn.

- Hợp đồng điện tử: ký kết với đối tác bằng dữ liệu điện tử. Chữ ký điện tử và bản ghi trên dịch vụ được lưu lại.
- Lưu bản quét: đọc hợp đồng giấy thành dữ liệu. Quyết định trước bản gốc giấy sẽ xử lý thế nào.
- Lưu dữ liệu điện tử: bảo quản hợp đồng nhận qua thư điện tử v.v. theo đúng yêu cầu.

Về chuyện lưu trữ theo luật thuế, Luật lưu trữ sổ sách điện tử có liên quan. Điều 7 của luật này yêu cầu khi thực hiện giao dịch điện tử phải lưu bản ghi điện từ của thông tin giao dịch, và điều 2 quy định giao dịch điện tử bao gồm cả việc trao đổi hợp đồng. Giấy tờ liên quan đến thuế quốc gia dạng giấy cũng có thể lưu bằng bản ghi điện từ đã quét nếu đáp ứng yêu cầu (khoản 3 điều 4 của luật này).

## Những điều cần xác nhận với hợp đồng điện tử

Với hợp đồng điện tử, điểm mấu chốt là sau này có thể chứng minh được ai đã ký. Điều 3 Luật chữ ký điện tử quy định rằng khi bản ghi điện từ có chữ ký điện tử của chính người đó được thực hiện, thì suy đoán bản ghi đó được thành lập một cách xác thực. Điều 2 của luật định nghĩa chữ ký điện tử là thứ cho biết thông tin do chính người đó tạo ra và có thể xác nhận có bị sửa đổi hay không.

Khi chọn dịch vụ, hãy xác nhận các điểm sau.

| Mục xác nhận | Điểm cần nhìn |
| --- | --- |
| Phương pháp ký | Có lưu được xác minh bản thân của đối tác và bản ghi chữ ký không |
| Tệp nhận về | Có lưu được ở dạng đọc lại được về sau như PDF không |
| Dấu thời gian | Có được gắn vào dữ liệu lưu không |
| Tìm kiếm và bảo quản | Có tìm được theo ngày, số tiền, đối tác giao dịch không |
| Đối tác dùng được không | Đối tác có ký được mà không cần tạo tài khoản không |
| Xử lý lúc kết thúc | Có lấy ra được dữ liệu khi hủy hay khi dịch vụ kết thúc không |

Dấu thời gian là công nghệ chứng minh dữ liệu đã tồn tại tại một thời điểm nào đó và chưa bị thay đổi sau đó (Bộ Tổng vụ). Nếu đối tác chưa quen hợp đồng điện tử, hãy thống nhất phương pháp qua thư điện tử v.v., và lưu cả các trao đổi đó ở cùng nơi với hợp đồng.

## Khi quét hợp đồng giấy

Khi chuyển hợp đồng giấy thành dữ liệu cũng đừng vội vứt bản gốc. Với tệp đã quét, hãy kiểm tra độ phân giải, hướng, trang bị thiếu; nếu muốn tìm kiếm chữ thì chuyển thành PDF đã chạy OCR. Giống như số hóa biên lai, điều quan trọng là quyết định trước bản gốc là giấy hay dữ liệu. Quy trình có thể tham khảo thêm bài [Số hóa biên lai](/sns-affiliate-loop/vi/2026/12/15/receipt-digitization/).

Về yêu cầu lưu trữ thuế, phần Hỏi đáp của Cục Thuế quốc gia (Nhật Bản) giải thích yêu cầu đối với dữ liệu giao dịch điện tử từ góc độ "đảm bảo tính chân thực" và "đảm bảo khả năng hiển thị". Tính chân thực là dấu thời gian và lịch sử sửa・xóa; khả năng hiển thị là việc bố trí sẵn màn hình hay máy in, chức năng tìm kiếm v.v. Yêu cầu cần thiết cho khu vực khai thuế của bạn hãy xác nhận bằng thông tin chính thức.

## Quyết định tên tệp và nơi lưu trữ

Nguyên nhân khiến số hóa xong lại khó tìm là do tên đặt thiếu nhất quán nhiều hơn là yêu cầu lưu trữ. Hãy quyết định quy tắc xếp ngày・đối tác・tên hợp đồng・trạng thái cạnh nhau, như "2026-12-15_Tên đối tác_Hợp đồng ủy thác công việc_Bản ký kết.pdf". Không ghi đè các phiên bản, bản sửa đổi để lại thành tệp riêng. Nơi lưu đặt ở cả đám mây và ổ đĩa tại chỗ, định kỳ kiểm tra có khôi phục được không.

Các mục xác nhận khi bảo quản hợp đồng giấy được tổng hợp trong bài [Kiểm tra trước khi lưu trữ hợp đồng](/sns-affiliate-loop/vi/2026/12/11/contract-checklist/).

## Quản lý cập nhật và thời hạn bằng bảng liệt kê

Hợp đồng không phải lưu xong là hết. Nếu lập bảng liệt kê tên hợp đồng, đối tác, ngày ký, thời hạn hợp đồng, ngày cập nhật, nơi lưu, bạn sẽ giảm việc bỏ sót thời điểm cập nhật hay hạn hủy. Xác nhận trước khi cập nhật được sắp xếp trong bài [Những điều cần xác nhận trước khi gia hạn hợp đồng](/sns-affiliate-loop/vi/2026/12/15/contract-renewal-check/). Khi phân vân, hãy cân nhắc cả việc hỏi chuyên gia về hiệu lực của hợp đồng.

## Tóm tắt

- Phân tách để suy nghĩ: hợp đồng điện tử, lưu bản quét, lưu dữ liệu điện tử
- Với hợp đồng điện tử, xác nhận bản ghi chữ ký điện tử và định dạng tệp nhận về
- Không vội vứt bản gốc giấy, sau khi quét kiểm tra tìm kiếm và hướng
- Chuẩn bị quy tắc đặt tên và bảng liệt kê, sao lưu cả đám mây và tại chỗ

## Tài liệu tham khảo

- e-Gov tra cứu luật pháp (Nhật Bản), "Luật về chữ ký điện tử và nghiệp vụ chứng thực": [dữ liệu điều khoản](https://laws.e-gov.go.jp/api/1/lawdata/412AC0000000102) (đã kiểm tra: 2026-12-15)
- e-Gov tra cứu luật pháp (Nhật Bản), "Luật về ngoại lệ của phương pháp lưu trữ v.v. đối với sổ sách chứng từ liên quan đến thuế quốc gia được tạo bằng máy tính điện tử": [dữ liệu điều khoản](https://laws.e-gov.go.jp/api/1/lawdata/410AC0000000025) (đã kiểm tra: 2026-12-15)
- Cục Thuế quốc gia (Nhật Bản), "Hỏi đáp một câu một lời về Luật lưu trữ sổ sách điện tử [liên quan giao dịch điện tử]": [trang](https://www.nta.go.jp/law/joho-zeikaishaku/sonota/jirei/07denshi/index.htm) (đã kiểm tra: 2026-12-15)
- Bộ Tổng vụ (Nhật Bản), "Về dấu thời gian": [trang](https://www.soumu.go.jp/main_sosiki/joho_tsusin/top/ninshou-law/timestamp.html) (đã kiểm tra: 2026-12-15)

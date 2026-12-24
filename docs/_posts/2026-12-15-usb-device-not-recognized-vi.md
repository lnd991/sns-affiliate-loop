---
layout: post
title: "Khi thiết bị USB không được nhận dạng — phân loại theo thứ tự từ cổng và cáp"
description: "Khi thiết bị USB không được nhận dạng, sắp xếp thủ tục theo thứ tự: xác nhận thử cổng khác và tháo hub, đổi cáp, xem trạng thái trong Trình quản lý thiết bị, phân loại bằng PC khác."
category: device
translation_key: usb-device-not-recognized
lang: vi
permalink: /vi/2026/12/15/usb-device-not-recognized/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56024.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

Khi cắm thiết bị USB mà không có phản hồi, không nhất thiết là hỏng thiết bị; nhiều trường hợp nguyên nhân là cổng, cáp hay hub. Trước tiên hãy thử phân loại ít gánh nặng như nối trực tiếp vào cổng khác. Xem trạng thái trong Trình quản lý thiết bị thì dễ thu hẹp nguyên nhân hơn.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Khi thiết bị USB không được nhận dạng, xem theo thứ tự: cổng khác và nối trực tiếp, đổi cáp, xác nhận thiết bị, xác nhận bằng PC khác">
<defs><marker id="arr52007" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Cổng khác・nối trực tiếp</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Đổi cáp</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Xác nhận thiết bị</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Xác nhận bằng PC khác</text>
</svg>
<figcaption>Thiết bị mất ổn định khi đi qua hub không phải là ít. Hãy thử nối trực tiếp một lần.</figcaption>
</figure>

## Thử nối trực tiếp vào cổng khác

Nếu đang dùng hub USB, hãy tháo hub và nối trực tiếp vào cổng của thân PC. Cũng đổi sang cổng khác, chẳng hạn cổng phía sau thay vì cổng phía trước. Xác nhận cả thiết bị có bật nguồn không, loại có công tắc có đang bật không. Trong hỗ trợ USB-C của Microsoft cũng có hướng dẫn xác nhận bằng cổng hay cáp khác. Nhân lúc cắm lại, xem cả hướng của đầu nối và tình trạng bụi bít.

## Thử đổi cáp

Cáp dùng riêng để sạc không truyền được dữ liệu, trở thành nguyên nhân thiết bị không được nhận dạng. Hãy đổi sang cáp hỗ trợ truyền dữ liệu để thử. Trường hợp cáp quá dài hay bị đứt giữa chừng, hãy so sánh với cáp ngắn khác. Cáp USB-C có khả năng hỗ trợ tốc độ truyền và xuất hình ảnh khác nhau theo sản phẩm, nên dùng cáp kèm theo thiết bị là chắc chắn nhất. Nếu đổi cáp mà hết lỗi thì không phải hỏng thân thiết bị.

## Xem trạng thái trong Trình quản lý thiết bị

Mở Trình quản lý thiết bị, xem tên thiết bị có hiển thị không, có dấu cảnh báo hay thiết bị không xác định không. Trong "Error codes in Device Manager in Windows" của Microsoft, nguyên nhân có thể và cách xử lý được tổng hợp theo từng mã lỗi. Nếu không có trong danh sách, khởi động lại PC rồi cắm lại. Việc cập nhật driver nên thực hiện từ trang chính thức của nhà sản xuất để an toàn.

## Phân loại theo hiện tượng

| Hiện tượng | Nơi nghi ngờ | Cần xác nhận |
| --- | --- | --- |
| Chỉ không nhận dạng khi qua hub | Hub・cấp nguồn | Tháo hub và nối trực tiếp |
| Có sạc nhưng không thấy dữ liệu | Cáp | Đổi sang cáp hỗ trợ truyền dữ liệu |
| Có dấu cảnh báo | Driver・mã lỗi | Xác nhận mã trong Trình quản lý thiết bị |
| PC nào cũng không nhận dạng | Thân thiết bị | Cân nhắc hư đầu nối hay hỏng hóc |

## Thử trên PC khác rồi đánh giá

Nối cùng thiết bị vào PC khác và xem có nhận dạng không thì tách được lỗi ở PC hay ở thiết bị. Ngược lại, thử thiết bị USB khác trên PC hiện tại cũng hữu hiệu. Nếu PC nào cũng không nhận dạng, có thể nghĩ đến hư cáp hay đầu nối, hỏng thiết bị. Liên hệ hỗ trợ của nhà sản xuất, truyền đạt thủ tục đã thử và thông báo lỗi. Thiết bị cần lưu dữ liệu thì đừng tự mổ xẻ mà hãy liên hệ tư vấn.

## Tóm tắt

- Tháo hub và thử nối trực tiếp vào cổng khác của thân PC
- Đổi sang cáp hỗ trợ truyền dữ liệu để thử
- Xác nhận dấu cảnh báo và mã lỗi trong Trình quản lý thiết bị
- Nếu PC khác cũng không nhận dạng thì nghĩ đến hỏng phía thiết bị và liên hệ nhà sản xuất

Chăm sóc quanh PC hãy tham khảo thêm [bảo trì PC khi làm việc tại nhà](/sns-affiliate-loop/vi/2026/12/09/iteration-079-home-office-pc-maintenance/), cách xem PC cũ tham khảo [PC cũ và Windows 11](/sns-affiliate-loop/vi/2026/12/09/iteration-066-used-pc-windows11/).

Đọc thêm: Xác nhận khi thiết bị bị ngắt qua hub USB — phân loại tháo hub và nối trực tiếp; [Xác nhận khi điện thoại sạc chậm — tách bạch từ cáp・bộ sạc và nhiệt độ](/sns-affiliate-loop/vi/2026/12/15/smartphone-charging-slow/).

## Tài liệu tham khảo

- Microsoft Support, "Fix USB-C problems in Windows": [trang](https://support.microsoft.com/en-us/windows/hardware/usb/fix-usb-c-problems-in-windows) (đã kiểm tra: 2026-12-15)
- Microsoft Support, "Error codes in Device Manager in Windows": [trang](https://support.microsoft.com/en-us/windows/hardware/drivers/error-codes-in-device-manager-in-windows) (đã kiểm tra: 2026-12-15)

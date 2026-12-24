---
layout: post
title: "Thủ tục phân loại khi Wi-Fi liên tục kết nối lại"
description: "Khi Wi-Fi thường xuyên bị ngắt và kết nối lại, sắp xếp thủ tục xác nhận theo thứ tự: cài đặt tiết kiệm điện của thiết bị, sóng và kênh, nhận địa chỉ IP, cài đặt router và firmware."
category: network
translation_key: router-reconnects
lang: vi
permalink: /vi/2026/12/15/router-reconnects/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52101.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

Nếu Wi-Fi cứ vài phút lại ngắt rồi kết nối lại, họp trực tuyến hay công việc trực tuyến sẽ dừng giữa chừng. Nếu đèn báo router tắt rồi sáng lại là "khởi động lại"; nếu đèn vẫn sáng mà chỉ thiết bị bị ngắt là "kết nối lại" — nơi nghi ngờ khác nhau. Sắp xếp thủ tục phân loại theo thứ tự ít gánh nặng trước.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Khi Wi-Fi liên tục kết nối lại, xác nhận theo thứ tự: cài đặt thiết bị, sóng và nhiễu, địa chỉ IP, thân router">
<defs><marker id="arrRouterReconnects" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Cài đặt thiết bị</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Sóng・nhiễu</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Địa chỉ IP</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Thân router</text>
</svg>
<figcaption>Khi kết nối lại xảy ra liên tục, xác nhận từ phía thiết bị trước; nếu xảy ra trên mọi thiết bị trong nhà thì xem thân router.</figcaption>
</figure>

## Tách bạch "kết nối lại" và "khởi động lại"

Trước tiên xác nhận hiện tượng thuộc kiểu nào. Khởi động lại là đèn tắt một lần và mất từ vài chục giây đến vài phút để sáng lại. Kết nối lại là đèn vẫn sáng, chỉ icon Wi-Fi bị ngắt và vài giây sau lại nối tiếp. Microsoft Support giải thích rằng trong lúc thanh tín hiệu lên xuống là đang xử lý kết nối. Nếu là kết nối lại, hãy xác nhận thiết bị và địa chỉ IP trước cả nguồn điện và nhiệt. Việc xác nhận phía khởi động lại được tổng hợp trong bài xác nhận khi router khởi động lại liên tục.

## Xác nhận cài đặt tiết kiệm điện của thiết bị

Trên laptop Windows v.v., vì tiết kiệm điện, adapter Wi-Fi có thể ngắt sau một khoảng thời gian cố định và kết nối lại mỗi khi dùng. Microsoft Support nêu hai điểm sau: bỏ chọn mục cho phép tắt thiết bị này để tiết kiệm điện trong thuộc tính adapter Wi-Fi của Trình quản lý thiết bị; đặt "Cài đặt bộ điều hợp không dây" trong tùy chọn nguồn ở chế độ hiệu năng tối đa. Cùng với đó, nếu cập nhật driver lên bản mới thì dễ so sánh sự thay đổi kiểu ngắt.

## Xem lại sóng và kênh

Tiếp theo là sóng. Apple khuyến nghị cài đặt: thống nhất SSID của từng băng tần thành một tên, kênh đặt tự động, băng tần 2.4GHz đặt bề rộng 20MHz. Băng 2.4GHz dễ nhiễu với lò vi sóng và thiết bị Bluetooth, đôi khi trùng kênh với router nhà lân cận. Microsoft cũng hướng dẫn cách đổi kênh để giảm nhiễu. Vì khoảng cách, tường, đồ nội thất kim loại cũng ảnh hưởng, việc xác nhận vị trí đặt hãy tham khảo thêm bài [Xử lý khi xuất hiện nơi Wi-Fi không tới được](/sns-affiliate-loop/vi/2026/12/15/wifi-dead-zone/).

## Xác nhận có lấy được địa chỉ IP không

Nếu mỗi lần ngắt lại thành "không có Internet", hãy nghi ngờ việc nhận địa chỉ IP. Trên Windows, chạy `ipconfig` trong Command Prompt và xem địa chỉ IPv4 có thành 169.254.x.x hay không. Theo Microsoft Support, đây là trạng thái không lấy được địa chỉ IP từ router, cần xác nhận DHCP có bật không. Lấy lại bằng `ipconfig /release` và `ipconfig /renew`; nếu không hết thì xem cài đặt DHCP của router. Nếu có nhiều máy chủ DHCP, địa chỉ bị trùng và mất ổn định, nên Apple khuyến nghị chỉ để một máy. Thời hạn thuê (thời gian cho mượn) cũng liên quan đến khoảng cách giữa các lần ngắt. RFC 2131 định nghĩa trình tự: thiết bị yêu cầu gia hạn, nếu địa chỉ không đúng thì máy chủ trả về phản hồi từ chối và thiết bị lấy lại cài đặt.

## Xác nhận cài đặt và firmware của router

Cuối cùng là phía router. Hướng dẫn dành cho Wi-Fi tại nhà của Bộ Nội vụ và Truyền thông Nhật Bản nêu 5 điểm: mã hóa bằng WPA2/WPA3, mật khẩu khó đoán, thiết bị còn trong thời hạn hỗ trợ, firmware mới nhất, xác nhận cài đặt định kỳ. Apple cũng khuyến nghị tự động cập nhật firmware và WPA3 (nếu còn thiết bị chưa hỗ trợ thì chế độ chuyển tiếp WPA2/WPA3). Sau khi đổi cài đặt, trên từng thiết bị hãy xóa mạng rồi tham gia lại thì mới áp dụng.

## Phân loại theo hiện tượng

| Hiện tượng | Nơi nghi ngờ | Cần xác nhận |
| --- | --- | --- |
| Ngắt theo chu kỳ thời gian cố định | Tiết kiệm điện của thiết bị | Quản lý nguồn adapter, kế hoạch nguồn |
| Ngắt ở phòng hay khung giờ cụ thể | Sóng・nhiễu | Kênh, bề rộng 2.4GHz, khoảng cách |
| Sau ngắt thành "không có Internet" | Địa chỉ IP | 169.254.x.x, release và renew |
| Mọi thiết bị trong nhà ngắt cùng lúc | Thân router | Firmware, đèn báo, số thiết bị kết nối |

## Tóm tắt

- Đèn sáng lại là khởi động lại, đèn vẫn sáng là kết nối lại — tách bạch như vậy
- Xác nhận trước cài đặt tiết kiệm điện và driver của adapter Wi-Fi trên thiết bị
- Xem lại kênh, bề rộng 2.4GHz, việc thống nhất SSID
- Xác nhận có nhận được địa chỉ IP không, kiểm tra trùng DHCP và thời hạn thuê
- Nếu vẫn tiếp tục, đưa firmware và cài đặt mã hóa lên bản mới

Cài đặt chung của Wi-Fi tại nhà hãy tham khảo thêm [cài đặt bảo mật Wi-Fi tại nhà](/sns-affiliate-loop/vi/2026/12/09/iteration-073-home-wifi-security/).

Đọc thêm: [Khi tối Wi-Fi có vẻ chậm — thứ tự xác nhận trong cùng điều kiện](/sns-affiliate-loop/vi/2026/12/15/wifi-slow-at-night/).

## Tài liệu tham khảo

- Microsoft Support, "Fix Wi-Fi connection issues in Windows": [trang](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (đã kiểm tra: 2026-12-15)
- Apple Support, "Recommended settings for Wi-Fi routers and access points": [trang](https://support.apple.com/en-us/102766) (đã kiểm tra: 2026-12-15)
- Bộ Nội vụ và Truyền thông Nhật Bản, "Về việc sử dụng an toàn mạng LAN không dây (Wi-Fi) (bảo đảm an ninh)": [trang](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (đã kiểm tra: 2026-12-15)
- IETF RFC 2131, "Dynamic Host Configuration Protocol": [trang](https://www.rfc-editor.org/rfc/rfc2131) (đã kiểm tra: 2026-12-15)

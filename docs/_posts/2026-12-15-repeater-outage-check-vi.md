---
layout: post
title: "Kiểm tra xem bộ khuếch đại Wi-Fi có bị lỗi hay không — phân loại lần lượt router chính, bộ khuếch đại, đường truyền"
description: "Khi bộ khuếch đại Wi-Fi gặp trục trặc, sắp xếp thủ tục phân loại lần lượt: xác nhận điểm kết nối, vị trí đặt, cài đặt bộ khuếch đại, lỗi ở router chính hay đường truyền."
category: network
translation_key: repeater-outage-check
lang: vi
permalink: /vi/2026/12/15/repeater-outage-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52223.svgaffiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BITNH+2LH2R6+5XO8+5ZEMQ"
affiliate_advertiser: "即モバ"

---

Khi bộ khuếch đại được đặt để kéo dài Wi-Fi trong nhà gặp trục trặc, bạn dễ nghi ngờ cả router chính lẫn đường truyền. Tuy nhiên, bộ khuếch đại chỉ là một chặng nằm giữa "router chính và thiết bị". Cách phân loại nhanh nhất là tiến hành theo thứ tự: thiết bị có đang kết nối vào bộ khuếch đại hay không, có nhận được sóng từ router chính hay không, hay lỗi nằm ở phía đường truyền.

Phiên bản tiếng Việt này không chứa các liên kết tiếp thị liên kết từ phiên bản tiếng Nhật.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Khi kiểm tra lỗi bộ khuếch đại, tiến hành theo thứ tự: xác nhận điểm kết nối, ghi lại hiện tượng, vị trí đặt, cài đặt và router chính, đường truyền và tư vấn">
<defs><marker id="arr-repeater-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Xác nhận điểm kết nối</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Ghi lại hiện tượng</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Vị trí đặt</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Cài đặt・router chính</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Đường truyền・tư vấn</text>
</svg>
<figcaption>Bộ khuếch đại là thiết bị nằm ở giữa, nên hãy lần lượt kiểm tra cả phía thiết bị lẫn phía router chính.</figcaption>
</figure>

## Trước tiên, kiểm tra "thiết bị có kết nối vào bộ khuếch đại hay không"

Kiểm tra SSID mà thiết bị đang hiển thị. Nếu router chính và bộ khuếch đại dùng cùng một SSID thì không thể phân biệt đang kết nối vào đâu. Cả trong thủ tục cài đặt, TP-Link cũng khuyến nghị đổi SSID phía bộ khuếch đại để phân biệt chắc chắn router chính và bộ khuếch đại. Nếu tách SSID riêng, có thể tách bạch hai trường hợp "kết nối được vào bộ khuếch đại nhưng không truyền được dữ liệu" và "không nhìn thấy SSID của bộ khuếch đại".

## Ghi lại hiện tượng và chia nơi cần nghi ngờ

Ghi vào một câu ngắn "từ khi nào, trên thiết bị nào, không làm được việc gì". Cùng là "không kết nối được" nhưng nơi cần nghi ngờ thay đổi theo hiện tượng.

| Hiện tượng | Nơi nghi ngờ trước | Cách xác nhận |
| --- | --- | --- |
| SSID của bộ khuếch đại không hiện ra | Nguồn điện・hỏng hóc của bộ khuếch đại | Nguồn điện, đèn báo, màn hình quản trị |
| Kết nối được vào bộ khuếch đại nhưng chậm・hay ngắt | Vị trí đặt・cách nhận sóng | Khoảng cách với router chính, vật cản, băng tần |
| Chỉ không truyền được khi đi qua bộ khuếch đại | Cài đặt bộ khuếch đại・độ tương thích với router chính | Màn hình quản trị, DHCP và bộ lọc MAC của router chính |
| Kết nối trực tiếp vào router chính vẫn không được | Router chính・đường truyền | Thử qua mạng có dây, xem thông tin lỗi |
| Chỉ một thiết bị cụ thể không được | Phía thiết bị | So sánh xem trên thiết bị khác có như vậy không |

## Kiểm tra vị trí đặt và cách nhận sóng

Bộ khuếch đại nhận sóng từ router chính rồi gửi đi lại. Nếu đặt quá xa router chính, sóng nhận được sẽ yếu và dù có khuếch đại thì chất lượng cũng không tăng lên. Hãy đặt ở khoảng giữa router chính và nơi sóng không tới được, tránh vật cản và các nguồn gây nhiễu như lò vi sóng. Khi đổi vị trí, hãy thực hiện cùng một phép kiểm tra ở cùng nơi đặt, cùng thiết bị rồi so kết quả, tránh đổi nhiều điều kiện cùng một lúc. Khi ngắt kết nối xảy ra liên tục, có thể tham khảo thêm nội dung phân loại khi Wi-Fi bị ngắt quãng.

## Xem màn hình quản trị và cài đặt của bộ khuếch đại

Trên màn hình quản trị của bộ khuếch đại, xác nhận trạng thái kết nối tới router chính, SSID, phương thức bảo mật và phiên bản firmware. Cài đặt ban đầu thường theo trình tự: kết nối vào SSID của bộ khuếch đại, mở màn hình quản trị, quét SSID của router chính rồi nhập mật khẩu (thủ tục của TP-Link). Công ty này cũng lưu ý: nếu phía router chính bật lọc địa chỉ MAC, tắt máy chủ DHCP hoặc bật SSID ẩn thì bộ khuếch đại có thể không kết nối được vào router chính. Sau khi đổi cài đặt, hãy thử từng cái một.

## Loại bỏ khả năng ở phía router chính và đường truyền

Đến gần bộ khuếch đại, kết nối trực tiếp vào SSID của router chính và thử mở cùng một trang web. Nếu dùng trực tiếp router chính được nhưng chỉ qua bộ khuếch đại là không được thì lỗi ở phía bộ khuếch đại; nếu cả hai đều không được thì lỗi ở router chính hoặc đường truyền. Nếu qua mạng LAN có dây cũng có hiện tượng tương tự thì khả năng cao lỗi nằm ngoài bộ khuếch đại. Hãy xác nhận thông tin lỗi của nhà cung cấp đường truyền (như NTT Đông Nhật Bản) trong cùng khung giờ. Thiết bị dù hiển thị "đã kết nối" vẫn có thể không nhận được địa chỉ qua DHCP và không truyền được dữ liệu, và có thể tiếp tục dùng địa chỉ cũ cho tới khi hết thời hạn thuê (RFC 2131). Bức toàn cảnh việc phân loại được tổng hợp trong bài Kiểm tra xem Wi-Fi có bị lỗi hay không, còn phía router chính được tổng hợp trong bài [Kiểm tra xem router có bị lỗi hay không](/sns-affiliate-loop/vi/2026/12/15/router-outage-check/).

## Tóm tắt

- Trước tiên, dùng SSID kiểm tra "thiết bị có kết nối vào bộ khuếch đại hay không" và tách SSID của router chính với bộ khuếch đại
- Ghi lại hiện tượng; khi đổi vị trí đặt thì so sánh trong cùng điều kiện và thử từng cái một
- Loại bỏ dần khả năng ở bên ngoài theo thứ tự: kết nối trực tiếp router chính, mạng có dây, thông tin lỗi
- Nếu không hết lỗi, hãy kèm số kiểu máy, phiên bản firmware, thời điểm phát sinh và thủ tục đã thử để liên hệ tư vấn

Đọc thêm: Quyết định vị trí đặt bộ khuếch đại — kiểm tra lần lượt khoảng cách với router chính, độ cao, vật cản.

## Tài liệu tham khảo

- TP-Link, "Về cài đặt ban đầu của thiết bị lặp (trình duyệt web)": [trang](https://www.tp-link.com/jp/support/faq/1577/) (đã kiểm tra: 2026-12-15)
- TP-Link, "Về thủ tục cài đặt ban đầu của thiết bị lặp LAN không dây": [trang](https://www.tp-link.com/jp/support/faq/1699/) (đã kiểm tra: 2026-12-15)
- NTT Đông Nhật Bản, "Về sự cố, lỗi, thiên tai": [trang](https://www.ntt-east.co.jp/info/trouble.html) (đã kiểm tra: 2026-12-15)
- RFC 2131, "Dynamic Host Configuration Protocol": [trang](https://www.rfc-editor.org/rfc/rfc2131) (đã kiểm tra: 2026-12-15)

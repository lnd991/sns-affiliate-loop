---
layout: post
title: "Xem lại cấu hình thiết bị mesh Wi-Fi — kiểm tra từ vị trí node đến roaming"
description: "Khi xem lại cấu hình mesh Wi-Fi, sắp xếp trình tự kiểm tra: ghi lại hiện trạng, vị trí node và cách kết nối, SSID và băng tần, roaming, địa chỉ IP, cập nhật và bảo vệ."
category: network
translation_key: mesh-device-settings-review
lang: vi
permalink: /vi/2026/12/15/mesh-device-settings-review/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52226.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

Mesh Wi-Fi là cơ chế nhiều thiết bị vận hành như một mạng thống nhất. Khi thêm node, khi chỗ đặt thay đổi vì chuyển nhà hay sắp xếp lại nội thất, khi firmware được cập nhật, cấu hình thường vô tình không còn khớp với "ngôi nhà hiện tại". Mục đích của việc xem lại không phải khởi tạo lại tất cả, mà là giữ nguyên hiện trạng và sửa từng cái một các cấu hình không phát huy tác dụng và cấu hình nguy hiểm.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Xem lại cấu hình mesh Wi-Fi tiến theo thứ tự: ghi lại, vị trí và kết nối, SSID và băng tần, roaming, cập nhật và bảo vệ">
<defs><marker id="arr-mesh-device-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Ghi lại</text>
<path d="M152 75H168" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="168" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="240" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Vị trí, kết nối</text>
<path d="M312 75H328" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="328" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="400" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. SSID, băng tần</text>
<path d="M472 75H488" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="488" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="560" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Roaming</text>
<path d="M632 75H648" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="648" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="720" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Cập nhật, bảo vệ</text>
</svg>
<figcaption>Đừng gom thay đổi lại một lần, ghi lại rồi tiến từng mục thì khi có sự cố có thể tách riêng nguyên nhân.</figcaption>
</figure>

## Quyết định thứ tự xem lại và ghi lại hiện trạng

Trước khi vào màn hình quản lý, ghi ra node nào là máy gốc, node nào là máy con, mỗi node kết nối hữu tuyến hay vô tuyến, và phiên bản firmware đã đồng đều chưa. Cũng ghi lại SSID, mật khẩu, phạm vi DHCP, danh sách thiết bị đã cố định. Nếu ghi xuất cấu hình trước khi thay đổi thì có thể tách riêng nguyên nhân. Việc sắp xếp cấu hình của router đơn lẻ tham khảo phần [xem lại cấu hình router](/sns-affiliate-loop/vi/2026/12/15/router-settings-review/), các mục xác nhận trước khi đưa vào sử dụng tham khảo phần [kiểm tra trước khi lắp đặt mesh Wi-Fi](/sns-affiliate-loop/vi/2026/12/11/mesh-wifi-checklist/).

## Xác nhận vị trí node và backhaul

Trong mesh, các node kết nối với nhau và tiếp sóng. Nếu đặt máy con quá xa máy gốc, dù sóng đến được thiết bị đầu cuối, đường truyền kết nối giữa các node (backhaul) trở nên mảnh và tốc độ không ra. Mỗi sàn một máy là chuẩn, giảm số lần vượt sàn và tường, và tránh gần lò vi sóng, kệ kim loại, bể cá. Nếu nhà có đi dây LAN, chuyển sang backhaul hữu tuyến sẽ giảm liên kết vô tuyến giữa các node. Cách tách riêng phòng không bắt được sóng được tổng hợp trong phần [đối sách khi xuất hiện chỗ Wi-Fi không tới được](/sns-affiliate-loop/vi/2026/12/15/wifi-dead-zone/).

## Sắp xếp thiết kế SSID và băng tần

Wi-Fi Alliance giải thích rằng Wi-Fi EasyMesh kết hợp nhiều điểm truy cập tạo thành một mạng, và dẫn thiết bị đầu cuối về điểm truy cập tốt hơn theo thay đổi tình trạng. Để thiết bị không bám vào SSID cũ, xóa SSID không dùng, và tách mạng thường dùng với mạng dành cho khách. Quyết định vai trò như 2,4GHz cho thiết bị gia điện và IoT, 5GHz và 6GHz cho PC làm việc và họp trực tuyến, thì việc quyết nơi kết nối trở nên dễ dàng. Hiệu quả của band steering khác nhau theo thiết bị đầu cuối, nên trong lúc tách nguyên nhân cũng có cách tạm thời chuẩn bị SSID theo từng băng tần.

## Xác nhận roaming và nơi kết nối

Trong cùng một nhà, cũng có khi thiết bị không chuyển sang node gần đó mà tiếp tục kết nối với node xa. Nhìn node kết nối và cường độ sóng trên màn hình quản lý của thiết bị, di chuyển giữa các phòng để xác nhận. EasyMesh được cho là có chức năng dẫn thiết bị về kết nối tối ưu và tránh nhiễu, nhưng việc hỗ trợ phụ thuộc vào tổ hợp thiết bị và thiết bị đầu cuối. Nếu không chuyển được, nghi theo thứ tự vị trí node, firmware, và cài đặt tiết kiệm điện phía thiết bị đầu cuối.

## Sắp xếp địa chỉ IP và DHCP

Địa chỉ IP trong nhà thường dùng địa chỉ riêng tư (10.x, 172.16〜31.x, 192.168.x) được định nghĩa trong RFC 1918. DHCP theo RFC 2131 định nghĩa việc cấp phát tự động, động, thủ công. Nếu mesh tạo thành router kép, DHCP server khác nhau chạy cho từng thiết bị, trở thành nguyên nhân không tìm thấy máy in hay NAS. Thu hẹp còn một máy cấp phát DHCP, và quản lý máy in v.v. bằng cấp phát cố định hoặc dự trữ. Vì home.arpa được dự trữ cho việc phân giải tên cục bộ, cấu hình tên thiết bị cũng sắp xếp được theo dòng này (RFC 8375).

## Chốt cập nhật và cấu hình quản trị

Cuối cùng, cập nhật firmware của toàn bộ node về cùng một hệ, và đổi mật khẩu màn hình quản lý thành mật khẩu mạnh cho từng thiết bị. Mã hóa chọn cách mã hóa mới nhất mà thiết bị hỗ trợ (WPA3, nếu khó thì WPA2), và các chức năng không dùng (quản lý từ bên ngoài, bật thường trực WPS, chế độ tương thích cũ) chỉ bật khi cần. Sau khi thay đổi, sao lưu cấu hình, và để lại kèm ngày tháng trong danh sách.

## Tóm tắt

- Trước khi thay đổi, ghi lại node đang kết nối, cách kết nối, SSID, phạm vi DHCP
- Giảm khoảng cách và vật cản giữa các node, nếu được chuyển sang backhaul hữu tuyến
- Quyết định vai trò của SSID và băng tần, roaming xác nhận bằng nơi kết nối và cường độ sóng
- Thu hẹp còn một máy cấp phát DHCP, danh sách hóa cấp phát cố định
- Cập nhật toàn bộ node, đồng đều mật khẩu quản trị và cách mã hóa

## Tài liệu tham khảo

- Wi-Fi Alliance, "Alternative Topologies" (giải thích về Wi-Fi EasyMesh): [trang](https://www.wi-fi.org/alternative-topologies) (đã kiểm tra: 2026-12-15)
- IETF RFC 1918, "Address Allocation for Private Internets": [tài liệu](https://www.rfc-editor.org/rfc/rfc1918.html) (đã kiểm tra: 2026-12-15)
- IETF RFC 2131, "Dynamic Host Configuration Protocol": [tài liệu](https://www.rfc-editor.org/rfc/rfc2131.html) (đã kiểm tra: 2026-12-15)
- IETF RFC 8375, "Special-Use Domain 'home.arpa.'": [tài liệu](https://www.rfc-editor.org/rfc/rfc8375.html) (đã kiểm tra: 2026-12-15)

---
layout: post
title: "Xem lại cài đặt bộ khuếch đại — kiểm tra lần lượt trạng thái kết nối, SSID, lưu ý khi dùng chung"
description: "Khi xem lại cài đặt bộ khuếch đại, sắp xếp thủ tục kiểm tra theo thứ tự: ghi lại hiện trạng, trạng thái kết nối với router chính, SSID và mã hóa, dùng chung với mesh, firmware."
category: network
translation_key: repeater-settings-review
lang: vi
permalink: /vi/2026/12/15/repeater-settings-review/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52225.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

Bộ khuếch đại (repeater) thường bị dùng lâu với nguyên trạng cài đặt từ lúc lắp đặt. Khi có thay router chính, chuyển nhà, đổi cài đặt bảo mật hay tăng số thiết bị kết nối, có khi chỉ riêng bộ khuếch đại vẫn ôm cài đặt cũ. Ở đây, sắp xếp thứ tự các mục cần kiểm tra khi xem lại cài đặt bộ khuếch đại. Vì tên mục trên màn hình và thông tin hiển thị khác nhau theo kiểu máy, hãy tiến hành với hướng dẫn sử dụng của từng hãng ở bên cạnh.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Việc xem lại cài đặt bộ khuếch đại được kiểm tra theo thứ tự: ghi lại, trạng thái kết nối, SSID và mã hóa, dùng chung và cập nhật">
<defs><marker id="arr-repeater-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Ghi lại</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-settings-review)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Trạng thái kết nối</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-settings-review)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. SSID・mã hóa</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-settings-review)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Dùng chung・cập nhật</text>
</svg>
<figcaption>Ghi lại hiện trạng trước khi đổi cài đặt, và hoàn tất trước việc xác nhận vị trí đặt và kết nối.</figcaption>
</figure>

## Trước khi xem lại, xuất ra cài đặt hiện tại

Đăng nhập vào màn hình quản trị, ghi lại SSID của bộ khuếch đại, SSID của router chính, chế độ kết nối (khuếch đại, bridge v.v.), phương thức mã hóa, mật khẩu, phiên bản firmware. Vì tên mục khác nhau theo kiểu máy, nếu dùng được ảnh chụp màn hình hay lưu tệp cài đặt thì hãy giữ lại. Việc này không chỉ để quay về trạng thái cũ sau khi đổi, mà còn giúp đánh giá cài đặt nào hiện vẫn cần thiết. Việc kiểm tra thân router nếu thực hiện theo cùng thứ tự với bài [Xem lại cài đặt router](/sns-affiliate-loop/vi/2026/12/15/router-settings-review/) thì không phải kiểm tra trùng lặp.

## Xác nhận trạng thái kết nối với router chính

Về cơ bản, bộ khuếch đại được đặt tại điểm giữa router chính và thiết bị. Đặt gần router chính thì mất ý nghĩa khuếch đại, đặt ở nơi sóng yếu thì kết nối của bản thân bộ khuếch đại mất ổn định. Màn hình quản trị thường hiển thị cường độ sóng với router chính và tốc độ liên kết; nếu số thấp, hãy đổi vị trí đặt để so sánh. Việc phân loại phòng nào sóng không tới được được đề cập trong bài [Xử lý khi xuất hiện nơi Wi-Fi không tới được](/sns-affiliate-loop/vi/2026/12/15/wifi-dead-zone/).

## Đồng bộ cài đặt SSID và mã hóa

Bộ khuếch đại có hai kiểu cài đặt: kế thừa SSID giống router chính, và phát SSID riêng của bộ khuếch đại. Các hiện tượng như thiết bị không tự chuyển đổi, điểm kết nối lúc này lúc kia, có thể do cách phát SSID. Mã hóa chọn WPA2 hoặc WPA3, mật khẩu chọn loại khó đoán. Hướng dẫn dành cho hộ gia đình của Bộ Nội vụ và Truyền thông Nhật Bản cũng nêu các điểm: phương thức mã hóa, mật khẩu, cập nhật firmware, xác nhận cài đặt định kỳ.

## Dùng chung với chức năng mesh: xem các hạn chế của nhà sản xuất

Nếu dùng trộn lẫn mesh Wi-Fi và bộ khuếch đại, trạng thái kết nối có thể mất ổn định. Trong thông tin xác nhận kết nối của chức năng lặp Aterm, NEC ghi rõ rằng việc dùng chung mạng mesh với bộ khuếch đại không dùng chức năng mesh không được bảo đảm hoạt động. Vì sự kết hợp giữa router chính và bộ khuếch đại thay đổi theo từng số kiểu máy, hãy xác nhận thông tin xác nhận kết nối của từng hãng. Nếu đang cân nhắc chuyển sang mesh, phần [kiểm tra trước khi đưa mesh Wi-Fi vào sử dụng](/sns-affiliate-loop/vi/2026/12/11/mesh-wifi-checklist/) cũng hữu ích.

## Xác nhận firmware và các hạn chế

Các lưu ý như cập nhật xong thì cài đặt bị khởi tạo lại, một số chức năng thay đổi, được ghi trong hướng dẫn của nhà sản xuất. Hãy ghi lại cài đặt trước khi cập nhật và tiến hành với giả định sẽ kết nối lại sau cập nhật. Trong hướng dẫn của Aterm, khi dùng chức năng lặp bắt buộc phải dùng phiên bản firmware mới nhất và đọc phần chú thích (hạn chế). Với thiết bị đã hết thời hạn hỗ trợ, việc thay mới cũng trở thành một lựa chọn.

## Các mục xác nhận sau khi thay đổi

| Mục xác nhận | Nơi xem | Mốc đánh giá |
| --- | --- | --- |
| Cường độ sóng với router chính | Màn hình quản trị bộ khuếch đại | Có đang đặt ở nơi sóng yếu không |
| Điểm kết nối của thiết bị | Cài đặt Wi-Fi của thiết bị | Có kết nối vào SSID mong muốn không |
| Phương thức mã hóa | Màn hình cài đặt bộ khuếch đại | Có phải WPA2 hoặc WPA3 không |
| Firmware | Màn hình quản trị | Có phải bản mới nhất không |
| Số thiết bị kết nối | Màn hình quản trị bộ khuếch đại | Có thiết bị ngoài dự kiến đang kết nối không |

## Tóm tắt

- Ghi lại SSID, chế độ kết nối, mã hóa, firmware trước khi thay đổi
- Xem cường độ sóng với router chính và điều chỉnh vị trí đặt trước
- Dùng chung với mesh: xác nhận theo từng số kiểu máy qua thông tin xác nhận kết nối và hạn chế của nhà sản xuất

Đọc thêm: [Xem lại cài đặt thiết bị mesh Wi-Fi — kiểm tra từ bố trí node đến roaming](/sns-affiliate-loop/vi/2026/12/15/mesh-device-settings-review/).

## Tài liệu tham khảo

- Bộ Nội vụ và Truyền thông Nhật Bản, "Về việc sử dụng an toàn mạng LAN không dây (Wi-Fi) (bảo đảm an ninh)": [trang](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (đã kiểm tra: 2026-12-15)
- NEC Platforms, "Thông tin xác nhận kết nối chức năng lặp Wi-Fi (LAN không dây) dòng Aterm": [trang](https://www.aterm.jp/support/connect/relay/index.html) (đã kiểm tra: 2026-12-15)
- Buffalo, "Hỗ trợ khách hàng": [trang](https://www.buffalo.jp/support/) (đã kiểm tra: 2026-12-15)

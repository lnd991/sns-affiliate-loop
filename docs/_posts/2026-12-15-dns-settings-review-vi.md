---
layout: post
title: "Xem lại cài đặt DNS — các mục kiểm tra phần phân giải tên tại nhà và cách quay về"
description: "Khi xem lại cài đặt DNS, bài viết sắp xếp việc ghi giá trị hiện tại, xác nhận nơi chỉ định giữa PC・router・thiết bị đầu cuối, các mục ưu tiên nhìn, kiểm tra sau khi đổi và cách quay về."
category: network
translation_key: dns-settings-review
date: 2026-12-15 00:00:00 +0900
lang: vi
permalink: /vi/2026/12/15/dns-settings-review/
image: /assets/img/post-52085.svgaffiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BITNH+2LH2R6+5XO8+5ZEMQ"
affiliate_advertiser: "即モバ"

---

Chuyển đường truyền, thay router, thêm thiết bị đầu cuối dùng cho công việc. Trước và sau những dịp đó, có khi chỉ cài đặt DNS còn sót lại cũ. Mục đích xem lại không phải là đưa vào "cài đặt nhanh hơn", mà là nắm được bây giờ ở đâu đang chỉ định cái gì, giảm sự ghi đè không giải thích được. Điều kiện tiên quyết là tạo trạng thái có thể quay về trước khi đổi.

Phiên bản tiếng Việt này không chứa các liên kết tiếp thị liên kết từ phiên bản tiếng Nhật.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Xem lại cài đặt DNS tiến hành theo thứ tự: ghi lại, xác nhận hiện trạng, mục ưu tiên, đổi từng cái một, xác nhận và ghi lại">
<defs><marker id="arr-dns-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="76" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Ghi lại</text>
<path d="M144 75H168" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="168" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="236" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Xem hiện trạng</text>
<path d="M304 75H328" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="328" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="396" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Mục ưu tiên</text>
<path d="M464 75H488" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="488" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="556" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Đổi từng cái</text>
<path d="M624 75H648" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="648" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="716" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Xác nhận・ghi lại</text>
</svg>
<figcaption>Trước khi đổi thì ghi lại, tiến từng mục ưu tiên cao một cái, xong thì cập nhật bản ghi.</figcaption>
</figure>

## Trước khi xem lại, ghi lại cài đặt hiện tại

Trên Windows chạy `ipconfig /all` trong nhắc lệnh thì có thể liệt kê cài đặt bao gồm cả địa chỉ máy chủ DNS của từng bộ điều hợp. Trong bài giải thích của Microsoft Learn cũng ghi rằng ipconfig là lệnh dùng để hiển thị giá trị cài đặt TCP/IP và cập nhật cài đặt DNS. Mở cả màn hình quản lý router, cài đặt Wi-Fi của điện thoại thông minh, ghi lại giá trị hiện tại tương tự. Trong thủ tục của Google Public DNS cũng khuyên ghi lại địa chỉ máy chủ hiện tại trước khi đổi. Nếu ghi chú giữ 3 điểm ngày・lý do・giá trị gốc, việc quyết quay về khi bất ổn sẽ nhanh hơn.

## Cài đặt chia thành "PC・router・thiết bị đầu cuối"

Chỉ định DNS không chỉ ở một nơi. Có nhiều tầng: giá trị router phân phối cho mọi thiết bị bằng DHCP, giá trị nhập thủ công vào PC, "DNS riêng" của điện thoại thông minh hay DoH của trình duyệt (DNS qua HTTPS) v.v. Trong hướng dẫn 1.1.1.1 của Cloudflare cũng giải thích mặc định dùng máy chủ DNS của ISP và có thể chọn nơi đổi cho từng thiết bị đầu cuối hay router. Nếu cài đặt thủ công còn sót trên PC, có khi được ưu tiên hơn giá trị phía router. Trước hết sắp xếp theo từng tầng "tự động hay thủ công", cũng xác nhận có không đặt cùng một địa chỉ DNS vào cả primary lẫn secondary. Google cũng hướng dẫn vì độ tin cậy hãy cài ít nhất 2 địa chỉ và không chỉ định cùng giá trị.

## Các mục ưu tiên nhìn

Đừng đổi tất cả cùng lúc, xác nhận theo thứ tự sau.

- Có cài đặt thủ công không lý do còn sót không (cơ bản trả về lấy tự động rồi xem tình hình)
- Địa chỉ của nhà cung cấp trước hay router cũ có còn sót ở IPv4 hay IPv6 không
- Secondary chưa cài, hay đã thành cùng giá trị với primary chưa
- VPN, trình duyệt, cài đặt thiết bị đầu cuối có ghi đè DNS không
- Bao gồm thiết bị của gia đình, có cùng hiện tượng không

Các mục kiểm tra phía router được xử lý trong bài xem lại cài đặt router, cài đặt phía Wi-Fi được xử lý trong bài xem lại cài đặt Wi-Fi.

## Quyết nơi nhìn từ hiện tượng

DNS chia vai trò thành resolver thay mặt hỏi và máy chủ có thông tin tên miền (RFC 1034). Chỉ một trang bất ổn và không phân giải được mọi tên thì nơi nghi ngờ khác nhau.

| Hiện tượng | Nơi nhìn đầu tiên | Điều cần xác nhận |
| --- | --- | --- |
| Không phân giải được tên ở mọi thiết bị | Router | DNS thượng nguồn, khởi động lại |
| Chỉ một PC nhất định | Cài đặt PC | DNS thủ công, VPN, hosts |
| Chỉ không mở được một trang nhất định | Thiết bị đầu cuối・trình duyệt | Bộ nhớ đệm, DoH, DNS riêng |
| Bất ổn ngay sau khi đổi cài đặt | Thay đổi ngay trước đó | Trả về giá trị gốc |
| Chỉ không mở được khi đi vắng | Thiết bị đầu cuối | Cài đặt riêng theo từng mạng |

## Đổi từng cái một, cho đến xác nhận và ghi lại

Đổi xong thì xóa bộ nhớ đệm DNS bằng `ipconfig /flushdns`, mở lại bằng trình duyệt. Microsoft Learn cũng giải thích công dụng xóa bộ nhớ đệm khi gặp rắc rối DNS. Trong thủ tục của Google hướng dẫn phương pháp thử mở theo tên hay mở theo địa chỉ IP. Mở được theo IP mà không mở được theo tên thì nghi cài đặt DNS. Ngược lại cả hai đều không mở được thì xác nhận trước phía đường truyền hay Wi-Fi. Tách hiện tượng phân giải tên được tổng hợp trong bài [Tách hiện tượng khi không phân giải được tên miền](/sns-affiliate-loop/vi/2026/12/15/dns-not-resolving/). Dùng một thời gian nếu có vấn đề thì trả về giá trị gốc, cuối cùng ghi lại ngày đổi・giá trị・lý do.

## Tóm tắt

- Xem lại không phải là đổi, mà bắt đầu từ ghi giá trị hiện tại của PC・router・thiết bị đầu cuối
- Cài đặt thủ công không có lý do thì trả về lấy tự động, xem cả IPv4 và IPv6
- Primary và secondary dùng địa chỉ khác nhau, xác nhận nguồn ghi đè theo từng tầng
- Đổi từng cái một, gộp chung xóa bộ nhớ đệm và xác nhận cả tên・IP
- Có vấn đề thì trả về giá trị gốc, cập nhật ngày đổi・giá trị・lý do

## Tài liệu tham khảo

- Google for Developers, "Get Started | Public DNS": [trang](https://developers.google.com/speed/public-dns/docs/using) (đã kiểm tra: 2026-12-15)
- Cloudflare Docs, "Set up | 1.1.1.1": [trang](https://developers.cloudflare.com/1.1.1.1/setup/) (đã kiểm tra: 2026-12-15)
- Microsoft Learn, "ipconfig": [trang](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (đã kiểm tra: 2026-12-15)
- RFC 1034, "Domain Names - Concepts and Facilities": [trang](https://www.rfc-editor.org/rfc/rfc1034.html) (đã kiểm tra: 2026-12-15)

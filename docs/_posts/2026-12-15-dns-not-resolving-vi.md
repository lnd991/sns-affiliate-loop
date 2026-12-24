---
layout: post
title: "Tách hiện tượng khi không phân giải được tên miền — xác nhận theo thứ tự từ DNS"
description: "Khi không phân giải được tên miền, bài viết sắp xếp thủ tục tách bạch theo thứ tự: có nối được bằng địa chỉ IP không, bộ nhớ đệm DNS, cài đặt máy chủ DNS, phía router."
category: network
translation_key: dns-not-resolving
date: 2026-12-15 00:00:00 +0900
lang: vi
permalink: /vi/2026/12/15/dns-not-resolving/
image: /assets/img/post-52012.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

Hiện "không tìm thấy máy chủ" dù bản thân Wi-Fi vẫn đang nối. Lúc này thứ cần nghi là DNS đảm nhận phân giải tên miền. Tách bạch bằng việc có nối được bằng địa chỉ IP hay không thì chỗ của nguyên nhân sẽ hiện ra.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Khi không phân giải được tên miền, kiểm tra theo thứ tự: nối bằng IP, bộ nhớ đệm, cài đặt DNS, phía router">
<defs><marker id="arr52012" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Xác nhận nối IP</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Bộ nhớ đệm</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Cài đặt DNS</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Phía router</text>
</svg>
<figcaption>Khi không mở được theo tên, liệu mở được ở dạng số hay không sẽ cho biết có phải vấn đề DNS hay không.</figcaption>
</figure>

## Xác nhận có tới được bằng địa chỉ IP không

Trước hết, xem có tới được đối tác bằng con số địa chỉ IP chứ không phải tên không. Trên Windows dùng `ping` trong nhắc lệnh, xác nhận có phản hồi từ gateway mặc định hay máy chủ DNS không. Xác nhận địa chỉ IP và máy chủ DNS hiện tại bằng `ipconfig` là điểm xuất phát. Nối được bằng số mà không mở được bằng tên thì đó là vấn đề phía phân giải tên, không phải đường truyền hay Wi-Fi.

## Xóa bộ nhớ đệm DNS

Kết quả phân giải cũ còn lại trong bộ nhớ đệm thì ngay sau khi địa chỉ đối tác đổi, phân giải tên có khi thất bại. Trên Windows có thể xóa bộ nhớ đệm máy khách DNS bằng `ipconfig /flushdns`. Trong bài giải thích `ipconfig` của Microsoft Learn cũng ghi tùy chọn này. Sau khi xóa, mở lại bằng trình duyệt một lần nữa.

## Thử phân giải theo tên

Dùng `nslookup` thì có thể xác nhận máy chủ DNS trả về gì với tên đã chỉ định. Trong bài giải thích `nslookup` của Microsoft Learn giải thích cách hỏi máy chủ DNS. Nếu trả về kết quả như không phân giải được tên, hết thời gian chờ, thì nghi cài đặt hay phản hồi phía máy chủ DNS. Trong hướng dẫn khắc phục sự cố của Google Public DNS cũng hướng dẫn thủ tục xác nhận câu hỏi đến DNS có tới hay không.

## Xem cài đặt máy chủ DNS và phía router

Khi lấy địa chỉ IP ở chế độ tự động, thông thường máy chủ DNS cũng được đưa từ router. Nếu PC đang đặt DNS thủ công, hãy tạm trả về chế độ tự động để thử. Nếu không phân giải được tên ở mọi thiết bị, có khi xử lý được bằng cài đặt DNS phía router hay khởi động lại router. Nếu bất ổn ngay sau khi đổi cài đặt, ưu tiên trả lại thay đổi đó.

## Tách hiện tượng

| Hiện tượng | Nơi nghi ngờ | Điều cần xác nhận |
| --- | --- | --- |
| Chỉ không mở được theo tên | Bộ nhớ đệm・cài đặt DNS | `ipconfig /flushdns`, trả về chế độ tự động |
| Cả IP cũng không tới | Đường truyền・Wi-Fi | Phản hồi gateway bằng `ping` |
| Chỉ không mở được một trang nhất định | Phân giải tên phía đối tác | Có phân giải được bằng `nslookup` không |
| Không mở được ở mọi thiết bị | Phía router | Cài đặt DNS và khởi động lại |

## Tóm tắt

- Không mở được theo tên thì trước hết xác nhận có tới được bằng IP không
- Xem cài đặt hiện tại bằng `ipconfig`, bộ nhớ đệm xóa bằng `/flushdns`
- Xác nhận phản hồi máy chủ DNS bằng `nslookup`
- Nếu xảy ra ở mọi thiết bị, xác nhận cài đặt phía router và khởi động lại

Xác nhận bản thân đường truyền có thể tham khảo thêm bài [cách chọn đường truyền Internet tại nhà](/sns-affiliate-loop/vi/2026/12/09/iteration-068-home-internet-line/), môi trường mạng toàn nhà thì tham khảo bài [mạng home office khi làm việc tại nhà](/sns-affiliate-loop/vi/2026/12/09/iteration-139-home-office-network/).

Đọc thêm: Xác nhận khi không nối được VPN — tách bạch đường truyền, thông tin đăng nhập, cài đặt ứng dụng, liên hệ nội bộ theo thứ tự; Xác nhận khi đèn LAN cable không sáng — xem theo thứ tự cắm, cổng, cáp, cài đặt; Tách hiện tượng độ trễ remote desktop — xem theo thứ tự đường truyền, PC đối tác, tải hiển thị, thời điểm trong ngày; Khi không nối được bằng IPv6 — tách bạch đường truyền, router, thiết bị đầu cuối; Khi không thấy SSID 5GHz — [xác nhận cả thiết bị đầu cuối và router](/sns-affiliate-loop/vi/2026/12/15/wifi-5ghz-invisible/).

## Tài liệu tham khảo

- Microsoft Learn, "ipconfig": [trang](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (đã kiểm tra: 2026-12-15)
- Microsoft Learn, "nslookup": [trang](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) (đã kiểm tra: 2026-12-15)
- Google for Developers, "Troubleshooting | Public DNS": [trang](https://developers.google.com/speed/public-dns/docs/troubleshooting) (đã kiểm tra: 2026-12-15)

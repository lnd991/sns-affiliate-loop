---
layout: post
title: "Thủ tục chuyển nhà của router — sắp xếp lần lượt việc chuyển đường truyền và kết nối lại thiết bị"
description: "Để không lúng túng khi chuyển nhà ảnh hưởng thế nào tới đường truyền và router, sắp xếp theo thứ tự: xác nhận vùng cung cấp, chọn giữa chuyển dịch・mới・hủy hợp đồng, các thứ cần chuẩn bị, chuẩn bị thiết bị và đi dây, kết nối lại sau khi thông tuyến."
category: network
translation_key: router-moving
lang: vi
permalink: /vi/2026/12/15/router-moving/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52096.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

Khi chuyển nhà, nếu quyết định trước cách xử lý đường truyền và router thì ngày dọn sẽ nhẹ nhàng hơn. Đường truyền chia thành "chuyển dịch・mới・hủy hợp đồng", còn cách chuẩn bị router thay đổi tùy thuê hay tự mua. Sắp xếp theo thứ tự từ khâu xác nhận đến kết nối lại.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Chuyển nhà tiến hành theo thứ tự: xác nhận vùng phục vụ, chọn thủ tục, sắp ngày thi công, ghi lại cài đặt, kết nối lại sau thông tuyến">
<defs><marker id="arr-router-moving" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="148" height="60" rx="10" fill="#312e81"/>
<text x="82" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Xác nhận vùng phục vụ</text>
<path d="M160 75H188" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-moving)"/>
<rect x="192" y="45" width="148" height="60" rx="10" fill="#312e81"/>
<text x="266" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Chọn thủ tục</text>
<path d="M344 75H372" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-moving)"/>
<rect x="376" y="45" width="148" height="60" rx="10" fill="#312e81"/>
<text x="450" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Sắp ngày thi công</text>
<path d="M528 75H556" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-moving)"/>
<rect x="560" y="45" width="112" height="60" rx="10" fill="#312e81"/>
<text x="616" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Ghi lại cài đặt</text>
<path d="M676 75H700" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-moving)"/>
<rect x="704" y="45" width="88" height="60" rx="10" fill="#312e81"/>
<text x="748" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Kết nối lại</text>
</svg>
<figcaption>Thủ tục đường truyền và chuẩn bị router tiến hành song song, sau thông tuyến thì xác nhận kết nối.</figcaption>
</figure>

## Trước tiên quyết định "chuyển dịch・mới・hủy"

Nếu dùng tiếp cùng đường truyền ở nơi mới thì là "chuyển dịch"; nếu đổi nhà cung cấp thì là "mới" cùng với "hủy" đường truyền cũ; nếu không dùng nữa thì là "hủy". Trang thủ tục của NTT Đông Nhật Bản cũng chia thành chuyển dịch・dùng tiếp・mới / đổi nhà cung cấp・hủy.

| Cách chọn | Trường hợp phù hợp | Lưu ý |
| --- | --- | --- |
| Chuyển dịch | Tiếp tục cùng nhà cung cấp, hợp đồng | Xác nhận chi phí thi công và ngày thi công |
| Mới + hủy | Đổi nhà cung cấp, xem lại gói cước | Không chồng lấn ngày thông tuyến và ngày hủy |
| Hủy | Không dùng đường truyền | Xác nhận việc trả thiết bị thuê |

Với đường quang collab, bạn liên hệ với nhà cung cấp nơi ký hợp đồng chứ không phải NTT (NTT Đông Nhật Bản, NTT Tây Nhật Bản).

## Xác nhận trước vùng cung cấp và ngày thi công

Trước khi làm thủ tục, xác nhận ở nơi chuyển đến có dùng được cùng dịch vụ không. Trang của NTT Đông Nhật Bản hướng dẫn trình tự xác nhận vùng cung cấp nơi ở mới rồi mới đăng ký, và cho biết tùy tình trạng thiết bị có thể phải chờ để sử dụng hoặc không dùng được. NTT Tây Nhật Bản cho biết có thể mất khoảng 2–4 tuần để Internet dùng được, nên nếu dùng cho công việc hãy đăng ký sớm với dư thời gian.

Chuyển dịch cần thi công thông tuyến và chi phí thi công. Trên trang của NTT Đông Nhật Bản, như ví dụ tại thời điểm tháng 11 năm 2026, chi phí thi công chuyển dịch khi đăng ký qua web là: lắp mới dây trong nhà 22.000 yên, dây sẵn có 11.660 yên (đã gồm thuế), cộng thêm 3.300 yên cho cuối tuần và ngày nghỉ. Số tiền sẽ được xác nhận lúc đăng ký.

## Những thứ chuẩn bị trước khi làm thủ tục

Những thứ cần cho thủ tục như sau (NTT Đông Nhật Bản, NTT Tây Nhật Bản).

- Địa chỉ nơi chuyển đến
- ID khách hàng (hoặc số điện thoại) và tên người ký hợp đồng
- Phương thức thanh toán hiện tại
- Ngày mong muốn thi công (NTT Tây Nhật Bản còn cần cả ngày dự kiến chuyển nhà)
- Địa chỉ email (trường hợp đăng ký web của NTT Đông Nhật Bản)

Với số điện thoại, cách xử lý khác nhau giữa "tạm ngưng" giữ nguyên số cũ và "tạm dừng" cho phép đổi số (NTT Đông Nhật Bản). Nếu muốn giữ số dùng cho công việc, hãy xác nhận trước.

## Sắp xếp router và đi dây trước khi chuyển nhà

NTT Đông Nhật Bản hướng dẫn rằng nếu dùng nguyên trạng các máy tính và thiết bị mạng như trước khi chuyển nhà thì không cần cài đặt lại. Khi thay mới hay thêm số lượng, mỗi thiết bị đều cần thiết lập kết nối.

Với router tự mua, nếu kiểu máy xuất được cài đặt thì lưu tệp lại, và ghi các điểm thay đổi như SSID, mật khẩu, IP tĩnh. Dán nhãn từng cổng cho cáp, chụp ảnh đi dây. Thiết bị thuê của NTT có thể cần trả lại tùy nội dung hợp đồng. Xác nhận cách trả qua các mục "Hủy thuê thiết bị" và "Bộ kit trả thiết bị thuê" trên trang thủ tục.

## Việc cần làm sau khi thông tuyến

Sau thi công, đi dây lại từ trạng thái tắt nguồn của thiết bị đầu cuối đường truyền (ONU) và router, rồi bật nguồn lần lượt theo thứ tự. NTT Tây Nhật Bản hướng dẫn rằng việc thiết lập kết nối thiết bị do khách hàng tự thực hiện. Trước tiên xác nhận kiểm tra tốc độ và họp trực tuyến qua mạng có dây, sau đó bật Wi-Fi và nối từng thiết bị. Nếu thay thiết bị mới thì đăng ký lại từng cái một.

Đường truyền ở nhà cũ không hủy cho tới khi hoàn tất thông tuyến và xác nhận kết nối ở nhà mới. Nếu không kết nối được, phân loại theo thứ tự: đi dây, khởi động lại router, cài đặt phía PC. Việc chọn đường truyền hãy tham khảo thêm [các điểm cần xác nhận trước khi đăng ký đường quang](/sns-affiliate-loop/vi/2026/12/09/iteration-068-home-internet-line/), việc đổi nhà cung cấp tham khảo [thủ tục hành chính khi đổi đường quang](/sns-affiliate-loop/vi/2026/12/09/iteration-082-home-office-line-switch/), vị trí đặt tham khảo kiểm tra vị trí đặt router Wi-Fi.

## Tóm tắt

- Quyết định trước "chuyển dịch・mới + hủy・hủy" tùy có dùng ở nơi mới hay không
- Xác nhận vùng cung cấp và ngày thi công, lập kế hoạch với giả định mất vài tuần tới khi thông tuyến
- Chuẩn bị ID khách hàng, tên người ký hợp đồng, địa chỉ, phương thức thanh toán
- Ghi lại cài đặt và đi dây của router, xác nhận cả việc trả thiết bị thuê
- Không hủy đường truyền cũ cho tới khi hoàn tất thông tuyến và xác nhận kết nối

Đọc thêm: [Thủ tục chuyển nhà đường quang — từ cách chọn chuyển dịch và mới・hủy đến xác nhận thông tuyến](/sns-affiliate-loop/vi/2026/12/15/fiber-line-moving/); Thủ tục chuyển nhà của nhà cung cấp — tách bạch xác nhận thay đổi nhà cung cấp, chuyển đổi, chuyển địa chỉ.

## Tài liệu tham khảo

- NTT Đông Nhật Bản, "Thủ tục chuyển nhà Flets Hikari": [trang](https://flets.com/support/flets-hikari/iten/) (đã kiểm tra: 2026-12-15)
- NTT Đông Nhật Bản, "Trang thủ tục đơn giản": [trang](https://flets.com/navigation/tetsuzuki/) (đã kiểm tra: 2026-12-15)
- NTT Tây Nhật Bản, "Thủ tục chuyển nhà Flets Hikari": [trang](https://flets-w.com/user/move/) (đã kiểm tra: 2026-12-15)

---
layout: post
title: "Trình tự xác nhận khi chuột không được nhận diện — tách lần lượt kết nối, pairing, driver"
description: "Khi chuột không phản ứng hay không được nhận diện, sắp xếp trình tự xác nhận: cổng USB và cáp, pairing không dây, Device Manager, tách nguyên nhân ở máy khác, dựa trên thông tin hỗ trợ của Microsoft."
category: device
translation_key: mouse-not-detected
lang: vi
permalink: /vi/2026/12/15/mouse-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56021.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

Khi chuột không phản ứng, nguyên nhân không nhất thiết là bản thân chuột. Nhiều khi đang dừng ở đâu đó: cấp nguồn, cổng USB, hub, pin, pairing, driver. Ở đây, dựa trên thông tin hỗ trợ của Microsoft, sắp xếp trình tự xác nhận theo thứ tự ít tải.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Khi chuột không được nhận diện, xem theo thứ tự: kết nối và nguồn, pairing, driver, xác nhận ở máy khác">
<defs><marker id="arr-mouse-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Kết nối và nguồn</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Pairing</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Driver</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Xác nhận ở máy khác</text>
</svg>
<figcaption>Xác nhận từ trái sang, và khi tìm thấy nguyên nhân thì sửa chỗ đó.</figcaption>
</figure>

## Trước tiên phân loại triệu chứng

Dù nói gọn là "không được nhận diện", nơi xem sẽ khác nhau theo triệu chứng.

| Triệu chứng | Nơi nghi ngờ | Việc làm đầu tiên |
| --- | --- | --- |
| Đèn cũng không sáng | Cấp nguồn, cáp, pin | Cắm trực tiếp vào cổng khác, đổi pin |
| Đèn sáng nhưng không có con trỏ | Nhận diện, driver | Xem Device Manager |
| Chỉ chuột Bluetooth không kết nối | Pairing | Xóa một lần rồi thêm lại |
| Chạy ở máy khác | Phía PC | Xác nhận cổng và driver |

## Xác nhận kết nối và nguồn

Đầu tiên, xem có đến được điện không và có được bắt như thiết bị USB không. Hỗ trợ của Microsoft cũng hướng dẫn cách rút cáp USB, đợi một chút, và cắm lại sau khi driver được giải phóng.

- Đợi khoảng 10 giây rồi cắm lại
- Thử cổng USB khác (mặt trước, mặt sau, USB 2.0 và 3.0)
- Rời hub cắm trực tiếp, nếu dùng hub thì xác nhận cấp nguồn
- Xem vết xước cáp, cạn pin, thiếu sạc, công tắc nguồn mặt dưới, bẩn cảm biến

## Xác nhận kết nối không dây

Rút receiver 10 giây rồi cắm lại. Nếu có nút reset ở mặt dưới hay receiver thì nhấn. Bluetooth, xác nhận bật ở "Settings > Bluetooth & devices", và nếu không có trong danh sách thì chuyển phát hiện thiết bị sang "Advanced". Vẫn không được thì "Remove device" rồi thêm lại. Khi bản thân Bluetooth đáng ngờ, thực hiện troubleshooting và cập nhật driver adapter.

## Xem trạng thái bằng Device Manager

Khi không có con trỏ, nhấp chuột phải Start để mở Device Manager, và xem "Mice and other pointing devices", "Human Interface Devices", "Universal Serial Bus controllers". Ở mục có dấu cảnh báo, đọc mã trong "Device status".

- Mã 10: Không khởi động được → cập nhật driver
- Mã 28: Chưa cài driver → xóa rồi quét lại
- Mã 43: Báo vấn đề và dừng → cài lại
- Mã 22: Vô hiệu → bật

Driver cập nhật bằng "Update driver" hay Windows Update, và nếu không cải thiện thì uninstall rồi thực hiện "Scan for hardware changes". Nếu cùng triệu chứng ở tổng thể thiết bị USB, trước tiên xác nhận bài [khi thiết bị USB không được nhận diện](/sns-affiliate-loop/vi/2026/12/15/usb-device-not-recognized/).

## Tách nguyên nhân bằng máy khác, chuột khác

Thử cùng chuột ở máy khác. Nếu cũng không chạy ở đó thì bản thân chuột, nếu chạy thì phía PC. Ngược lại, thử chuột khác ở PC hiện tại, nếu chạy thì chuột ban đầu, nếu không chạy thì phán đoán phía PC. Nếu có con trỏ nhưng đứt quãng hay bay, ở "Settings > Bluetooth & devices > Mouse" xác nhận tốc độ pointer hay "Enhance pointer precision", và chi tiết xem bài [khi chuột đứt quãng](/sns-affiliate-loop/vi/2026/12/15/mouse-disconnects/). Nếu bàn phím cũng không phản ứng, cả bài khi bàn phím không được nhận diện cùng xem.

## Tóm tắt

- Trước hết xem cấp nguồn và kết nối USB, và thử theo thứ tự cổng, không qua hub, pin
- Không dây xem cắm lại receiver, reset, pairing lại
- Phán đoán driver hay vô hiệu hóa bằng mã của Device Manager
- So sánh bằng máy khác, chuột khác, và tách bản thân hay phía PC
- Trước khi hỏi, ghi lại triệu chứng, việc đã thử, mã lỗi

Các bài đọc kèm: [Trình tự xác nhận khi micro không được nhận diện — tách lần lượt thiết bị vào, quyền, ứng dụng, driver](/sns-affiliate-loop/vi/2026/12/15/microphone-not-detected/).

## Tài liệu tham khảo

- Microsoft Support, "Mouse and keyboard problems in Windows": [trang](https://support.microsoft.com/en-us/windows/hardware/input-devices/mouse-and-keyboard-problems-in-windows) (đã kiểm tra: 2026-12-15)
- Microsoft Support, "Change mouse settings": [trang](https://support.microsoft.com/en-us/windows/hardware/input-devices/change-mouse-settings) (đã kiểm tra: 2026-12-15)
- Microsoft Support, "Error codes in Device Manager in Windows": [trang](https://support.microsoft.com/en-us/windows/hardware/drivers/error-codes-in-device-manager-in-windows) (đã kiểm tra: 2026-12-15)
- Microsoft Support, "Fix Bluetooth problems in Windows": [trang](https://support.microsoft.com/en-us/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows) (đã kiểm tra: 2026-12-15)

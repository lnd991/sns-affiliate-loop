---
layout: post
title: "Trình tự xác nhận khi micro không được nhận diện — tách lần lượt thiết bị vào, quyền, ứng dụng, driver"
description: "Khi micro không được nhận diện, sắp xếp trình tự xác nhận: kết nối và thiết bị vào, quyền micro của Windows, quyền của ứng dụng và trình duyệt, tách nguyên nhân bằng driver và máy khác, dựa trên hỗ trợ chính thức của Microsoft và Google."
category: device
translation_key: microphone-not-detected
lang: vi
permalink: /vi/2026/12/15/microphone-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52005.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

Dù nói "micro không được nhận diện", nơi cần xem sẽ khác nhau giữa: không xuất hiện ngay cả trong danh sách, có trong danh sách nhưng đồng hồ không chạy, hay chỉ không dùng được ở một ứng dụng nhất định. Trước khi thay mới, nếu tách nguyên nhân theo thứ tự kết nối, quyền của Windows, ứng dụng, driver, sẽ tìm được chỗ sửa được. Ở đây sắp xếp theo hỗ trợ chính thức của Microsoft và Google.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Khi micro không được nhận diện, xác nhận theo thứ tự: kết nối và thiết bị vào, quyền của Windows, ứng dụng và trình duyệt, driver và máy khác">
<defs><marker id="arr-microphone-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Kết nối, thiết bị vào</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Quyền Windows</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Ứng dụng, trình duyệt</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Driver, máy khác</text>
</svg>
<figcaption>Xác nhận từ trái sang, và khi tìm thấy vấn đề thì sửa chỗ đó.</figcaption>
</figure>

## Chia triệu chứng thành 4 nhóm

Dùng bảng sau để phân loại trạng thái của mình.

| Triệu chứng | Nơi nghi ngờ | Việc xem đầu tiên |
| --- | --- | --- |
| Không có trong danh sách thiết bị vào | Kết nối, driver | Cổng, cáp, Device Manager |
| Có trong danh sách nhưng đồng hồ không chạy | Thiết bị vào mặc định, mute | Chọn thiết bị vào và âm lượng |
| Chỉ không dùng được ở một ứng dụng | Quyền của ứng dụng, trình duyệt | Cấu hình ứng dụng, quyền theo từng trang |
| Dùng được ở máy khác | Cấu hình phía PC | Quyền và driver của Windows |

## Xác nhận kết nối và thiết bị vào

Trước tiên, xem micro có kết nối đúng không. Nếu đang dùng USB hub, rời hub ra, và cắm trực tiếp vào cổng USB khác của thân máy. Với jack 3,5mm, theo hướng dẫn của Microsoft, màu hồng là đầu vào micro, màu xanh lá là đầu ra âm thanh. Với adapter chuyển đổi USB-C, cũng xác nhận có hỗ trợ âm thanh hay không. Micro Bluetooth thì xem lại pairing và kết nối.

Tiếp theo, xác nhận thiết bị vào của Windows. Trong "Settings"→"System"→"Sound"→"Input" chọn thiết bị, và xem giọng nói có phản ánh lên đồng hồ không qua Micro test. Cũng có khi chỉ việc micro khác đang được chọn là giải quyết. Việc tách nguyên nhân theo từng cách kết nối tham khảo cả phần [trình tự xác nhận khi headset không được nhận diện](/sns-affiliate-loop/vi/2026/12/15/headset-not-detected/).

## Xác nhận quyền micro của Windows

Khi không có trong danh sách, cũng nghi quyền của Windows. Microsoft hướng dẫn rằng khi micro không được phát hiện sau cập nhật, cần cấp quyền cho ứng dụng. Trong "Settings"→"Privacy & security"→"Microphone", xác nhận các mục sau có bật không.

- "Microphone access"
- "Let apps access your microphone"
- Toggle riêng của từng ứng dụng dùng

Ứng dụng desktop không xuất hiện trong danh sách, nên điều khiển bằng "Let desktop apps access your microphone". Nếu là micro gắn trong webcam, quyền "Camera" cùng nơi cũng có khi cần.

## Xác nhận quyền của ứng dụng và trình duyệt

Dù Windows đã cấp quyền, nếu ứng dụng không có quyền thì không dùng được. Trong cấu hình ứng dụng họp, xem thiết bị vào đã là micro mong muốn chưa, và có bị mute không. Cũng tắt mute ở công tắc của headset và mute phía dịch vụ.

Khi dùng dịch vụ họp qua trình duyệt, quyền theo từng trang cũng cần. Với Chrome, trong "Settings"→"Privacy and security"→"Site settings"→"Microphone", xác nhận quyền của trang đích và micro mặc định. Microsoft Edge cũng cần quyền theo từng trang ngoài quyền của Windows. Khi không phản ánh, khởi động lại trình duyệt hay PC. Cách suy nghĩ về thiết bị vào phía ứng dụng cũng được đề cập trong phần [khi micro của headset không được sử dụng](/sns-affiliate-loop/vi/2026/12/15/iteration-149-device-headset-mic-not-used/).

## Tách nguyên nhân bằng driver và máy khác

Đến đây mà không hết thì cài lại driver. Mở rộng "Sound, video and game controllers" trong Device Manager, nhấp chuột phải thiết bị âm thanh và chọn "Uninstall device". Tích "Delete the driver software for this device" rồi thực hiện, và khởi động lại PC. Nếu không được cài lại, thực hiện "Action"→"Scan for hardware changes", và cập nhật mới bằng "Update driver".

Vẫn không được thì thử micro đó ở máy khác. Nếu nhận diện ở máy khác thì lỗi phía PC, nếu không được ở máy nào thì lỗi phía micro. Trình bày trình tự đã thử và thông báo lỗi cho hỗ trợ của nhà sản xuất để tư vấn. Việc xác nhận trước khi thay mới tham khảo cả phần [kiểm tra trước khi lắp micro PC](/sns-affiliate-loop/vi/2026/12/11/pc-microphone-checklist/).

## Tóm tắt

- Phân nơi xem theo: không có trong danh sách vào, hay có mà đồng hồ không chạy
- Rời hub cắm trực tiếp, và xác nhận cổng micro màu hồng và thiết bị vào mặc định
- Xem cả quyền của Windows và quyền theo từng ứng dụng, từng trang
- Cài lại driver, và tách nguyên nhân bằng máy khác, micro khác

## Tài liệu tham khảo

- Microsoft Support, "Fix microphone problems": [trang](https://support.microsoft.com/en-us/windows/hardware/drivers/fix-microphone-problems) (đã kiểm tra: 2026-12-15)
- Microsoft Support, "Windows camera, microphone, and privacy": [trang](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (đã kiểm tra: 2026-12-15)
- Microsoft Support, "Fix sound or audio problems in Windows": [trang](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (đã kiểm tra: 2026-12-15)
- Google Chrome Help, "Use your camera and microphone in Chrome": [trang](https://support.google.com/chrome/answer/2693767) (đã kiểm tra: 2026-12-15)

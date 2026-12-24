---
layout: post
title: "Khi micro của tai nghe không được dùng — kiểm tra theo thứ tự từ thiết bị đầu vào"
description: "Khi micro của tai nghe không được dùng, tóm tắt trình tự phân loại theo thứ tự: thiết bị đầu vào của OS, cài đặt quyền riêng tư của micro, quyền của ứng dụng và trình duyệt, công tắc tắt tiếng và kết nối."
category: device
translation_key: iteration-149-device-headset-mic-not-used
date: 2026-12-15 00:00:00 +0900
lang: vi
permalink: /vi/2026/12/15/iteration-149-device-headset-mic-not-used/
image: /assets/img/post-51005.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

Dù đã đeo tai nghe nhưng giọng nói không đến được, nguyên nhân không nhất thiết là hỏng thiết bị. Thường rơi vào một trong các trường hợp: đang chọn micro khác, quyền chưa được phép, tắt tiếng còn sót lại. Hãy kiểm tra theo thứ tự ít gánh nặng hơn.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Khi micro không được dùng, kiểm tra theo thứ tự: thiết bị đầu vào, quyền của OS, quyền của ứng dụng, tắt tiếng và kết nối">
<defs><marker id="arr149" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Thiết bị đầu vào</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Quyền của OS</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Quyền của ứng dụng</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Tắt tiếng・kết nối</text>
</svg>
<figcaption>Kiểm tra theo thứ tự từ thượng nguồn thì dễ tìm thấy chỗ cần sửa hơn.</figcaption>
</figure>

## Xem lựa chọn thiết bị đầu vào

Đầu tiên, xem đang chọn gì làm micro. Trên Windows là "Cài đặt" → "Hệ thống" → "Âm thanh" → "Đầu vào". Có khi micro tích hợp trong màn hình hay webcam được chọn. Vì ứng dụng họp cũng có cài đặt micro riêng, nên chỉnh cả OS và ứng dụng về phía tai nghe. Trợ giúp của Google Meet cũng nêu việc chọn đúng micro là mục kiểm tra đầu tiên.

## Kiểm tra quyền micro của OS

Trên Windows, mở "Cài đặt" → "Quyền riêng tư và bảo mật" → "Micro", kiểm tra "Truy cập micro", "Cho phép ứng dụng truy cập micro" và công tắc riêng của từng ứng dụng dùng. Ứng dụng desktop không có trong danh sách được điều khiển bằng mục "Cho phép ứng dụng desktop truy cập micro". Khi đang dùng, biểu tượng micro xuất hiện trên thanh tác vụ. Trên Edge cũng cần quyền theo từng trang web.

## Kiểm tra quyền của trình duyệt và trang web

Trên Chrome, ở "Cài đặt" → "Quyền riêng tư và bảo mật" → "Cài đặt trang web" → "Micro", kiểm tra trạng thái cho phép và micro mặc định. Meet giải thích là cần được cho phép ở cả ba tầng: bản thân Meet, trình duyệt, OS. Khi không được áp dụng, hãy khởi động lại Chrome bằng `chrome://restart` rồi tham gia lại.

## Kiểm tra tắt tiếng và kết nối

Hủy tắt tiếng ở công tắc trên dây cáp và tắt tiếng phía dịch vụ họp. Với Bluetooth, xem nó có đang bật không, có kết nối đúng thiết bị âm thanh không. Đầu vào micro có dây thường là jack màu hồng. Việc đổi sang cổng USB khác, tháo hub ra cũng là cách phân loại hữu hiệu.

## Phân loại theo triệu chứng

| Triệu chứng | Chỗ nghi ngờ | Điều cần kiểm tra |
| --- | --- | --- |
| Đồng hồ đo không động | Thiết bị đầu vào | Chọn cùng thiết bị trong cả OS và ứng dụng |
| Dùng được trong ứng dụng khác | Quyền của trang web | Quyền của trình duyệt và Meet |
| Bỗng không dùng được | Tắt tiếng・kết nối | Công tắc, Bluetooth, khởi động lại |
| Không được với ứng dụng nào | Driver・thiết bị | Cổng khác, PC khác, nhà sản xuất |

Nếu không được đến đây, hãy kiểm tra thiết bị ghi âm có bị vô hiệu hóa không, driver đã mới nhất chưa, và cuối cùng tham vấn bộ phận hỗ trợ của nhà sản xuất.

## Tóm tắt

- Kiểm tra thiết bị đầu vào trong cả OS và ứng dụng họp
- Kiểm tra quyền của micro và quyền theo từng trang web của trình duyệt
- Hủy công tắc tắt tiếng, kết nối Bluetooth và tắt tiếng của ứng dụng
- Khi không được, thu hẹp chỗ nghi ngờ từ triệu chứng, cuối cùng hỏi nhà sản xuất

Về cách chọn tai nghe, hãy tham khảo bài [chọn tai nghe cho làm việc tại nhà](/sns-affiliate-loop/vi/2026/12/09/iteration-098-home-office-headset/); việc phân loại khó nghe rõ, tham khảo bài [kiểm tra âm thanh họp trực tuyến](/sns-affiliate-loop/vi/2026/12/11/iteration-144-web-meeting-audio-check/); việc kiểm tra phía PC, tham khảo bài [kiểm tra trước khi lắp micro cho PC](/sns-affiliate-loop/vi/2026/12/11/pc-microphone-checklist/).

Đọc thêm: [Khi máy quét không đọc được — kiểm tra theo thứ tự nguồn điện・kết nối・ứng dụng](/sns-affiliate-loop/vi/2026/12/15/scanner-wont-scan/); [Khi chuột bị gián đoạn・con trỏ nhảy — kiểm tra theo thứ tự từ kết nối và cài đặt](/sns-affiliate-loop/vi/2026/12/15/mouse-disconnects/); [Khi tai nghe chỉ nghe được một bên — kiểm tra từ cách cắm và cân bằng trái phải](/sns-affiliate-loop/vi/2026/12/15/headset-one-ear/); Khi cử chỉ trên touchpad không hoạt động — kiểm tra theo thứ tự từ bật・tắt cài đặt đến driver; [Khi đầu ra âm thanh tự chuyển — kiểm tra từ thiết bị mặc định và lựa chọn phía ứng dụng](/sns-affiliate-loop/vi/2026/12/15/audio-output-device-switch/); Khi PC khởi động chậm — kiểm tra theo thứ tự từ ứng dụng khởi động cùng hệ thống đến clean boot

## Tài liệu tham khảo

- Trợ giúp Google Meet, "Fix audio issues in Google Meet": [trang](https://support.google.com/meet/answer/10620276) (đã kiểm tra: 2026-12-15)
- Trợ giúp Google Chrome, "Use your camera and microphone in Chrome": [trang](https://support.google.com/chrome/answer/2693767) (đã kiểm tra: 2026-12-15)
- Hỗ trợ Microsoft, "Windows camera, microphone, and privacy": [trang](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (đã kiểm tra: 2026-12-15)
- Hỗ trợ Microsoft, "Fix sound or audio problems in Windows": [trang](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (đã kiểm tra: 2026-12-15)

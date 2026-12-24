---
layout: post
title: "Cách lưu lại bản ghi khi màn hình xanh xuất hiện"
description: "Khi màn hình xanh (lỗi mã dừng) xuất hiện, tóm tắt trình tự lưu thông tin trên màn hình・nhật ký sự kiện・tệp dump để dùng cho việc phân loại nguyên nhân."
category: device
translation_key: iteration-151-device-bsod-record
date: 2026-12-15 00:00:00 +0900
lang: vi
permalink: /vi/2026/12/15/iteration-151-device-bsod-record/
image: /assets/img/post-51007.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

Màn hình xanh là màn hình "bug check (lỗi mã dừng)" mà Windows dừng xử lý khi quyết định không thể tiếp tục hoạt động an toàn. Phần lớn có thể quay lại thao tác thường bằng khởi động lại, nhưng nếu lặp lại cùng một mã dừng thì bản ghi để thu hẹp nguyên nhân có ích. Ở đây tóm tắt thông tin muốn lưu ngay sau khi màn hình xuất hiện, cùng nơi lưu trữ và cách dùng của nó.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Khi màn hình xanh xuất hiện, chụp màn hình, ghi lại mã dừng, lưu dump và log rồi tiến tới tìm kiếm hay tham vấn">
<defs><marker id="arr151" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Chụp màn hình</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Mã dừng</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Dump và log</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Tìm kiếm・tham vấn</text>
</svg>
<figcaption>Trước khi khởi động lại, chụp màn hình, ghi lại mã dừng, lưu dump và log rồi tiến tới tìm kiếm hay tham vấn.</figcaption>
</figure>

## Trước hết ghi lại thông tin trên màn hình

Màn hình mã dừng có thể hiển thị ở phần dưới mã dừng như `PAGE_FAULT_IN_NONPAGED_AREA` hay `MEMORY_MANAGEMENT` cùng tên module đang chạy. Chỉ cần chụp màn hình bằng điện thoại thông minh cũng đủ. Đồng thời ghi lại ngày giờ phát sinh và thao tác ngay trước đó thì dùng được cho việc phân loại sau này.

- Mã dừng (tên mã bằng chữ cái và số dạng `0x...`)
- Tên module nếu được hiển thị (như `~.sys`)
- Ngày giờ phát sinh và thao tác làm ngay trước đó (cập nhật, rút・cắm thiết bị, cài đặt phần mềm)
- Sau khởi động lại, triệu chứng đó có tiếp tục hay đã trở lại bình thường ngay

Microsoft giải thích rằng từ Windows 11 24H2 trở đi, màn hình lúc dừng trở thành màu đen, màu sắc và cách hiển thị khác nhau theo phiên bản. Dù vẻ ngoài khác nhau thì cách xử lý với tư cách mã dừng là như nhau.

## Chặn khởi động lại tự động và để lại dump

Nếu PC khởi động lại ngay sau khi dừng thì sẽ không có thời gian xem màn hình. Đầu tiên mở "Cài đặt hệ thống nâng cao", tiến theo **Thuộc tính hệ thống → Nâng cao → Khởi động và khôi phục → Cài đặt**, đặt **Ghi thông tin gỡ lỗi** thành **Kết xuất bộ nhớ tự động**. Theo trình tự của Microsoft, sau khi đặt thì khởi động lại để áp dụng.

Nơi lưu tệp dump quyết định theo loại.

| Loại dump | Nơi lưu |
| --- | --- |
| Kết xuất bộ nhớ nhỏ (256KB) | `%SystemRoot%\Minidump` |
| Kết xuất bộ nhớ kernel | `%SystemRoot%\MEMORY.DMP` |
| Kết xuất bộ nhớ đầy đủ | `%SystemRoot%\MEMORY.DMP` |
| Kết xuất bộ nhớ tự động | `%SystemRoot%\MEMORY.DMP` |

Dump là vật liệu điều tra nguyên nhân nhưng chiếm dung lượng. Nếu dung lượng đĩa trống ít thì yên tâm hơn khi đã hoàn tất việc dọn dẹp như trong bài về dung lượng trống của PC trước.

## Xác nhận ngày giờ phát sinh bằng nhật ký sự kiện

Sau khi khởi động lại, mở "Nhật ký Windows → Hệ thống" trong Trình xem sự kiện (Event Viewer), kiểm tra các lỗi nghiêm trọng xuất hiện quanh ngày giờ dừng. Microsoft cũng nêu việc kiểm tra mã dừng trên nhật ký sự kiện là bước đầu của xử lý sự cố. Dù lỡ chụp màn hình, có thể từ đây tìm được manh mối về mã dừng.

## Thứ tự phân loại khi tái phát

Khi bản ghi đã đủ, phân loại theo các bước cơ bản Microsoft nêu.

1. Nếu có phần cứng vừa thêm ngay trước đó, tháo ra và khởi động lại
2. Nếu không khởi động được, hãy khởi động bằng chế độ Safe Mode
3. Trong Trình quản lý thiết bị (Device Manager) kiểm tra thiết bị có dấu "!" và cập nhật driver
4. Bảo đảm dung lượng trống của đĩa (Microsoft nêu 10–15% là mức tham khảo)
5. Áp dụng Windows Update
6. Nếu không cải thiện, dùng tùy chọn khôi phục như Khôi phục hệ thống

Theo phân tích của Microsoft, nguyên nhân lỗi dừng là driver của bên thứ ba khoảng 70%, phần cứng khoảng 10%, mã của Microsoft khoảng 5%, còn lại khoảng 15% là phần hư hỏng bộ nhớ không thể phân tích được. Tức là không nhất thiết xác định được nguyên nhân từ bản ghi. Việc kiểm tra cập nhật cũng tham khảo được bài [bảo trì PC làm việc tại nhà](/sns-affiliate-loop/vi/2026/12/09/iteration-079-home-office-pc-maintenance/).

## Mẫu bản ghi nhớ

Nếu gộp các mục sau vào bản ghi nhớ, việc tìm kiếm và tham vấn bộ phận hỗ trợ sẽ suôn sẻ.

- Ngày giờ phát sinh và phần mềm đang dùng lúc đó
- Mã dừng và tên module (nếu có ảnh màn hình thì đính kèm)
- Thao tác ngay trước đó (cập nhật, kết nối thiết bị ngoại vi, thay đổi cài đặt)
- Tên và nơi lưu tệp dump
- Xử lý đã thử và triệu chứng sau đó

Nếu cách tắt nguồn hay cách khởi động lại bất thường, hãy đồng thời kiểm tra nguồn điện và dây nối. [Bài về nguồn điện và dây nối làm việc tại nhà](/sns-affiliate-loop/vi/2026/12/09/iteration-083-home-office-power/) có tóm tắt các mục kiểm tra. Ngoài ra, để bảo vệ dữ liệu làm việc, an toàn hơn khi chuyển dữ liệu theo trình tự trong bài [sao lưu trong lúc triệu chứng đang ổn định](/sns-affiliate-loop/vi/2026/12/09/iteration-081-home-office-backup/).

## Tóm tắt

- Màn hình mã dừng: chụp cùng ngày giờ・thao tác ngay trước đó và ghi lại
- Chặn khởi động lại tự động, để lại dump `MEMORY.DMP` hay `Minidump`
- Chuẩn bị đủ nhật ký sự kiện và bản ghi nhớ, rồi phân loại theo thứ tự driver・phần cứng・dung lượng trống

## Tài liệu tham khảo

- Hỗ trợ Microsoft, "Troubleshooting Windows unexpected restarts and stop code errors": [trang](https://support.microsoft.com/windows/resolving-blue-screen-errors-in-windows-60b01860-58f2-be66-7516-5c45a66ae3c6) (đã kiểm tra: 2026-12-15)
- Microsoft Learn, "Stop code error or bug check troubleshooting - Windows Client": [trang](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/stop-code-error-troubleshooting) (đã kiểm tra: 2026-12-15)
- Microsoft Learn, "Bug Check Code Reference - Windows drivers": [trang](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/bug-check-code-reference2) (đã kiểm tra: 2026-12-15)

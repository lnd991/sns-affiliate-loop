---
layout: post
title: "Kiểm tra xem router có bị lỗi hay không — phân loại lần lượt đường truyền, router, thiết bị"
description: "Khi không kết nối được Internet, sắp xếp thủ tục xác nhận phân loại lần lượt: lỗi của nhà cung cấp đường truyền, trục trặc router, vấn đề phía thiết bị."
category: network
translation_key: router-outage-check
lang: vi
permalink: /vi/2026/12/15/router-outage-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52076.svgaffiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BITNH+2LH2R6+5XO8+5ZEMQ"
affiliate_advertiser: "即モバ"

---

Khi Internet bỗng không kết nối được, bạn muốn nghi ngờ router đầu tiên. Tuy nhiên, nếu là lỗi của nhà cung cấp đường truyền thì khởi động lại hay thay router cũng vô ích. Ngược lại, nếu nguyên nhân là router thì chờ thông tin lỗi cũng không hồi phục được. Trước tiên, hãy chia ra xác nhận "lỗi ở đường truyền hay ở thiết bị".

Phiên bản tiếng Việt này không chứa các liên kết tiếp thị liên kết từ phiên bản tiếng Nhật.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Khi kiểm tra lỗi router, tiến hành theo thứ tự: ghi lại hiện tượng, đèn báo và màn hình quản trị, thông tin lỗi phía đường truyền, so sánh khi kết nối trực tiếp, khởi động lại và tư vấn">
<defs><marker id="arr-router-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Ghi lại hiện tượng</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Đèn báo・màn hình</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Thông tin lỗi đường truyền</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. So sánh kết nối trực tiếp</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Khởi động lại・tư vấn</text>
</svg>
<figcaption>Loại bỏ trước khả năng phía đường truyền rồi mới nghi ngờ router và thiết bị thì giảm được vòng vo.</figcaption>
</figure>

## Trước tiên ghi lại hiện tượng trong một câu

Trước khi phân loại, ghi lại "từ khi nào, trên thiết bị nào, không làm được việc gì". Nơi nghi ngờ thay đổi tùy vào: không mở được trang web, chỉ riêng ứng dụng cụ thể, hay Wi-Fi vẫn kết nối. Nếu trên thiết bị khác cũng như vậy thì phạm vi ảnh hưởng rộng; nếu chỉ một máy thì khả năng cao là phía thiết bị. Cả thời điểm cũng ghi lại.

## Xem trạng thái qua đèn báo và màn hình quản trị

Đèn báo trên thân máy thường chia thành nguồn, phía đường truyền, LAN, Wi-Fi v.v. Vì ý nghĩa màu sắc và sáng・nhấp nháy khác nhau theo kiểu máy, đừng kết luận hỏng chỉ qua nhìn bề ngoài mà hãy đối chiếu với hướng dẫn sử dụng. Trên màn hình quản trị, xác nhận trạng thái kết nối phía đường truyền, tình trạng nhận địa chỉ IP, phiên bản firmware. Cách đọc được trình bày chi tiết trong bài xác nhận ý nghĩa đèn báo của router.

## Xem thông tin lỗi của nhà cung cấp đường truyền và provider

NTT Đông Nhật Bản công bố thông báo về sự cố, lỗi, thiên tai của dịch vụ truyền thông trên trang chính thức. Hãy xác nhận thông tin lỗi của nhà cung cấp đường truyền và provider nơi ký hợp đồng trong cùng khung giờ. Nếu là lỗi cả khu vực hay đang bảo trì thì đụng vào router cũng không giải quyết được. Cùng xem cả ảnh hưởng của mất điện và thi công.

| Hiện tượng | Nơi nghi ngờ trước | Cách xác nhận |
| --- | --- | --- |
| Không kết nối được trên mọi thiết bị | Đường truyền・router | Thông tin lỗi, đèn báo, khởi động lại |
| Chỉ một máy không kết nối được | Phía thiết bị | Thử trên thiết bị khác, cài đặt Wi-Fi của thiết bị |
| Thấy Wi-Fi nhưng không truyền được | Router〜đường truyền | Trạng thái kết nối trên màn hình quản trị |
| Chỉ tốc độ không đạt | Đường truyền・sóng・thiết bị | So sánh với kết nối trực tiếp, thống nhất điều kiện đo |

## So sánh với kết nối trực tiếp để thu hẹp vị trí

Nếu có thể, hãy nối PC trực tiếp vào thiết bị đầu cuối đường truyền (ONU, modem) thay vì qua router, rồi so sánh việc mở cùng trang web với lúc qua router. TP-Link cũng hướng dẫn cách so sánh tải xuống trong cùng điều kiện giữa trường hợp có và không đi qua router. Nếu kết nối trực tiếp thì cải thiện thì lỗi ở phía router; nếu vẫn không được thì còn lại đường truyền hay phía PC. Với kết nối không dây, hãy xem thêm sự khác biệt so với mạng có dây. Về tốc độ, phần cần xác nhận khi tốc độ router không ra cũng hữu ích.

## Kiểm tra từng cái một việc khởi động lại và đi dây

Khởi động lại về cơ bản là: tắt nguồn thiết bị đầu cuối đường truyền và router, chờ một chút rồi bật lại theo thứ tự thiết bị đầu cuối đường truyền, router. Với cáp, đừng nhầm chỗ cắm giữa phía đường truyền và phía LAN. TP-Link cũng hướng dẫn rằng tốc độ có thể thay đổi sau khi khởi động lại. Đừng lặp lại nhiều lần, mỗi lần xác nhận kết quả một lần. Nếu sau khởi động lại không nhận được địa chỉ IP, có thể DHCP không có phản hồi. DHCP là cơ chế cho thuê địa chỉ trong một thời gian nhất định; nếu không có phản hồi, thiết bị có thể tiếp tục dùng địa chỉ cũ cho tới khi hết hạn (RFC 2131).

## Nơi liên hệ khi vẫn không hết lỗi

Nếu không có lỗi phía đường truyền, kết nối trực tiếp cũng không cải thiện, và nhiều thiết bị có cùng hiện tượng thì liên hệ provider hoặc nhà cung cấp đường truyền. Nếu kết nối trực tiếp dùng được nhưng chỉ qua router là trục trặc thì liên hệ hỗ trợ của nhà sản xuất là phù hợp. Trước khi liên hệ, nếu tổng hợp sẵn số kiểu máy, phiên bản firmware, thời điểm phát sinh, trạng thái đèn báo, thủ tục đã thử thì phần trình bày sẽ gọn. Khi ngắt kết nối hay khởi động lại xảy ra liên tục, hãy xác nhận cả bài [Thủ tục phân loại khi Wi-Fi liên tục kết nối lại](/sns-affiliate-loop/vi/2026/12/15/router-reconnects/).

## Tóm tắt

- Trước tiên chia xem lỗi ở "đường truyền, router hay thiết bị", ghi lại hiện tượng và thời điểm
- Đèn báo có ý nghĩa khác nhau theo kiểu máy nên xác nhận qua hướng dẫn sử dụng và màn hình quản trị
- Xem thông tin lỗi của nhà cung cấp rồi thu hẹp vị trí nguyên nhân bằng so sánh kết nối trực tiếp
- Khởi động lại thì xác nhận kết quả từng lần; nếu không hết thì kèm số kiểu máy và diễn biến để liên hệ

Đọc thêm: Kiểm tra xem LAN có dây có bị lỗi hay không — phân loại lần lượt cáp, cổng, đường truyền; Kiểm tra xem đường quang có bị lỗi hay không — phân loại bằng đèn báo ONU và thông tin thi công, hỏng hóc; Kiểm tra xem VPN có bị lỗi hay không — thứ tự phân loại và các mục cần ghi lại; Kiểm tra xem bộ khuếch đại Wi-Fi có bị lỗi hay không — phân loại lần lượt router chính, bộ khuếch đại, đường truyền; Kiểm tra xem ONU có bị lỗi hay không — kiểm tra lần lượt nguồn, đèn báo, cáp; Kiểm tra xem thiết bị mesh Wi-Fi có bị lỗi hay không — thủ tục tách bạch máy con offline và ngừng đường truyền.

## Tài liệu tham khảo

- NTT Đông Nhật Bản, "Về sự cố, lỗi, thiên tai": [trang](https://www.ntt-east.co.jp/info/trouble.html) (đã kiểm tra: 2026-12-15)
- TP-Link, "Về tốc độ của router": [trang](https://www.tp-link.com/jp/support/faq/690/) (đã kiểm tra: 2026-12-15)
- RFC 2131, "Dynamic Host Configuration Protocol": [trang](https://www.rfc-editor.org/rfc/rfc2131) (đã kiểm tra: 2026-12-15)

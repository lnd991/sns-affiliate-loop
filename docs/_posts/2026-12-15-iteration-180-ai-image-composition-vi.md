---
layout: post
title: "Mẹo chỉ định bố cục khi tạo ảnh AI — diễn thành lời vai chính・vị trí・tỷ lệ"
description: "Khi tạo ảnh AI mà bố cục không như ý muốn, tóm tắt cách nghĩ chỉ định lần lượt: kích thước vai chính, vị trí, tỷ lệ khung hình, góc nhìn, các thành phần muốn giữ."
category: ai
translation_key: iteration-180-ai-image-composition
date: 2026-12-15 00:00:00 +0900
lang: vi
permalink: /vi/2026/12/15/iteration-180-ai-image-composition/
image: /assets/img/post-51036.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20composition&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

Khi tạo ảnh AI mà cảm thấy "vai chính không ở chỗ nghĩ tới" hay "bị chôn trong nền", nguyên nhân không nhất thiết chỉ là giới hạn của mô hình. Điều các tài liệu chính thức khuyên chung là viết bố cục chia thành thông tin cụ thể như vai chính・vị trí・tỷ lệ・góc nhìn, thay vì lời diễn tả không khí. Dành cho người dùng ảnh trong công việc hay làm tài liệu, ở đây sắp xếp thứ tự chỉ định.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Chỉ định bố cục tiến theo thứ tự: mục đích và tỷ lệ, vai chính và vị trí, góc nhìn và ánh sáng, sửa đổi">
<defs><marker id="arr180" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="85" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Mục đích và tỷ lệ</text>
<path d="M165 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="215" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="290" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Vai chính và vị trí</text>
<path d="M370 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="420" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="495" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Góc nhìn và ánh sáng</text>
<path d="M575 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="625" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="700" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Sửa từng một</text>
</svg>
<figcaption>Quyết định tỷ lệ rồi viết vai chính và vị trí, cuối cùng chỉnh góc nhìn, sửa bằng một thay đổi mỗi lần.</figcaption>
</figure>

## Viết bố cục chia thành "vai chính・vị trí・tỷ lệ"

Hướng dẫn prompt tạo ảnh của OpenAI khuyên trước hết quyết định ảnh cần, rồi mô tả đối tượng, bố cục, phong cách, ràng buộc. Yêu cầu phức tạp sẽ dễ đọc hơn khi đặt tiêu đề như "cảnh・đối tượng・chi tiết・ràng buộc".

| Thành phần | Viết cụ thể điều gì | Ví dụ |
| --- | --- | --- |
| Vai chính | Cái gì, với kích thước khoảng bao nhiêu trên màn hình | Laptop ở giữa bàn, khoảng 1/3 màn hình |
| Vị trí | Đặt cái gì ở đâu | Người lệch phải, cửa sổ góc trái phía sâu |
| Tỷ lệ | Tỷ lệ khung của đầu ra | Ngang 16:9 |
| Góc nhìn | Chiều cao・khoảng cách・ống kính | Độ cao tầm mắt, cận tương đương 50mm |
| Ràng buộc | Thứ không muốn đưa vào | Không có chữ hay logo thừa |

## Quyết định tỷ lệ khung hình trước

Trước khi nghĩ bố cục, quyết định tỷ lệ khung của đầu ra. Hướng dẫn Imagen của Google Cloud giải thích 5 loại: vuông (1:1, mặc định), 4:3, 3:4, 16:9, 9:16. Midjourney chỉ định bằng `--ar`, API của OpenAI bằng `size` (1024x1024, 1536x1024, 1024x1536 v.v.). Kích thước tùy chọn là bội số của 16 cho cả chiều dọc và ngang, tỷ lệ từ 1:3 đến 3:1.

Nếu tỷ lệ thay đổi, phạm vi chứa cũng thay đổi. Muốn dọc mà ép bố cục ngang vào thì thành phần bị cắt ở mép, vai chính bị nhỏ đi. Nơi chỉ định khác nhau theo từng công cụ, nên kiểm tra trước.

## Từ ngữ máy quay dùng làm manh mối về "cách hiện ra"

Những từ như "nhìn từ trên xuống", "góc thấp", "ống kính macro" giúp truyền bố cục. Hướng dẫn Imagen sắp thành các mục: độ gần của máy (cận・viễn), vị trí (nhìn từ trên・từ dưới), ống kính (35mm, 50mm, mắt cá, góc rộng, macro), ánh sáng.

Tuy nhiên, hướng dẫn của OpenAI coi thông số máy quay là "manh mối về cách hiện ra" và không bảo đảm mô phỏng vật lý chính xác. Ý thức cận hay viễn, vị trí cao hay thấp sẽ dễ xử lý hơn so với con số.

## Chỉ định đến cả hướng・ánh nhìn・tay chân của vai chính

Khi đặt người hay vật, viết không chỉ vị trí mà cả quan hệ kích thước, ánh nhìn, cách tương tác với vật. Ví dụ trong hướng dẫn của OpenAI như "chụp toàn thân, đến cả chân", "đang nhìn xuống quyển sách mở", "nắm tay lái một cách tự nhiên", cụ thể hóa dáng và động tác.

Chỉ "cà phê trên bàn" thì không quyết định được kích thước lẫn hướng của cốc. Chỉ cần cộng thêm "cốc trắng trên bàn phía trước, quai bên phải, quyển sổ mở phía sâu" là giảm được sự mơ hồ về vị trí.

## Khi sửa, một lần một thứ, cũng viết thứ cần giữ

Kết quả tạo ra không cố quyết trong một lần, mà dùng ảnh trước làm đầu vào để lặp lại sửa đổi. Hướng dẫn của OpenAI khuyên chỉ yêu cầu một thay đổi mỗi lần, viết lại chi tiết muốn giữ mỗi lần. Liệt kê các thành phần giữ như gương mặt người, vị trí, ánh sáng, làm rõ "chỉ thay đổi X".

Với thành phần muốn tránh, mẹo là viết thẳng thứ không muốn thấy thay vì mệnh lệnh phủ định. Hướng dẫn Imagen khuyên mô tả thẳng như "tường, khung tranh", giải thích tránh kiểu mệnh lệnh như "không có tường", "đừng chụp tường".

## Xem lại khi vẫn vỡ bố cục

Hướng dẫn của OpenAI nêu giới hạn của mô hình: bố cục nhạy cảm với bố trí thì khó đặt chính xác thành phần, còn nâng vị trí chữ và tính đọc được vẫn là điểm yếu. Xem lại theo thứ tự sau sẽ dễ phân loại hơn.

- Tỷ lệ và bố cục có mâu thuẫn không (có nhồi cảnh ngang vào tỷ lệ dọc không)
- Có tham lam quá nhiều thành phần không (có đưa vai chính, vai phụ, nền, chữ vào một lần không)
- Lời chỉ vị trí có mơ hồ không (đổi "lệch phải" thành "1/3 phải của màn hình")
- Chữ hay logo có thể chồng sau khi tạo bằng chỉnh sửa không

Kiến thức cơ bản của prompt thường ngày là [bài sáu điều kiểm tra trước khi viết prompt cho AI](/sns-affiliate-loop/vi/2026/12/12/ai-prompt-basics-checklist/). Các mục kiểm tra tạo ảnh trong công việc là checklist dùng tạo ảnh AI trong công việc, còn mặt quyền và an toàn cũng tham khảo [checklist an toàn trước khi tạo ảnh bằng AI](/sns-affiliate-loop/vi/2026/12/12/ai-image-generation-safety-checklist/).

## Tóm tắt

- Viết bố cục chia thành vai chính, vị trí, tỷ lệ, góc nhìn, ràng buộc
- Quyết định tỷ lệ khung hình trước, làm bố cục không mâu thuẫn với phạm vi chứa
- Khi sửa, một thay đổi mỗi lần, nêu rõ thành phần muốn giữ

## Tài liệu tham khảo

- OpenAI, "Image prompting": [trang](https://developers.openai.com/api/docs/guides/image-prompting) (đã kiểm tra: 2026-12-15)
- Google Cloud, "Imagen prompt guide": [trang](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (đã kiểm tra: 2026-12-15)
- Midjourney, "Parameter List": [trang](https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameters) (đã kiểm tra: 2026-12-15)
- OpenAI, "Image generation": [trang](https://platform.openai.com/docs/guides/image-generation) (đã kiểm tra: 2026-12-15)

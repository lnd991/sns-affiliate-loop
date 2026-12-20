---
layout: post
title: "Tekrarlayıcının yerini belirlemek — ana cihazla mesafe, yükseklik ve engelleri sırayla kontrol etmek"
description: "Tekrarlayıcının yerini belirlerken ana cihazla mesafeyi, yükseklik ve yönü, engelleri ve değişiklik sonrası karşılaştırma yöntemini, üretici açıklamalarına dayanarak sırayla düzenliyoruz."
category: network
translation_key: repeater-placement
lang: tr
permalink: /tr/2026/12/15/repeater-placement/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52256.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E4%B8%AD%E7%B6%99%E6%A9%9F&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Tekrarlayıcı (repeater), ana cihazın sinyalini yeniden gönderen bir cihazdır. Yeri yanlışsa etkisi görülmez. Üretici açıklamalarına dayanarak belirleme sırasını düzenliyoruz.

<figure class="article-figure">
<svg viewBox="0 0 800 190" width="100%" role="img" aria-label="Tekrarlayıcı, ana cihaz ile kullanılacak oda arasında, ana cihazın sinyalinin ulaştığı aralığa yerleştirilir">
<defs><marker id="arr-repeater-placement" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<ellipse cx="120" cy="85" rx="230" ry="60" fill="none" stroke="#6366f1" stroke-width="1.5" stroke-dasharray="6 6"/>
<text x="120" y="14" text-anchor="middle" fill="#6366f1" font-size="13">Ana cihazın sinyalinin ulaştığı aralık</text>
<rect x="35" y="57" width="140" height="56" rx="10" fill="#312e81"/>
<text x="105" y="91" text-anchor="middle" fill="#ffffff" font-size="16">Ana cihaz</text>
<rect x="330" y="57" width="140" height="56" rx="10" fill="#312e81"/>
<text x="400" y="91" text-anchor="middle" fill="#ffffff" font-size="16">Tekrarlayıcı</text>
<rect x="625" y="57" width="140" height="56" rx="10" fill="#312e81"/>
<text x="695" y="91" text-anchor="middle" fill="#ffffff" font-size="16">Kullanılacak oda</text>
<path d="M180 85H320" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-placement)"/>
<path d="M475 85H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-placement)"/>
<text x="250" y="168" text-anchor="middle" fill="#4b5563" font-size="13">Ana cihaz ile kullanılacak odanın ortası</text>
<text x="545" y="168" text-anchor="middle" fill="#4b5563" font-size="13">Çok yakın ya da çok uzaksa etki azalır</text>
</svg>
<figcaption>Tekrarlayıcı, ana cihazın sinyalinin ulaştığı aralık içinde, ana cihaz ile kullanılacak odanın orta noktasına yerleştirilir.</figcaption>
</figure>

## Tekrarlayıcı «ana cihaz ile kullanılacak odanın arasına» konur

TP-Link, tekrarlayıcının yönlendirici ile kullanılan uç cihazın orta noktasına konulmasının iyi olduğunu açıklar. Ancak ana cihazın sinyalinin ulaştığı aralık içinde olmak gerekir. Ana cihazın hemen yanında anlamı azdır, ulaşılmayan odanın dibinde bağlanmaz. Önce kullanmak istediğiniz odayı ve ana cihazı belirleyin, arasını arayın. Aday yerlerde telefon gibi bir cihazı ana cihazın SSID'sine bağlayıp web sayfasının açılıp açılmadığını da kontrol edin. Açılıyorsa ana cihazın kapsamındadır. TP-Link, engelin az olduğu ve ana cihaz sinyalinin iyi olduğu durumda ölçü olarak, dış antenli tekrarlayıcı için yaklaşık 12 m, dahili anten için yaklaşık 10 m uzaklık verir. Sayıları ölçü olarak kullanın, gerçek bağlanma biçimiyle karar verin. Ulaşılmayan yerlerin ayrıştırması, [Wi-Fi'in ulaşmadığı yer oluştuğunda alınacak önlemler](/sns-affiliate-loop/tr/2026/12/15/wifi-dead-zone/) yazısında ele alınıyor.

## Yükseklik ve yönü eşitleyin

Buffalo, Wi-Fi sinyalinin yönlendiriciyi merkez alarak küresel yayıldığını, bu yüzden evin ortasına konulmasının iyi olduğunu açıklar. Tekrarlayıcı da zemin ve köşeden kaçınıp görüş hattının kolay alındığı yüksekliğe konur. TP-Link, ana cihazla aynı yükseklikteki bir rafa koymayı, anteni dik kaldırmayı ve ön yüzü ana cihaza çevirmeyi sıralar. Raf metal olmasın. Sinyal görüş hattı iyi olduğundan ulaşması kolaydır; bu yüzden mobilya arkasını ve televizyonun arkasını da kaçının.

## Sinyali yutan ve yansıtan şeylerden kaçının

TP-Link, aynalardan, büyük metalden, duvardan ve dolaptan kaçınıp mikrodalga fırın, kablosuz telefon, buzdolabı gibi cihazlardan uzak durmanızı önerir. Akvaryumun yanından da kaçının. Mikrodalga fırın yalnızca çalışırken girişim yapabilir; belirti saate göre değişiyorsa yakındaki cihazları kuşkulanın. Engellerden kaçınamıyorsanız, tekrarlayıcıyı AP moduna alıp LAN kablosuyla bağlamak da bir yoldur (TP-Link).

## Yeri değiştirdikten sonra aynı koşulda karşılaştırın

Birden çok koşulu aynı anda değiştirirseniz neyin işe yaradığı bilinmez. Yeri, yüksekliği ve yönü birer birer değiştirip aynı uç cihaz, aynı yer ve aynı saat diliminde karşılaştırın. Değişiklik öncesi ve sonrası yeri ve sayıları not ederseniz geri dönerken de zorlanmazsınız. Uzatma kablosu (power strip) kullanmak ayarı kolaylaştırır (TP-Link). Ana cihaz ile tekrarlayıcının SSID'lerini ayırırsanız hangisine bağlı olduğunuzu kontrol etmek kolaylaşır (TP-Link). Ayarların gözden geçirilmesi için [tekrarlayıcının ayarını gözden geçirmek](/sns-affiliate-loop/tr/2026/12/15/repeater-settings-review/) yazısına da bakın.

## Buna rağmen düzelmediğinde

- Tekrarlayıcının yanında bile yavaş: Ana cihazdan uzak, engel var
- Kullanılacak odada düzelmiyor: Tekrarlayıcı çok uzak, yön yanlış
- Arada kopuyor: Mikrodalga fırın gibi girişim, alçak konum

Kapsam genişlemiyorsa cihaz kombinasyonunu da gözden geçirin. TP-Link, uç cihazların yakın erişim noktasına otomatik geçeceğinin garanti olmadığını, gerekiyorsa mesh destekli cihazlara değişimin gerektiğini açıklar. Mesh'e geçecekseniz [mesh Wi-Fi kurulum öncesi kontrolü](/sns-affiliate-loop/tr/2026/12/11/mesh-wifi-checklist/) ile cihaz sayısını ve yerleri doğrulayın.

## Özet

- Ana cihaz ile kullanılacak odanın arasına, ana cihazın sinyalinin ulaştığı aralık içinde yerleştirin
- Zemin ve köşeden kaçının, ana cihazla aynı yükseklikte ön yüzü ona çevirin
- Metal, su ve mikrodalga fırından kaçının, koşulları birer birer değiştirip karşılaştırın

## Kaynaklar

- TP-Link «Tekrarlayıcının en uygun yerleşim yerinin bulunması»: [sayfa](https://www.tp-link.com/jp/support/faq/3103/) (kontrol edildi: 2026-12-15)
- TP-Link «Tekrarlayıcıyı yerleştirdiğiniz hâlde kapsam beklendiği gibi genişlemiyorsa»: [sayfa](https://www.tp-link.com/jp/support/faq/3052/) (kontrol edildi: 2026-12-15)
- Buffalo «Wi-Fi sinyalinin yayılma biçimi»: [sayfa](https://www.buffalo.jp/topics/select/detail/wifi-radiowave.html) (kontrol edildi: 2026-12-15)

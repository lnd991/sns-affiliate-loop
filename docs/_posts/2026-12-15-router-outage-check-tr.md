---
layout: post
title: "Yönlendiricinin arıza olup olmadığını anlamak — hat, yönlendirici ve uç cihaz sırayla ayrılır"
description: "İnternete bağlanamadığınızda hat sağlayıcının kesintisi, yönlendiricinin bozukluğu ve uç cihaz tarafının sorununu sırayla ayrıştıran kontrol adımlarını düzenliyoruz."
category: network
translation_key: router-outage-check
lang: tr
permalink: /tr/2026/12/15/router-outage-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52076.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

İnternet birden bağlanmaz olunca ilk kuşkulanan yönlendirici olur. Ancak arıza hat sağlayıcıdaysa yönlendiriciyi yeniden başlatmak ya da değiştirmek bir şey değiştirmez. Tersine neden yönlendiriciyse, arıza bilgisini beklemek de düzeltmez. Önce «hat tarafı mı, uç cihaz tarafı mı» ayrılıp kontrol edilir.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Yönlendiricinin arızası kontrol edilirken belirtilerin kaydı, lambalar ve yönetim ekranı, hat tarafı arıza bilgisi, doğrudan bağlanma ile karşılaştırma, yeniden başlatma ve danışma sırayla ilerler">
<defs><marker id="arr-router-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Belirtileri kaydet</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Lamba ve ekran</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Hat arıza bilgisi</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Doğrudan bağlanma</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Yeniden başlatma</text>
</svg>
<figcaption>Hat tarafı olasılığını önce elerseniz, yönlendiriciyle uç cihazı kuşkulanmak dolanmaları azaltır.</figcaption>
</figure>

## Önce belirtiyi tek cümleyle kaydedin

Ayrıştırmadan önce «ne zamandan beri, hangi uç cihazda, ne yapılamıyor» sorusunu not edin. Web sayfasının açılmaması mı, yalnızca belirli bir uygulama mı, Wi-Fi bağlı olup iletişimin olmaması mı, kuşkulanılacak yeri değiştirir. Başka bir uç cihazda da aynıysa etki geniştir, tek cihazsa uç cihaz tarafı olasıdır. Saati de bırakın.

## Lambalar ve yönetim ekranıyla durumu görün

Gövde lambaları genelde güç, hat tarafı, LAN ve Wi-Fi gibi bölümlere ayrılır. Renklerin ve yanıp sönmenin anlamı modele göre değişir; görünüşe bakarak arıza demeyin, kullanım kılavuzuyla karşılaştırın. Yönetim ekranında hat tarafı bağlantı durumu, IP adresinin alınması ve aygıt yazılımı sürümünü kontrol edin. Okuma biçimini, yönlendirici lambalarının anlamı yazısında ayrıntılı ele alıyoruz.

## Hat sağlayıcı ve internet sağlayıcının arıza bilgisine bakın

NTT Doğu, haberleşme hizmetlerinin arıza, kesinti ve felaket duyurularını resmi sitesinde yayınlar. Sözleşmeli hat sağlayıcının ve internet sağlayıcının arıza bilgisini aynı saat diliminde kontrol edin. Bölge genelinde kesinti ya da bakım varsa yönlendiriciyle uğraşmak çözmez. Elektrik kesintisi ve inşaat etkisini de birlikte görün.

| Belirti | Önce kuşkulanılacak yer | Kontrol biçimi |
| --- | --- | --- |
| Hiçbir uç cihaz bağlanmıyor | Hat tarafı, yönlendirici | Arıza bilgisi, lambalar, yeniden başlatma |
| Yalnızca bir cihaz bağlanmıyor | Uç cihaz tarafı | Başka cihazla denemek, cihazın Wi-Fi ayarı |
| Wi-Fi görünüyor ama iletişim yok | Yönlendirici ve hat | Yönetim ekranındaki bağlantı durumu |
| Yalnızca hız düşük | Hat, sinyal, uç cihaz | Doğrudan bağlanmayla karşılaştırma, ölçüm koşullarını eşitlemek |

## Doğrudan bağlanmayla yeri daraltın

Olabiliyorsa bilgisayarı yönlendiriciye değil hat uç aygıtına (ONU, modem) doğrudan bağlayıp aynı siteyi yönlendirici üzerindenkiyle karşılaştırın. TP-Link de yönlendiriciyle ve yönlendiricisiz aynı koşullarda indirmeyi karşılaştırma yöntemini açıklar. Doğrudan bağlanınca düzeliyorsa yönlendirici tarafındadır, olmuyorsa hat ya da bilgisayar tarafı kalır. Kablosuzsa kabloluyla farkına da bakın. Hız için, yönlendirici hız sorunu yazısı da yararlıdır.

## Yeniden başlatmayı ve kablolamayı birer birer kontrol edin

Yeniden başlatmanın temeli, hat uç aygıtı ile yönlendiricinin gücünü kesip biraz bekledikten sonra önce hat uç aygıtını, sonra yönlendiriciyi açmaktır. Kablolarda hat tarafı ile LAN tarafı soketlerini karıştırmayın. TP-Link de yeniden başlatmayla hızın değişebileceğini açıklar. Defalarca tekrar etmeyin, her seferinde sonucu kontrol edin. Yeniden başlatmadan sonra IP adresi alınamıyorsa DHCP yanıtı olmayabilir. DHCP adresi belirli süre kiralayan bir yapıdır; yanıt yoksa uç cihaz süresi dolana dek eski adresi kullanmaya devam edebilir (RFC 2131).

## Buna rağmen düzelmediğinde danışma yerleri

Hat tarafında arıza yok, doğrudan bağlanınca da düzelmiyor, birden çok uç cihazda aynı belirti varsa internet sağlayıcısı ya da hat sağlayıcısına danışın. Doğrudan bağlanınca çalışıp yalnızca yönlendirici üzerinden bozuksa üretici desteği uygundur. Aramadan önce model numarasını, aygıt yazılımı sürümünü, oluşma saatini, lambaların durumunu ve denenen adımları toplayın, açıklama kısalır. Kopmalar ve yeniden başlatmalar sıklaşırsa [yönlendiricinin yeniden bağlanması ve yeniden başlatması sıklaştığında](/sns-affiliate-loop/tr/2026/12/15/router-reconnects/) yazısına da bakın.

## Özet

- Önce «hat tarafı, yönlendirici, uç cihaz» hangisi olduğu ayrılır, belirti ve saat kaydedilir
- Lambaların anlamı modele göre değiştiğinden kılavuzla ve yönetim ekranıyla kontrol edilir
- Sağlayıcının arıza bilgisine baktıktan sonra doğrudan bağlanmayla nedenin yeri daraltılır
- Yeniden başlatmada birer birer sonuç doğrulanır, düzelmezse model numarası ve süreç eklenerek danışılır

Birlikte okunabilecekler: [Tekrarlayıcının arıza olup olmadığını anlamak — ana cihaz, tekrarlayıcı ve hat sırayla ayrılır](/sns-affiliate-loop/tr/2026/12/15/repeater-outage-check/)

## Kaynaklar

- NTT Doğu «Arıza, kesinti ve felaket hakkında»: [sayfa](https://www.ntt-east.co.jp/info/trouble.html) (kontrol edildi: 2026-12-15)
- TP-Link «Yönlendiricinin hızı hakkında»: [sayfa](https://www.tp-link.com/jp/support/faq/690/) (kontrol edildi: 2026-12-15)
- RFC 2131 «Dynamic Host Configuration Protocol»: [sayfa](https://www.rfc-editor.org/rfc/rfc2131) (kontrol edildi: 2026-12-15)

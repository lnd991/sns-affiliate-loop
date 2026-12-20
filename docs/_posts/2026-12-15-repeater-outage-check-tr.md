---
layout: post
title: "Tekrarlayıcının arıza olup olmadığını anlamak — ana cihaz, tekrarlayıcı ve hat sırayla ayrılır"
description: "Wi-Fi tekrarlayıcısı bozulduğunda bağlantı yerinin kontrolü, yerleşim yeri, tekrarlayıcı ayarı, ana cihaz ve hat tarafındaki arıza sırayla ayrıştırma adımlarını düzenliyoruz."
category: network
translation_key: repeater-outage-check
lang: tr
permalink: /tr/2026/12/15/repeater-outage-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52223.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E4%B8%AD%E7%B6%99%E6%A9%9F%2F"
affiliate_advertiser: "楽天市場"
---

Evdeki Wi-Fi'i uzatmak için koyduğunuz tekrarlayıcı bozulduğunda, ana cihazı da hattı da kuşkulanmak istersiniz. Ancak tekrarlayıcı, «ana cihaz ile uç cihaz arasına» giren tek bir sıçramadan ibarettir. Ayrıştırma, tekrarlayıcıya bağlı olup olmadığınız, ana cihazdan sinyal alıp alamadığınız, hat tarafı mı olup olmadığı sırasıyla ilerlerse kısayoldur.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Tekrarlayıcının arızası kontrol edilirken bağlantı yeri kontrolü, belirtilerin kaydı, yerleşim yeri, ayar ve ana cihaz, hat ve danışma sırasıyla ilerlenir">
<defs><marker id="arr-repeater-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Bağlantı yeri</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Belirtileri kaydet</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Yerleşim yeri</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Ayar ve ana cihaz</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Hat ve danışma</text>
</svg>
<figcaption>Tekrarlayıcı araya giren bir cihaz olduğundan, uç cihaz tarafı ile ana cihaz tarafının ikisi de sırayla kontrol edilir.</figcaption>
</figure>

## Önce «tekrarlayıcıya bağlı mıyız» kontrol edin

Uç cihazın gösterdiği SSID'ye bakın. Ana cihaz ile tekrarlayıcı aynı SSID ise hangisine bağlı olduğunuzu ayırt edemezsiniz. TP-Link'in kurulum adımlarında da, ana cihaz ile tekrarlayıcının kesin biçimde ayrılabilmesi için tekrarlayıcı tarafının SSID'sinin değiştirilmesi önerilir. SSID'leri ayırırsanız «tekrarlayıcıya bağlanıyorum ama iletişim yok» ile «tekrarlayıcının SSID'si kendisi görünmüyor» durumlarını ayrı düşünebilirsiniz.

## Belirtileri kaydedin, kuşkulanılacak yeri ayırın

«Ne zamandan beri, hangi uç cihazda, ne yapılamıyor» sorusunu tek cümleyle not edin. Aynı «bağlanamıyorum» bile kuşkulanılacak yeri belirtiye göre değiştirir.

| Belirti | Önce kuşkulanılacak yer | Kontrol biçimi |
| --- | --- | --- |
| Tekrarlayıcının SSID'i çıkmıyor | Tekrarlayıcının gücü, arızası | Güç, lambalar, yönetim ekranı |
| Tekrarlayıcıya bağlanıyor ama yavaş, kopuyor | Yerleşim yeri, sinyalin alınışı | Ana cihazla mesafe, engeller, bant |
| Yalnızca tekrarlayıcı üzerinden iletişim yok | Tekrarlayıcının ayarı, ana cihazla uyumu | Yönetim ekranı, ana cihazın DHCP ve MAC filtresi |
| Ana cihaza doğrudan bağlanınca da olmuyor | Ana cihaz, hat | Kablolu denemek, arıza bilgisine bakmak |
| Yalnızca belirli bir uç cihazda olmuyor | Uç cihaz tarafı | Başka cihazda aynı mı diye karşılaştırmak |

## Yerleşim yeri ve sinyalin alınışını kontrol edin

Tekrarlayıcı, ana cihazın sinyalini alıp yeniden gönderir. Ana cihazdan çok uzaktaysa alınan sinyal zayıftır ve aktarsa bile kalite yükselmez. Ana cihaz ile, sinyalin ulaşmadığı yerin ortasına yakın koyun; engellerden ve mikrodalga fırın gibi girişim kaynaklarından uzaklaştırın. Yeri değiştirdikten sonra, aynı yerde ve aynı uç cihazla aynı kontrolü yapıp sonucu karşılaştırın, birden çok koşulu aynı anda değiştirmeyin. Kopmalar sıklaşıyorsa [Wi-Fi kesildiğinde ayrıştırma](/sns-affiliate-loop/tr/2026/12/15/iteration-147-device-wifi-drops/) yazısı da yararlıdır.

## Tekrarlayıcının yönetim ekranını ve ayarını görün

Tekrarlayıcının yönetim ekranında ana cihaza bağlantı durumu, SSID, güvenlik yöntemi ve aygıt yazılımı sürümünü kontrol edin. İlk kurulum genelde, tekrarlayıcının SSID'sine bağlandıktan sonra yönetim ekranının açılması, ana cihazın SSID'sinin taranması ve parolanın girilmesi akışıyla yapılır (TP-Link adımları). Ana cihazda MAC adres filtresinin etkin olması, DHCP sunucusunun kapalı olması ya da gizli SSID'nin açık olması hâlinde tekrarlayıcının ana cihaza bağlanamayabileceğine aynı şirket dikkat çeker. Ayarı değiştirdikçe birer birer deneyin.

## Ana cihaz ve hat tarafı olasılığını elersiniz

Tekrarlayıcının yanında ana cihazın SSID'sine doğrudan bağlanıp aynı siteyi açmayı deneyin. Ana cihaza doğrudan bağlanınca çalışıp yalnızca tekrarlayıcı üzerinden olmuyorsa sorun tekrarlayıcıdadır, ikisinde de olmuyorsa ana cihaz ya da hattadır. Kablolu LAN ile de aynı belirti varsa, tekrarlayıcının ötesi olasıdır. Hat sağlayıcının (NTT Doğu gibi) arıza bilgisini aynı saat diliminde kontrol edin. Uç cihaz «bağlı» görünse de DHCP ile adres alamayıp iletişim kuramayabilir ve kira süresi dolana dek eski adresi kullanmaya devam edebilir (RFC 2131). Ayrıştırmanın bütün resmi Türkçe sürümü bulunmayan Wi-Fi arıza kontrol yazısında, ana cihaz tarafı ise [yönlendiricinin arıza olup olmadığını anlamak](/sns-affiliate-loop/tr/2026/12/15/router-outage-check/) yazısında toplanmış durumda.

## Özet

- Önce SSID ile «tekrarlayıcıya bağlı mıyız» kontrol edilir, ana cihaz ile tekrarlayıcının SSID'leri ayrı tutulur
- Belirtiler kaydedilir, yer değiştirdikten sonra aynı koşulda karşılaştırılıp birer birer denenir
- Ana cihaza doğrudan bağlanma, kablolu bağlantı ve arıza bilgisi sırasıyla dıştaki olasılık elenir
- Düzelmezse model numarası, aygıt yazılımı sürümü, oluşma saati ve denenen adımları ekleyerek danışılır

Birlikte okunabilecekler: Tekrarlayıcının yerini belirlemek — ana cihazla mesafe, yükseklik ve engelleri sırayla kontrol etmek

## Kaynaklar

- TP-Link «Tekrarlayıcının ilk kurulumu hakkında (web tarayıcısı)»: [sayfa](https://www.tp-link.com/jp/support/faq/1577/) (kontrol edildi: 2026-12-15)
- TP-Link «Kablosuz LAN tekrarlayıcısının ilk kurulum adımları hakkında»: [sayfa](https://www.tp-link.com/jp/support/faq/1699/) (kontrol edildi: 2026-12-15)
- NTT Doğu «Arıza, kesinti ve felaket hakkında»: [sayfa](https://www.ntt-east.co.jp/info/trouble.html) (kontrol edildi: 2026-12-15)
- RFC 2131 «Dynamic Host Configuration Protocol»: [sayfa](https://www.rfc-editor.org/rfc/rfc2131) (kontrol edildi: 2026-12-15)

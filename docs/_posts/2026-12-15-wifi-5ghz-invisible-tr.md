---
layout: post
title: "5 GHz SSID görünmediğinde — uç cihaz ile yönlendiricinin ikisi birden kontrol edilir"
description: "5 GHz SSID uç cihazın listesinde çıkmadığında uç cihazın desteği, SSID adı ve ayarı, yönlendirici tarafının telsiz ayarı, mesafe ve yeniden başlatma sırayla kontrol adımlarını düzenliyoruz."
category: network
translation_key: wifi-5ghz-invisible
lang: tr
permalink: /tr/2026/12/15/wifi-5ghz-invisible/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54022.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

2,4 GHz SSID göründüğü hâlde yalnızca 5 GHz SSID listede çıkmayabilir. Uç cihazın 5 GHz desteği olmaması, yönlendiricide 5 GHz SSID'nin kapalı olması, adlandırmanın ayırt edilmesi zor olması gibi nedenler düşünülür. Uç cihaz ile yönlendiriciden başlayarak sırayla kontrol edilir.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="5 GHz SSID görünmediğinde uç cihazın desteği, SSID görüntüsü, yönlendiricinin telsiz ayarı, mesafe ve yeniden başlatma sırayla kontrol edilir">
<defs><marker id="arr54022" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Uç cihazın desteği</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54022)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. SSID görüntüsü</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54022)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Yönlendirici ayarı</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54022)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Mesafe ve yeniden başlatma</text>
</svg>
<figcaption>Görünmemenin uç cihazda mı yönlendiricide mi olduğunu önce ayırırsanız ayarı değiştireceğiniz yeri yanlış seçmek zorlaşır.</figcaption>
</figure>

## Uç cihazın 5 GHz desteğine bakılır

Önce, uç cihazın kendisinin 5 GHz Wi-Fi destekleyip desteklemediği kontrol edilir. Eski cihazlar ve bazı aygıtlar yalnızca 2,4 GHz olabilir. Başka bir yeni cihazda 5 GHz SSID'nin görünüp görünmediğini de deneyin. Başka cihazlarda da görünmüyorsa yönlendirici tarafını kuşkulanın. Uç cihazın kılavuzundan ya da üreticinin ürün sayfasından desteklenen telsiz türünü kontrol edebilirsiniz.

## Görünen SSID'nin adı kontrol edilir

Listedeki SSID'nin 2,4 GHz ile 5 GHz'de aynı ad olup olmadığına bakılır. Aynı adsa uç cihaz bağlantı yerini otomatik geçtiğinden 5 GHz SSID ayrı görünmez. Yönlendiricinin ayar ekranında 2,4 GHz için ve 5 GHz için ayrı ad verilip verilmediğine, tek SSID'de birleştirilen bir ayara dönüşüp dönüşmediğine bakın. Apple'ın önerilen ayarında da bant başına adın ayrılması yapısı açıklanır.

## Yönlendirici tarafının telsiz ayarı görülür

Yönlendiricinin yönetim ekranında 5 GHz telsizin açık olup olmadığına, SSID yayınının açık olup olmadığına bakın. Misafir Wi-Fi ve alt cihaz işlevi gibi yalnızca başka bir SSID'nin açık olduğu ayar olup olmadığını da görün. Ayarı az önce değiştirdiyseniz yansıması zaman alabilir. Aygıt yazılımı eskiyse üretici açıklamasına uygun güncelleyin.

## Mesafeyi yaklaştırıp yeniden kontrol edin

Uç cihazı yönlendiricinin yakınına taşıyıp listeyi yenileyin. Uzak odadan bulunması zor olsa da yakında görünüyorsa yerleşim yeri ya da tekrarlama konusu olur. Listeyi yenileme, Wi-Fi'i açıp kapatarak ya da uç cihazı yeniden başlatarak bir kez daha görülür. Microsoft'un açıklamasında da ağ listesinin yenilenmesi ve yönlendiriciye yaklaşma adımları gösterilir.

## Belirtilere göre ayrıştırma

| Belirti | Kuşkulanılacak yer | Kontrol edilecek şey |
| --- | --- | --- |
| Başka cihazlarda görünüyor | Uç cihazın desteği | Cihazın özellikleri, Wi-Fi ayarı |
| Yakında görünüyor | Yerleşim yeri ve mesafe | Engeller ve konum |
| Hiçbir cihazda görünmüyor | Yönlendiricinin ayarı | 5 GHz telsizin açık ya da kapalı olması |
| Aynı adla tek biri görünüyor | SSID birleştirme ayarı | Bant başına adın ayrılması |

SSID adını ya da parolayı değiştirdiyseniz bağlı uç cihazlarda ağı bir kez silip yeniden katılın. Düzelmezse model numarası bazındaki açıklamayı üreticinin desteğinde kontrol edin.

## Özet

- Uç cihazın 5 GHz desteği ile başka cihazda da görünüp görünmediği karşılaştırılır
- 2,4 GHz ile 5 GHz'de aynı SSID adı olup olmadığı bakılır
- Yönlendiricide 5 GHz telsizin açık olup olmadığı kontrol edilir
- Yakınlaştırıp listeyi yenileyin, gerekirse yeniden başlatın

Ayarın bütün gözden geçirilmesi için [yönlendirici ayarının gözden geçirilmesi](/sns-affiliate-loop/tr/2026/12/15/router-settings-review/) yazısı, ulaşmama durumu için [mesh Wi-Fi kontrol listesi](/sns-affiliate-loop/tr/2026/12/11/mesh-wifi-checklist/) yazısı, ev Wi-Fi'inin güvenli ayarı için [ev Wi-Fi'inin güvenliği](/sns-affiliate-loop/tr/2026/12/09/iteration-073-home-wifi-security/) yazısına da bakın.

## Kaynaklar

- Microsoft Desteği «Fix Wi-Fi connection issues in Windows»: [sayfa](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (kontrol edildi: 2026-12-15)
- Apple Desteği «Recommended settings for Wi-Fi routers and access points»: [sayfa](https://support.apple.com/en-us/102766) (kontrol edildi: 2026-12-15)
- Buffalo «Sık sorulan sorular»: [sayfa](https://www.buffalo.jp/support/faq/) (kontrol edildi: 2026-12-15)

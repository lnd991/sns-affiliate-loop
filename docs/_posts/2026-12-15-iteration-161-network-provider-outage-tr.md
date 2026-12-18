---
layout: post
title: "Sağlayıcı arızası olup olmadığını doğrulama adımları"
description: "İnternet bağlanmadığında; kendi cihazlarınız, hat operatörü ve sağlayıcı sırasıyla ayırıp resmî bakım ve arıza bilgilerini kontrol etme adımlarını düzenliyoruz."
category: network
translation_key: iteration-161-network-provider-outage
lang: tr
permalink: /tr/2026/12/15/iteration-161-network-provider-outage/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51017.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIGBC+FG2VSI+50+6MC8W1"
affiliate_advertiser: "GMOとくとくBB"
---

Bu makale satış ortaklığı reklamı (ürün bağlantıları) içerir.

Evden çalışırken internet bağlanmadığında, önce nedenin kendi cihazınızda mı yoksa dışarıdaki bir arızada mı olduğunu ayırmak istersiniz. Neden yönlendirici, hat operatörü veya sağlayıcı gibi farklı katmanlara ayrılabildiği için kontrol sırasını ve resmî bilgilerin nasıl okunacağını düzenliyoruz.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Bağlanmadığında belirtileri kaydedin, kendi cihazlarınızı, hat operatörünün bilgilerini, sağlayıcının bilgilerini sırayla kontrol edin">
<defs><marker id="arr161" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Belirtiyi kaydet</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr161)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Kendi cihazlarım</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr161)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Hat operatörü</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr161)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Sağlayıcı</text>
</svg>
<figcaption>Evdeki cihazlardan dışa doğru sırayla kontrol ederseniz nedenin kapsamını daraltmak kolaylaşır.</figcaption>
</figure>

## Önce «nereye kadar bağlanıyor» sorusunu ayırın

Destek hattına başvurmadan önce belirtinin kapsamını not edin. Kapsam, şüphelenilecek yeri değiştirir.

| Belirti | Şüphelenilen yer | Nasıl kontrol edilir |
| --- | --- | --- |
| Yalnızca belirli bir cihaz bağlanmıyor | Cihaz ayarları | Aynı Wi-Fi ağına başka bir cihaz bağlayın |
| Evdeki tüm cihazlar bağlanmıyor | Yönlendirici / hat | Lambalara bakın, kabloyla deneyin |
| Yalnızca belirli bir site açılmıyor | Site tarafı | Başka bir site açın |
| Yavaş veya kopuyor | Sinyal / yoğunluk | Kablolu bağlantıyla veya başka bir saat diliminde karşılaştırın |

Telefonu mobil veriye bağlayınca aynı site açılıyorsa, büyük olasılıkla sorun ev tarafındadır diyebilirsiniz.

## Önce kendi cihazlarınızı kontrol edin

- Yönlendirici ve ONU (hat sonlandırma cihazı) lambalarının durumu
- LAN kablosu çıkmış mı, yeniden takın
- Yönlendiricinin fişini çekip birkaç on saniye bekleyin ve yeniden başlatın
- Başka bir cihazla veya kablolu bağlantıyla da deneyin

Yalnızca Wi-Fi zaman zaman kopuyorsa sinyal veya cihaz ayarlarından da şüphelenin. Ayrıntılar [Wi-Fi zaman zaman koptuğunda ayırma](/sns-affiliate-loop/tr/2026/12/15/iteration-147-device-wifi-drops/) yazısında düzenlenmiştir. 2,4 GHz ile 5 GHz farkı Wi-Fi'de 2,4 GHz ve 5 GHz'i amacına göre kullanma kontrol listesinde toplanmıştır.

## Hat operatörü ile sağlayıcı ayrı ayrı bakılır

Fiber hattın hat kısmı (ör. FLETS) ile sağlayıcı çoğu zaman ayrı şirketlerdir ve bakım-arıza bilgileri de ayrı yayımlanır. Doğu Japonya ile Batı Japonya'da hat operatörü farklı olduğundan bölgenize göre bakılacak yer değişir.

- Doğu Japonya bölgesi: NTT Doğu Japonya «Arıza, afet ve deprem hakkında»
- Batı Japonya bölgesi: NTT Batı Japonya «Bakım ve arıza bilgileri»
- Sağlayıcı: Sözleşme yaptığınız şirketin bakım-arıza bilgileri (ör. OCN)

NTT Batı Japonya sayfasında il, ilçe ve hizmet seçilerek arama yapılabilir, bakım-arıza bildirim e-postasına da kaydolunabilir. OCN sayfasında «OCN dışı bakım ve arıza bilgileri» başlığı altında NTT Doğu, NTT Batı, DoCoMo ve Hikari TV bağlantıları toplanır; sağlayıcı sayfasından hat tarafı bilgilere geçilebilir.

## Resmî bilgileri okurken dikkat edilecekler

- Bakım ile arızayı ayırt edin (bakım nedeniyle durma her zaman arıza değildir)
- «Müdahale sürüyor» mu «giderildi» mi, bölge ve hizmetin kendi sözleşmenizle uyuşup uyuşmadığına bakın
- Aynı saat diliminde evdeki tüm cihazlar kullanamıyorsa ve resmî bilgilerde de kayıt varsa arıza olasılığı yüksektir

Öte yandan resmî bilgilerde yer almaması arıza olmadığı anlamına gelmez. NTT Batı Japonya sayfasında da bakım-arıza durumuna göre bilginin yayımlanmayabileceği belirtilir ve «tüm bilgilerin yayımlandığını garanti etmez» notu bulunur. Yalnızca hız yavaşsa Wi-Fi sinyali ve saat dilimindeki yoğunluk da etkili olur. Hat seçiminde kontrol maddeleri [evdeki fiber hattı başvurmadan önce kontrol edilecek 4 nokta](/sns-affiliate-loop/tr/2026/12/09/iteration-068-home-internet-line/) yazısında toplanmıştır.

## Arıza olduğunda ve olmadığında

Arıza ilan edilmişse resmî bilgilerden onarım tahminini kontrol edin; işinizi durdurmamak için telefonun internet paylaşımı (tethering) gibi alternatif bir hatta geçmek de bir seçenektir.

İlanda yoksa cihazları, kabloyu ve terminali sırayla kontrol edin; düzelmezse sağlayıcının desteğine başvurun. Aşağıdaki kayıtları hazırlamak görüşmeyi hızlandırır.

- Olayın tarihi-saati ve belirtinin sürdüğü süre
- Kablolu mu kablosuz mu, etkilenen cihazların kapsamı
- Yönlendiricinin model numarası ve gösterilen hata içeriği
- Resmî bakım-arıza bilgilerini kontrol ettiğinizde gördükleriniz

## Özet

- Terminal, yönlendirici ve hattın nereye kadar etkilendiğini ayırarak kaydedin
- Hat operatörü ile sağlayıcının resmî bilgilerini ayrı ayrı kontrol edin
- Bilgi olmasa da kesin hüküm vermeyin, kayıtları hazırlayıp desteğe başvurun

## Kaynaklar

- NTT Doğu Japonya «Arıza, afet ve deprem hakkında»: [sayfa](https://www.ntt-east.co.jp/info/trouble.html) (kontrol edildi: 2026-12-15)
- NTT Batı Japonya «Bakım ve arıza bilgileri»: [sayfa](https://outage.ntt-west.co.jp/info-report/ku010/kU010010/) (kontrol edildi: 2026-12-15)
- OCN «Bakım ve arıza bilgileri»: [sayfa](https://support.ocn.ne.jp/maintenance/) (kontrol edildi: 2026-12-15)

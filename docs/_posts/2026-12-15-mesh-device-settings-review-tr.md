---
layout: post
title: "Mesh Wi-Fi donanımının ayarlarını gözden geçirmek — düğüm yerleşiminden dolaşıma (roaming) kadar denetlemek"
description: "Mesh Wi-Fi ayarlarını gözden geçirirken bugünkü durumun kaydını, düğümlerin yerleşimi ve bağlantı biçimini, SSID ile frekans bandını, dolaşımı (roaming), IP adresini, güncelleme ve korumayı bu sırayla doğrulama adımlarını düzenliyoruz."
category: network
translation_key: mesh-device-settings-review
lang: tr
permalink: /tr/2026/12/15/mesh-device-settings-review/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52226.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

Mesh Wi-Fi, birden çok donanımın tek bir ağ gibi çalıştığı bir düzendir. Düğüm sayısını artırdığınızda, taşınma ya da eşya yerlerini değiştirmeyle koyma yerleri değiştiğinde, aygıt yazılımı güncellendiğinde ayarlar fark etmeden «bugünkü eve» uymaz hale gelir. Gözden geçirmenin amacı hepsini sıfırlamak değil bugünkü durumu koruyarak işlemez hale gelen ve riskli ayarları tek tek düzeltmektir. 

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Mesh Wi-Fi ayarlarının gözden geçirilmesi kayıt, yerleşim ve bağlantı, SSID ve bant, dolaşım, güncelleme ve koruma sırasıyla ilerler">
<defs><marker id="arr-mesh-device-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Kayıt</text>
<path d="M152 75H168" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="168" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="240" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Yerleşim · bağlantı</text>
<path d="M312 75H328" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="328" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="400" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. SSID · bant</text>
<path d="M472 75H488" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="488" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="560" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Dolaşım</text>
<path d="M632 75H648" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="648" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="720" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Güncelleme · koruma</text>
</svg>
<figcaption>Değişiklikleri tek seferde toplu yapmayın; kaydedip madde madde ilerlerseniz sorun çıktığında ayırt edebilirsiniz.</figcaption>
</figure>

## Gözden geçirme sırasını belirleyip bugünkü durumu kaydedin

Yönetim ekranına girmeden önce hangi düğümün ana birim hangisinin alt birim olduğu, her düğümün kablolu mu kablosuz mu bağlandığı, aygıt yazılımı sürümlerinin aynı olup olmadığını yazın. SSID, parola, DHCP aralığı ve sabitlenmiş donanımların listesini de not edin. Değişiklik öncesi ayarları yazmışsanız ayırt etme yapabilirsiniz. Tek başına router ayarlarının düzeni için [router ayarlarını gözden geçirmek](/sns-affiliate-loop/tr/2026/12/15/router-settings-review/), kurulum öncesi kontrol maddeleri için [mesh Wi-Fi kurulum öncesi kontrol](/sns-affiliate-loop/tr/2026/12/11/mesh-wifi-checklist/) yazılarından da yararlanın.

## Düğümlerin yerleşimini ve arka bağlantıyı (backhaul) doğrulayın

Mesh'te düğümler birbirine bağlanıp dalgayı aktarır. Alt birimi ana birimden fazla uzaklaştırırsanız cihaza dalga ulaşsa bile düğümleri birbirine bağlayan hat (backhaul) incelip hız çıkmaz. Kat başına 1 aygıtı ölçü tutup zemine ve duvara atlayan sayıyı azaltın; mikrodalga fırının, metal rafın ve akvaryumun yanından kaçının. Evde LAN kablolaması varsa kablolu backhaul'e geçince düğümler arasındaki kablosuz trafiği azaltabilirsiniz. Sinyalin ulaşmadığı odaların ayırt edilmesi [Wi-Fi'in ulaşmadığı yerler](/sns-affiliate-loop/tr/2026/12/15/wifi-dead-zone/) yazısında toplandı.

## SSID ve frekans bandı tasarımını düzenleyin

Wi-Fi Alliance, Wi-Fi EasyMesh'in birden çok erişim noktasını eşgüdümlü çalıştırıp tek bir ağ kurduğunu ve durumdaki değişime göre cihazları daha iyi erişim noktasına yönlendirdiğini açıklar. Cihazların eski SSID'de kalıp kalmaması için kullanılmayan SSID'leri silin, her gün kullanılan ağla misafir ağını ayırın. 2.4GHz ev aletlerine ve IoT donanımlarına, 5GHz ve 6GHz iş PC'sine ve web toplantısına ayrılmak biçiminde rol belirlerken bağlanılacak yeri seçmek kolaylaşır. Bant yönlendirmenin (band steering) tutması cihazdan cihaza değiştiğinden ayırt etme sırasında geçici olarak banda göre SSID hazırlamak da bir yoldur.

## Dolaşımı ve bağlanılan yeri doğrulayın

Aynı evin içinde bile cihaz yakın düğüme geçmeyip uzak düğüme bağlı kalabilir. Cihazın yönetim ekranında bağlanılan düğümü ve sinyal gücünü görerek odadan odaya geçip doğrulayın. EasyMesh'in cihazı en iyi bağlantıya yönlendirip girişimden kaçınan işleve sahip olduğu söylenir ama destek donanım ve cihaz birleşimine bağlıdır. Geçiş olmadığında sırayla düğümün yerine, aygıt yazılımına ve cihaz tarafındaki güç tasarrufu ayarına şüpheyle bakın.

## IP adresini ve DHCP'yi düzenleyin

Ev içi IP adreslerinde RFC 1918'de belirlenmiş özel (private) adresleri (10.x, 172.16–31.x, 192.168.x) kullanmak yaygındır. DHCP'de RFC 2131 ile otomatik, dinamik ve elle atama tanımlıdır. Mesh'te çift router oluşursa donanım başına ayrı DHCP sunucusu çalışır ve yazıcının ya da NAS'ın bulunamamasının nedeni olur. DHCP dağıtan donanımı tek aygıta indirin, yazıcı gibi cihazları sabit atama ya da rezervasyonla yönetin. Yerel ad çözümü için home.arpa rezerve edilmiştir; donanım adı ayarı da bu akışta düzenlenebilir (RFC 8375).

## Güncellemeyi ve yönetici ayarlarını sıkılaştırın

Son olarak bütün düğümlerin aygıt yazılımını aynı daldan güncelleyin, yönetim ekranının parolasını donanım başına güçlü olandan değiştirin. Şifrelemede desteklenen en yeni yöntemi (WPA3, zor olursa WPA2) seçin, kullanılmayan işlevleri (dışarıdan yönetim, WPS'in sürekli açık olması, eski uyumluluk modu) gerektiğinde açın. Değişiklikten sonra ayarları yedekleyip listeye tarih ekleyerek bırakın.

## Özet

- Değişiklik öncesi bağlı düğümleri, bağlantı biçimini, SSID'yi ve DHCP aralığını kaydedin
- Düğümler arasında mesafeyi ve engelleri azaltın, olanaklıysa kablolu backhaul'e geçin
- SSID'nin ve bandın rolünü belirleyin, dolaşımı bağlanılan yerle sinyal gücünden doğrulayın
- DHCP dağıtan donanımı tek aygıta indirin, sabit atamaları listeye alın
- Bütün düğümleri güncelleyip yönetici parolasıyla şifreleme yöntemini aynı düzeye getirin

## Kaynaklar

- Wi-Fi Alliance «Alternative Topologies» (Wi-Fi EasyMesh açıklaması): [sayfa](https://www.wi-fi.org/alternative-topologies) (kontrol edildi: 2026-12-15)
- IETF RFC 1918 «Address Allocation for Private Internets»: [belge](https://www.rfc-editor.org/rfc/rfc1918.html) (kontrol edildi: 2026-12-15)
- IETF RFC 2131 «Dynamic Host Configuration Protocol»: [belge](https://www.rfc-editor.org/rfc/rfc2131.html) (kontrol edildi: 2026-12-15)
- IETF RFC 8375 «Special-Use Domain 'home.arpa.'»: [belge](https://www.rfc-editor.org/rfc/rfc8375.html) (kontrol edildi: 2026-12-15)

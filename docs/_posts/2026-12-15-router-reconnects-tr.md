---
layout: post
title: "Wi-Fi yeniden bağlanması sıklaştığında ayrıştırma adımları"
description: "Wi-Fi sık sık kopup yeniden bağlandığında uç cihazın tasarruf ayarı, sinyal ve kanal, IP adresinin alınması, yönlendiricinin ayarı ve aygıt yazılımı sırasıyla kontrol adımlarını düzenliyoruz."
category: network
translation_key: router-reconnects
lang: tr
permalink: /tr/2026/12/15/router-reconnects/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52101.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Wi-Fi birkaç dakikada bir kopup yeniden bağlanıyorsa web toplantısı ve online iş ortada kalır. Yönlendiricinin lambası sönüp tekrar yanıyorsa «yeniden başlatma», lamba yandığı hâlde yalnızca uç cihaz kopuyorsa «yeniden bağlanma» söz konusudur ve kuşkulanılacak yer farklıdır. Yükü az olandan başlayarak ayrıştırma adımlarını düzenliyoruz.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Wi-Fi yeniden bağlanması sıklaştığında uç cihazın ayarı, sinyal ve girişim, IP adresi, yönlendirici gövdesi sırayla kontrol edilir">
<defs><marker id="arrRouterReconnects" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Uç cihazın ayarı</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Sinyal ve girişim</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. IP adresi</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Yönlendirici gövdesi</text>
</svg>
<figcaption>Yeniden bağlanma sıklaştığında uç cihaz tarafından başlanır, evdeki bütün cihazlarda oluyorsa yönlendirici gövdesine bakılır.</figcaption>
</figure>

## «Yeniden bağlanma» ile «yeniden başlatma» ayırılır

Önce olayın hangisi olduğunu kontrol edin. Yeniden başlatmada lamba bir kez söner, yeniden yanmasına onlarca saniyeden birkaç dakika gerekir. Yeniden bağlanmada lamba yandığı hâlde yalnızca Wi-Fi simgesi kopar ve birkaç saniye sonra tekrar bağlanır. Microsoft desteğinde, sinyal çubukları yukarı aşağı oynarken bağlanma işleminin sürdüğü açıklanır. Yeniden bağlanmaysa güç ve ısınmadan önce uç cihaz ile IP adresini kontrol edin. Yeniden başlatma tarafının kontrolü, Türkçe sürümü bulunmayan yönlendirici sık yeniden başlatma yazısında toplanmış.

## Uç cihazın tasarruf ayarını kontrol edin

Windows dizüstülerde gücü korumak için Wi-Fi adaptörü belirli sürede kapanıp her kullanımda yeniden bağlanabilir. Microsoft desteği iki nokta sıralar: Aygıt yöneticisinde Wi-Fi adaptörünün özelliklerinde «güç tasarrufu için bu aygıtı kapat» kutusunun kaldırılması; güç seçeneklerinde «kablosuz adaptör ayarı»nın en yüksek performansa alınması. Birlikte sürücüyü güncelleyerseniz kopma biçimindeki değişimi karşılaştırmak kolaylaşır.

## Sinyali ve kanalı gözden geçirin

Sonra sinyal. Apple, her bandın SSID'sinin tek adta birleştirilmesini, kanalın otomatik ve 2,4 GHz bandının genişliğinin 20 MHz olmasını önerir. 2,4 GHz bandı mikrodalga fırın ve Bluetooth cihazlarıyla girişime açıkken komşu yönlendiriciyle aynı kanala da düşebilir. Microsoft da girişimi azaltacak kanal değişikliğini açıklar. Mesafe, duvarlar ve metal mobilya da etkiler; yerleşim yerinin kontrolü için [Wi-Fi'in ulaşmadığı yer oluştuğunda alınacak önlemler](/sns-affiliate-loop/tr/2026/12/15/wifi-dead-zone/) yazısına da bakın.

## IP adresinin alınıp alınmadığını kontrol edin

Her kopmada «internetsiz» hâline geliyorsa IP adresinin alınmasını kuşkulanın. Windows'ta komut isteminde `ipconfig` çalıştırıp IPv4 adresinin 169.254.x.x olup olmadığına bakın. Microsoft desteğine göre bu, yönlendiriciden IP adresi alınamamış durumdur ve DHCP'nin açık olup olmadığı kontrol edilmelidir. `ipconfig /release` ve `ipconfig /renew` ile yeniden alın, düzelmezse yönlendiricinin DHCP ayarına bakın. DHCP sunucusu birden fazlaysa adresler çakışır ve kararsızlaşır; Apple yalnızca bir tanesinin açık kalmasını önerir. Kira (lease) süresi de kopma sıklığıyla ilgilidir. RFC 2131'de, uç cihazın uzatma istemesi, adres yanlışsa sunucunun reddetmesi ve uç cihazın ayarı yeniden alması akışı tanımlıdır.

## Yönlendiricinin ayarı ve aygıt yazılımı kontrol edilir

Son yönlendirici tarafı. İçişleri Bakanlığı'nın (Soumu-sho) ev Wi-Fi rehberinin sıraladığı beş nokta şudur: WPA2/WPA3 ile şifreleme, tahmin edilmesi zor parola, destek süresi içindeki cihaz, en güncel aygıt yazılımı ve ayarların düzenli kontrolü. Apple da aygıt yazılımının otomatik güncellenmesini ve WPA3'ü (desteklemeyen cihaz varsa WPA2/WPA3 geçiş modunu) önerir. Ayarı değiştirdikten sonra her uç cihazda ağı silip yeniden katılarak yansıtılır.

## Belirtilere göre ayrıştırma

| Belirti | Kuşkulanılacak yer | Kontrol edilecek şey |
| --- | --- | --- |
| Belirli aralıklarla kopuyor | Uç cihazın tasarrufu | Adaptörün güç yönetimi, güç planı |
| Belirli oda ya da saatte kopuyor | Sinyal ve girişim | Kanal, 2,4 GHz genişliği, mesafe |
| Kopduktan sonra «internetsiz» | IP adresi | 169.254.x.x, release ve renew |
| Evdeki bütün cihazlar aynı anda kopuyor | Yönlendirici gövdesi | Aygıt yazılımı, lambalar, bağlı cihaz sayısı |

## Özet

- Lamba yeniden yanıyorsa yeniden başlatma, yanılıyorsa yeniden bağlanma olarak ayrılır
- Uç cihazın Wi-Fi adaptörünün tasarruf ayarı ve sürücüsü önce kontrol edilir
- Kanal ve 2,4 GHz genişliği ile SSID birleştirmesi gözden geçirilir
- IP adresinin alınıp alınmadığı kontrol edilir, DHCP çakışması ve kira incelenir
- Devam ederse aygıt yazılımı ve şifreleme ayarı güncellenir

Ev Wi-Fi'inin bütün ayarı için [ev Wi-Fi'inin güvenlik ayarı](/sns-affiliate-loop/tr/2026/12/09/iteration-073-home-wifi-security/) yazısına da bakın.

Birlikte okunabilecekler: [Yalnızca geceleri Wi-Fi yavaş hissedildiğinde — aynı koşulla kontrol sırası](/sns-affiliate-loop/tr/2026/12/15/wifi-slow-at-night/)

## Kaynaklar

- Microsoft Desteği «Fix Wi-Fi connection issues in Windows»: [sayfa](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (kontrol edildi: 2026-12-15)
- Apple Desteği «Recommended settings for Wi-Fi routers and access points»: [sayfa](https://support.apple.com/en-us/102766) (kontrol edildi: 2026-12-15)
- İçişleri Bakanlığı (Soumu-sho) «Kablosuz LAN (Wi-Fi) güvenli kullanımı (güvenliğin sağlanması) hakkında»: [sayfa](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (kontrol edildi: 2026-12-15)
- IETF RFC 2131 «Dynamic Host Configuration Protocol»: [sayfa](https://www.rfc-editor.org/rfc/rfc2131) (kontrol edildi: 2026-12-15)

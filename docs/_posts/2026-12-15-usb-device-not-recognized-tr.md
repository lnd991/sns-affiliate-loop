---
layout: post
title: "USB aygıtı tanınmadığında — port ve kablodan başlanarak ayrıştırılır"
description: "USB aygıtı tanınmadığında başka port ve hub'ın çıkarılması kontrolü, kablonun değişmesi, aygıt yöneticisinde durum kontrolü ve başka bilgisayarda ayrıştırma sırayla düzenlenir."
category: device
translation_key: usb-device-not-recognized
lang: tr
permalink: /tr/2026/12/15/usb-device-not-recognized/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56024.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB%E3%83%8F%E3%83%96&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

USB aygıtını takınca tepki yoksa neden aygıtın arızası olmayıp port, kablo ya da hub olabilir. Önce başka bir porta doğrudan bağlamak gibi yükü az ayrıştırmayla başlanır. Aygıt yöneticisinde duruma bakmak nedenin daraltılmasını kolaylaştırır.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="USB aygıtı tanınmadığında başka port ve doğrudan bağlanma, kablo değişimi, aygıt yöneticisi, başka bilgisayarda kontrol sırayla görülür">
<defs><marker id="arr52007" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Başka port, doğrudan</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Kablo değişimi</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Aygıt kontrolü</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Başka PC kontrolü</text>
</svg>
<figcaption>Hub üzerinden kararsızlaşan aygıt az değildir. Bir kez doğrudan deneyin.</figcaption>
</figure>

## Başka bir porta doğrudan bağlanmayı deneyin

USB hub kullanıyorsanız hub'ı çıkarıp bilgisayar gövdesinin portuna doğrudan bağlayın. Ön port yerine arka port gibi başka bir porta da geçin. Aygıtın gücünün açık olup olmadığına, düğmesi olan modellerde açık olup olmadığına da bakın. Microsoft'un USB-C desteğinde de başka port ve kabloyla kontrol yönlendirilir. Yeniden takarken konnektörün yönüne ve kire bir bakın.

## Kabloyu değiştirmeyi deneyin

Yalnızca şarj kablosu veri haberleşmesi yapmaz, aygıtın tanınmamasına neden olur. Veri aktarımına uygun kabloya geçirip deneyin. Kablo çok uzunsa ya da arada kopmuşsa kısa başka bir kabloyla karşılaştırın. USB-C kablosunda aktarım hızı ve görüntü çıkışı desteği ürüne göre değiştiğinden aygıtın kendi kablosuyla denemek kesindir. Kablo değişince düzeliyorsa aygıt gövdesinin arızası değildir.

## Aygıt yöneticisinde durumu görün

Aygıt yöneticisini açıp aygıt adının görünüp görünmediğine, uyarı simgesi ve bilinmeyen aygıt olup olmadığına bakın. Microsoft'un «Error codes in Device Manager in Windows» sayfasında her hata kodu için olası neden ve karşılık toplanmıştır. Listede yoksa bilgisayarı yeniden başlatıp yeniden takın. Sürücü güncellemesi üreticinin resmi sayfasından yapılır, bu güvenlidir.

## Belirtilere göre ayrıştırma

| Belirti | Kuşkulanılacak yer | Kontrol edilecek şey |
| --- | --- | --- |
| Yalnızca hub üzerinden tanınmıyor | Hub, güç besleme | Hub'ı çıkarıp doğrudan bağlamak |
| Şarj oluyor ama veri görünmüyor | Kablo | Veri aktarımına uygun kabloya geçmek |
| Uyarı simgesi çıkmış | Sürücü, hata kodu | Aygıt yöneticisinde kodu kontrol etmek |
| Hiçbir bilgisayarda tanınmıyor | Aygıt gövdesi | Konnektör kırılması ya da arıza düşünmek |

## Başka bir bilgisayarda denedikten sonra karar verin

Aynı aygıtı başka bir bilgisayara bağlayıp tanınıp tanınmadığına göre bilgisayar tarafı mı aygıt tarafı mı ayrılır. Tersine, başka bir USB aygıtını bu bilgisayarda denemek de etkilidir. Hiçbir bilgisayarda tanınmıyorsa kablo ve konnektör kırılması, aygıtın arızası düşünülür. Üreticinin desteğine denenen adımları ve hata görüntüsünü bildirerek danışın. Verisi saklanacak aygıtı zorla sökmeyin, danışın.

## Özet

- Hub çıkarılıp bilgisayar gövdesinin başka portuna doğrudan bağlanır
- Veri aktarımına uygun kabloya geçirilip denenir
- Aygıt yöneticisinde uyarı simgesi ve hata kodu kontrol edilir
- Başka bir bilgisayarda da tanınmıyorsa aygıt tarafının arızası düşünülüp üreticiye sorulur

Bilgisayar çevresinin bakımı için [evden çalışmada PC bakımı](/sns-affiliate-loop/tr/2026/12/09/iteration-079-home-office-pc-maintenance/) yazısı, ikinci el bilgisayarın görünüşü için [ikinci el bilgisayar ve Windows 11](/sns-affiliate-loop/tr/2026/12/09/iteration-066-used-pc-windows11/) yazısına da bakın.

Birlikte okunabilecekler: USB hub üzerinden aygıtın kesilmesi yazısı, [telefonun şarjı yavaş olduğunda kontrol](/sns-affiliate-loop/tr/2026/12/15/smartphone-charging-slow/) yazısı

## Kaynaklar

- Microsoft Desteği «Fix USB-C problems in Windows»: [sayfa](https://support.microsoft.com/en-us/windows/hardware/usb/fix-usb-c-problems-in-windows) (kontrol edildi: 2026-12-15)
- Microsoft Desteği «Error codes in Device Manager in Windows»: [sayfa](https://support.microsoft.com/en-us/windows/hardware/drivers/error-codes-in-device-manager-in-windows) (kontrol edildi: 2026-12-15)

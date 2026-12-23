---
layout: post
title: "Tarayıcı okumadığında — güç, bağlantı ve uygulama sırasıyla kontrol edilir"
description: "Tarayıcı okumaya başlamadığında güç ve bağlantı, Windows'a tarayıcının eklenmesi, okuma uygulamasının seçimi, belge ve kapağın durumu sırayla ayrıştırma adımlarını düzenliyoruz."
category: device
translation_key: scanner-wont-scan
lang: tr
permalink: /tr/2026/12/15/scanner-wont-scan/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56033.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%82%B9%E3%82%AD%E3%83%A3%E3%83%8A%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Tarayıcı okumaya başlamadığında neden tarayıcı gövdesi olmayabilir. Güç açık değil, bilgisayara aygıt olarak eklenmemiş ya da okuma uygulaması seçilmemiş olması sık görülür. Yükü az olandan başlayarak kontrol edilir.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Tarayıcı okumadığında güç ve bağlantı, tarayıcının eklenmesi, uygulamanın seçimi, belge ve kapak sırayla kontrol edilir">
<defs><marker id="arr52005" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Güç ve bağlantı</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52005)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Tarayıcı ekleme</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52005)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Uygulama seçimi</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52005)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Belge ve kapak</text>
</svg>
<figcaption>Önce aygıtın bilgisayardan görünüp görünmediğini kontrol edin, sonra uygulama tarafına bakın.</figcaption>
</figure>

## Güç ve bağlantı kontrol edilir

Tarayıcının gücünün açık olup olmadığına, USB ya da LAN kablosunun çıkıp çıkmadığına bakın. Kablosuz bağlantıda tarayıcı ile bilgisayarın aynı ağda olup olmadığını kontrol edin. Çok işlevli cihazlarda yazıcı olarak tanınıp tarayıcı olarak eklenmemiş olabilir. Microsoft desteğinde de tarayıcı eklenmeden önce güç ve bağlantı kontrolü yönlendirilir. USB hub üzerinden ise bir kez doğrudan bağlanmayı deneyin.

## Windows'a tarayıcı eklenir

«Ayarlar» → «Bluetooth ve cihazlar» → «Yazıcılar ve tarayıcılar» yolunda amacınızın tarayıcısının listede olup olmadığına bakın. Listede yoksa ekleme seçip üreticinin sürücüsünü ve uygulamasını kurduktan sonra yeniden deneyin. Microsoft'un «Install and use a scanner in Windows» sayfasında da Windows'a tarayıcı ekleme adımları yönlendirilir. Ağdaki tarayıcı, IP adresi değişince bulunamayabilir.

## Okuma uygulaması kontrol edilir

Windows'un «Windows Fax and Scan» uygulamasıyla ya da üreticinin uygulamasıyla okumayı deneyin. Uygulamaya göre kullanılacak tarayıcı ayrıca seçilir. Okuma çözünürlüğü çok yüksekse ortada duruyormuş gibi görünebilir. Önce çözünürlüğü standart ayara döndürüp deneyin, beceriyorsa azar azar yükseltin. Kayıt klasörüne yazma iznini de gözden geçirin.

## Belge ve kapağın durumu görülür

Belge, okuma yüzü aşağı bakacak biçimde doğru konuma konur. ADF (otomatik belge besleyici) kullanıyorsanız belgeleri düzeltip kılavuza dayayın ve sayıyı özellikler içinde tutun. Kapak aralıksa parlaklık algılayıcısı yanlış çalışabilir. Cam yüzeydeki kir ve parmak izini yumuşak bir bezle hafifçe silin. Kalın kitabı okurken kapağı sıkıştırmayın.

## Belirtilere göre ayrıştırma

| Belirti | Kuşkulanılacak yer | Kontrol edilecek şey |
| --- | --- | --- |
| Listede çıkmıyor | Bağlantı, ekleme | Güç, kablo, aygıtın eklenmesi |
| Okuma başlamıyor | Uygulama, seçim | Uygulamadaki tarayıcı seçimi, çözünürlük |
| Ortada duruyor | Belge, ADF | Belgelerin düzeltilmesi, camdaki kir |
| Yazıcı çalışıyor | Tarayıcı işlevi | Tarayıcı olarak eklenmiş mi |

## Düzelmediğinde kontrol

Buraya kadar düzelmediyse başka bir USB portu ya da başka bir bilgisayarda deneyin ve sürücünün güncel olup olmadığına bakın. Microsoft'un yazıcı desteğinde de aygıt bulunamadığında ayrıştırma yönlendirilir. Hiçbir bilgisayarda okunamıyorsa tarayıcı gövdesinin ya da ADF'nin arızası da düşünülüp üreticinin desteğine danışılır.

## Özet

- Güç, kablo ve ağ bağlantısı önce kontrol edilir
- Windows'un yazıcılar ve tarayıcılar listesine eklenmiş mi bakılır
- Uygulamadaki tarayıcı seçimi ve çözünürlük ayarı kontrol edilir
- Belgenin konuluşu, ADF ve camdaki kir gözden geçirilir, düzelmezse üreticiye sorulur

Bilgisayar çevresinin bakımı için [evden çalışmada PC bakımı](/sns-affiliate-loop/tr/2026/12/09/iteration-079-home-office-pc-maintenance/) yazısı, çevre aygıtı seçimi için [evden çalışmada çevre aygıtı seçimi](/sns-affiliate-loop/tr/2026/12/09/iteration-105-home-office-peripherals/) yazısına da bakın.

Birlikte okunabilecekler: tarayıcı taraması koyu kalıyor yazısı, yazıcı yavaş baskı yazısı, [monitörün ekranı karanlık kaldığında kontrol](/sns-affiliate-loop/tr/2026/12/15/monitor-too-dark/) yazısı

## Kaynaklar

- Microsoft Desteği «Install and use a scanner in Windows»: [sayfa](https://support.microsoft.com/en-us/windows/hardware/printer/install-and-use-a-scanner-in-windows) (kontrol edildi: 2026-12-15)
- Microsoft Desteği «Fix printer connection and printing problems in Windows»: [sayfa](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-connection-and-printing-problems-in-windows) (kontrol edildi: 2026-12-15)
- Microsoft Desteği «Fix printer not found and printer not recognized errors in Windows»: [sayfa](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-not-found-and-printer-not-recognized-errors-in-windows) (kontrol edildi: 2026-12-15)

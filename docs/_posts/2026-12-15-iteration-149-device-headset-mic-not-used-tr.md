---
layout: post
title: "Kulaklık mikrofonu kullanılmadığında — giriş cihazından itibaren ayırmak"
description: "Kulaklık mikrofonu kullanılmadığında, işletim sistemi giriş cihazı, mikrofon gizlilik ayarı, uygulama veya tarayıcı izni, susturma ve bağlantı sırasıyla olası nedeni ayırma adımlarını özetliyoruz."
category: device
translation_key: iteration-149-device-headset-mic-not-used
lang: tr
permalink: /tr/2026/12/15/iteration-149-device-headset-mic-not-used/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51005.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=device%20headset%20mic%20not%20used&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Kulaklığı taktığınızda sesiniz karşıya gitmiyorsa, neden mutlaka bozuk cihaz değildir. Çoğu zaman başka bir mikrofon seçilidir, izin verilmemiştir veya susturma açıktır. En az zahmetten başlayarak sırayla kontrol ederiz.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Mikrofon kullanılmadığında sırayla kontrol et: giriş cihazı, işletim sistemi izni, uygulama izni, susturma ve bağlantı">
<defs><marker id="arr149" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Giriş cihazı</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. İşletim sistemi izni</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Uygulama izni</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Susturma / bağlantı</text>
</svg>
<figcaption>Yukarı akıştan kontrol etmek, düzeltilmesi gerekeni bulmayı kolaylaştırır.</figcaption>
</figure>

## Hangi giriş cihazının seçili olduğunu kontrol edin

İlk olarak mikrofon olarak hangi cihazın seçili olduğunu kontrol edin. Windows'ta Ayarlar → Sistem → Ses → Giriş bölümüne gidin. Bazen monitör veya web kamerasındaki dahili mikrofon seçilidir. Toplantı uygulamalarının da kendi mikrofon ayarları vardır; hem işletim sistemini hem uygulamayı kulaklığa ayarlayın. Google Meet yardımı da doğru mikrofonun seçilmesini kontrol edilecek ilk şey olarak sıralıyor.

## İşletim sisteminin mikrofon iznini kontrol edin

Windows'ta Ayarlar → Gizlilik ve güvenlik → Mikrofon bölümünü açın; «Mikrofona erişim», «Uygulamaların mikrofonunuza erişmesine izin ver» ve kullandığınız uygulamanın tek tek anahtarını kontrol edin. Listede olmayan masaüstü uygulamaları «Masaüstü uygulamalarının mikrofonunuza erişmesine izin ver» ile denetlenir. Mikrofon kullanımdayken görev çubuğunda bir mikrofon simgesi görünür. Edge'de ayrıca site bazında izin gerekir.

## Tarayıcı ve site izinlerini kontrol edin

Chrome'da Ayarlar → Gizlilik ve güvenlik → Site ayarları → Mikrofon bölümünden izin durumunu ve varsayılan mikrofonu kontrol edin. Meet, üç düzeyde de izin gerektiğini açıklar: Meet'in kendisi, tarayıcı ve işletim sistemi. Değişiklik etkili olmazsa Chrome'u `chrome://restart` ile yeniden başlatıp toplantıya yeniden katılın.

## Susturmayı ve bağlantıyı kontrol edin

Kablonun üzerindeki susturma anahtarını ve toplantı hizmetindeki susturmayı kapatın. Bluetooth için açık ve doğru ses cihazına bağlı olduğunu kontrol edin. Kablolu mikrofon girişi genellikle pembe jaklardır. Başka bir USB bağlantı noktasına geçmek veya hub'ı çıkarmak da nedeni ayırmak için iyi bir yoldur.

## Belirtiye göre ayırma

| Belirti | Şüpheli | Kontrol edilecek şey |
| --- | --- | --- |
| Seviye göstergesi hareket etmiyor | Giriş cihazı | İşletim sisteminde ve uygulamada aynı cihazı seçin |
| Başka bir uygulamada çalışıyor | Site izni | Tarayıcı ve Meet izinleri |
| Aniden çalışmayı bıraktı | Susturma / bağlantı | Anahtar, Bluetooth, yeniden başlatma |
| Her uygulamada başarısız | Sürücü / cihaz | Başka bağlantı noktası, başka PC, üretici |

Hâlâ düzelmediyse kayıt cihazının devre dışı olmadığını ve sürücünün güncel olduğunu kontrol edin, en sonunda üreticinin desteğine başvurun.

## Özet

- Giriş cihazını hem işletim sisteminde hem toplantı uygulamasında kontrol edin
- Mikrofon iznini ve tarayıcının site bazlı iznini kontrol edin
- Susturma anahtarını kapatın, Bluetooth bağlantısını kontrol edin ve uygulamadaki susturmayı kaldırın
- Düzelmezse şüpheliyi belirtiye göre daraltın ve en sonunda üreticiye sorun

Mikrofon seçimi için [evden çalışma için kulaklık seçimi](/sns-affiliate-loop/tr/2026/12/09/iteration-098-home-office-headset/); duyulması zor sesi ayırmak için [web toplantısı ses kontrolü](/sns-affiliate-loop/tr/2026/12/11/iteration-144-web-meeting-audio-check/); PC tarafındaki kontroller için [PC mikrofonu kullanım öncesi denetim](/sns-affiliate-loop/tr/2026/12/11/pc-microphone-checklist/) makalelerine de bakın.

İlgili okumalar: [Tarayıcı taramadığında — güç, bağlantı ve uygulamayı sırayla kontrol etmek](/sns-affiliate-loop/tr/2026/12/15/scanner-wont-scan/), [Fare kesildiğinde veya imleç sıçradığında — önce bağlantı ve ayarları kontrol etmek](/sns-affiliate-loop/tr/2026/12/15/mouse-disconnects/), [Kulaklığın tek kulağı çalışmadığında — fiş ve sol/sağ dengesini kontrol etmek](/sns-affiliate-loop/tr/2026/12/15/headset-one-ear/), Dokunmatik yüzey hareketleri çalışmadığında — ayarların açık/kapalı olmasından sürücüye kadar kontrol etmek, [Ses çıkışı kendiliğinden değiştiğinde — varsayılan cihaz ve uygulama seçimini kontrol etmek](/sns-affiliate-loop/tr/2026/12/15/audio-output-device-switch/), PC açılışta yavaşladığında — başlangıç uygulamalarından temiz önyüklemeye kadar bakmak

## Kaynaklar

- Google Meet Yardım: «Fix audio issues in Google Meet»: [sayfa](https://support.google.com/meet/answer/10620276) (kontrol edildi: 2026-12-15)
- Google Chrome Yardım: «Use your camera and microphone in Chrome»: [sayfa](https://support.google.com/chrome/answer/2693767) (kontrol edildi: 2026-12-15)
- Microsoft Support: «Windows camera, microphone, and privacy»: [sayfa](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (kontrol edildi: 2026-12-15)
- Microsoft Support: «Fix sound or audio problems in Windows»: [sayfa](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (kontrol edildi: 2026-12-15)

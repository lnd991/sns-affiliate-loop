---
layout: post
title: "Mikrofon tanınmadığında kontrol sırası — giriş yeri, izinler, uygulama ve sürücüyü sırayla ayırt etmek"
description: "Mikrofon tanınmadığında bağlantı ve giriş yerini, Windows'un mikrofon iznini, uygulama ve tarayıcı yetkisini, sürücüyle ve başka PC'de ayırt etmeyi bu sırayla doğrulama adımlarını Microsoft ile Google'ın resmî desteğinden düzenliyoruz."
category: device
translation_key: microphone-not-detected
lang: tr
permalink: /tr/2026/12/15/microphone-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52005.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

«Mikrofon tanınmıyor» derken listede hiç görünmemek, listede görünüp gösterge hareket etmemek, yalnızca belirli uygulamada kullanılamamak durumlarında bakılacak yer değişir. Yenileme kararından önce bağlantıyı, Windows iznini, uygulamayı ve sürücüyü sırayla ayırt ederseniz düzeltilebilir yeri bulursunuz. Microsoft ile Google'ın resmî desteğine uygun düzenliyoruz. 

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Mikrofon tanınmadığında bağlantı ve giriş yeri, Windows izni, uygulama ve tarayıcı, sürücü ve başka PC sırasıyla kontrol edilir">
<defs><marker id="arr-microphone-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Bağlantı · giriş yeri</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Windows izni</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Uygulama · tarayıcı</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Sürücü · başka PC</text>
</svg>
<figcaption>Soldan sağa doğru kontrol edin, sorunu bulduğunuz aşamada o yeri düzeltin.</figcaption>
</figure>

## Belirtileri dörde ayırın

Kendi durumunuzu şu tabloyla ayırın.

| Belirti | Şüpheleneceğiniz yer | Önce bakılacak |
| --- | --- | --- |
| Giriş aygıtları listesinde görünmüyor | Bağlantı · sürücü | Bağlantı noktası, kablo, Aygıt Yöneticisi |
| Listede görünüyor ama gösterge hareket etmiyor | Varsayılan giriş yeri · sessize alma | Giriş aygıtının seçimi ve ses düzeyi |
| Yalnızca belirli uygulamada kullanılamıyor | Uygulama ve tarayıcı yetkisi | Uygulama ayarları, site başına izinler |
| Başka PC'de kullanılabiliyor | PC tarafındaki ayarlar | Windows izni ve sürücü |

## Bağlantıyı ve giriş yerini doğrulayın

Önce mikrofonun doğru bağlı olup olmadığına bakın. USB hub kullanıyorsanız hub'ı çıkarıp PC gövdesindeki başka bir USB bağlantı noktasına doğrudan takın. 3.5mm sokette Microsoft'un yönergesindeki gibi pembe mikrofon girişi, yeşil ses çıkışıdır. USB-C dönüştürücü adaptörün sese uygun olup olmadığını da doğrulayın. Bluetooth mikrofonda eşleştirmeyi ve bağlantıyı gözden geçirin.

Sonra Windows'un giriş yerini doğrulayın. «Ayarlar» → «Sistem» → «Ses» → «Giriş» yolundan aygıtı seçip mikrofon testinde sesinizin göstergeye yansıyıp yansımadığına bakın. Yalnızca başka bir mikrofon seçilmiş olduğu için çözülen durumlar da olur. Bağlantı biçimi başına ayırt etme [kulaklık tanınmadığında kontrol sırası](/sns-affiliate-loop/tr/2026/12/15/headset-not-detected/) yazısından da yararlanır.

## Windows'un mikrofon iznini doğrulayın

Listede görünmüyorsa Windows iznine de şüpheyle bakın. Microsoft, güncellemeden sonra mikrofonun algılanmaması durumunda uygulamalara izin gerektiğini bildirir. «Ayarlar» → «Gizlilik ve güvenlik» → «Mikrofon» yolunda şu maddelerin açık olup olmadığını doğrulayın:

- «Mikrofon erişimi»
- «Uygulamaların mikrofona erişmesine izin ver»
- Kullanacağınız uygulamanın kendi anahtarı

Masaüstü uygulamaları listede görünmediğinden «Masaüstü uygulamalarının mikrofona erişmesine izin ver» ile denetlenir. Web kamerası gömülü mikrofonda aynı yerdeki «Kamera» izni de gerekebilir.

## Uygulamanın ve tarayıcının yetkisini doğrulayın

Windows tarafında izin verilmiş olsa da uygulama tarafında yetki yoksa kullanılamaz. Toplantı uygulamasının ayarında giriş hedefinin istediğiniz mikrofon olup olmadığına, sessize alınmış olup olmadığına bakın. Kulaklığın sessize alma düğmesini ve hizmet tarafındaki sessizi de kaldırın.

Toplantı hizmetini tarayıcıda kullanıyorsanız site başına izin de gerekir. Chrome'da «Ayarlar» → «Gizlilik ve güvenlik» → «Site ayarları» → «Mikrofon» yolundan ilgili sitenin iznini ve varsayılan mikrofonu doğrulayın. Microsoft Edge'de de Windows iznine ek olarak site başına izin gerekir. Yansımıyorsa tarayıcıyı ya da PC'yi yeniden başlatın. Uygulama tarafındaki giriş yerinin düşünce biçimi [kulaklığın mikrofonunun kullanılmaması](/sns-affiliate-loop/tr/2026/12/15/iteration-149-device-headset-mic-not-used/) yazısında da değinilir.

## Sürücüyle ve başka PC ile ayırt edin

Buraya kadar düzelmediyse sürücüyü yeniden kurun. Aygıt Yöneticisi'nde «Ses, görüntü ve oyun denetleyicileri»ni genişletip ses aygıtına sağ tıklayarak «Aygıtı kaldır»ı seçin. «Bu aygıt için sürücü yazılımını sil» kutusunu işaretleyip çalıştırın ve PC'yi yeniden başlatın. Yeniden kurulmazsa «Eylem» → «Donanım değişikliklerini tara» işlemini çalıştırıp «Sürücüyü güncelleştir»le güncel tutun.

Hâlâ olmuyorsa aynı mikrofonu başka bir PC'de deneyin. Başka PC'de tanınıyorsa sorun PC tarafındadır, hiçbir PC'de tanınmıyorsa sorun mikrofon tarafındadır. Denediğiniz adımları ve hata gösterimini üreticinin desteğine bildirip danışın. Yenileme öncesi kontrol [PC mikrofonunun kurulum öncesi kontrolü](/sns-affiliate-loop/tr/2026/12/11/pc-microphone-checklist/) yazısından da yararlanır.

## Özet

- Giriş listesinde görünmediğini mi, göründüğü hâlde göstergeyi oynatmadığını mı ayırt ederek bakılacak yeri seçin
- Hub'ı çıkarıp doğrudan bağlayın, pembe mikrofon soketini ve varsayılan giriş yerini doğrulayın
- Hem Windows iznine hem uygulama ve site başına izne bakın
- Sürücüyü yeniden kurup başka PC ve başka mikrofonla ayırt edin

## Kaynaklar

- Microsoft Destek «Fix microphone problems»: [sayfa](https://support.microsoft.com/en-us/windows/hardware/drivers/fix-microphone-problems) (kontrol edildi: 2026-12-15)
- Microsoft Destek «Windows camera, microphone, and privacy»: [sayfa](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (kontrol edildi: 2026-12-15)
- Microsoft Destek «Fix sound or audio problems in Windows»: [sayfa](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (kontrol edildi: 2026-12-15)
- Google Chrome Yardımı «Use your camera and microphone in Chrome»: [sayfa](https://support.google.com/chrome/answer/2693767) (kontrol edildi: 2026-12-15)

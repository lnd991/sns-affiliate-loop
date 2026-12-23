---
layout: post
title: "Fare algılanmadığında kontrol sırası — bağlantı, eşleştirme ve sürücüyü sırayla ayırt etmek"
description: "Fare tepki vermediğinde ya da algılanmadığında USB bağlantı noktası ile kablo, kablosuz eşleştirme, aygıt yöneticisi ve başka bilgisayarda ayırt etme sırasını Microsoft destek bilgilerine dayanarak düzenliyoruz."
category: device
translation_key: mouse-not-detected
lang: tr
permalink: /tr/2026/12/15/mouse-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56021.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=mouse%20not%20detected&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Fare tepki vermiyorsa neden farenin kendisi olmayabilir. Güç beslemesi, USB bağlantı noktası, hub, pil, eşleştirme, sürücüden herhangi birinde takılmış olabilir. Burada Microsoft destek bilgilerine dayanarak zahmeti az olandan başlayarak kontrol adımlarını düzenliyoruz.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Fare algılanmadığında bağlantı ve güç, eşleştirme, sürücü ve başka bilgisayarda kontrol sırasıyla incelenir">
<defs><marker id="arr-mouse-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Bağlantı ve güç</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Eşleştirme</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Sürücü</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Başka bilgisayarda kontrol</text>
</svg>
<figcaption>Soldan sağa kontrol edin, neden bulunduğu anda o yeri düzeltin.</figcaption>
</figure>

## Önce belirtiyi ayırın

Tek kelimeyle "algılanmıyor" denese de bakılacak yer belirtiye göre değişir.

| Belirti | Şüphelenilecek yer | İlk yapılacak |
| --- | --- | --- |
| Işık da yanmıyor | Güç beslemesi, kablo, pil | Başka bir noktaya doğrudan bağlayın, pili değiştirin |
| Işık yanıyor ama imleç çıkmıyor | Algılama, sürücü | Aygıt yöneticisine bakın |
| Yalnızca Bluetooth fare bağlanmıyor | Eşleştirme | Bir kez silin, yeniden ekleyin |
| Başka bilgisayarda çalışıyor | Bilgisayar tarafı | Bağlantı noktasını ve sürücüyü kontrol edin |

## Bağlantıyı ve gücü kontrol edin

Önce akım gelip gelmediğine ve USB aygıtı olarak alınıp alınmadığına bakın. Microsoft'un desteğinde de USB kablosunun çıkarılıp biraz beklenmesi ve sürücü serbest bırakıldıktan sonra yeniden takılması yöntemi anlatılıyor.

- Yaklaşık 10 saniye bekleyip yeniden takın
- Başka bir USB bağlantı noktasını (ön, arka, USB 2.0 ve 3.0) deneyin
- Hub'ı çıkarıp doğrudan bağlayın; hub kullanılacaksa güç beslemesini kontrol edin
- Kablodaki yıpranmaya, biten pile, eksik şarja, alt yüzdeki güç düğmesine ve sensördeki kire bakın

## Kablosuz bağlantıyı kontrol edin

Alıcıyı 10 saniye çıkarıp yeniden takın. Alt yüzde ya da alıcıda sıfırlama düğmesi varsa basın. Bluetooth için "Ayarlar > Bluetooth ve cihazlar" bölümünden açık olduğunu doğrulayın; listede görünmüyorsa aygıt algılamayı "Gelişmiş" konumuna getirin. Yine olmazsa "Aygıtı kaldır" deyip yeniden ekleyin. Bluetooth'un kendisinden şüpheleniyorsanız sorun gidermeyi çalıştırın ve adaptörün sürücüsünü güncelleyin.

## Aygıt yöneticisinde duruma bakın

İmleç çıkmıyorsa Başlat'a sağ tıklayıp aygıt yöneticisini açın; "Fare ve diğer işaretleme aygıtları", "İnsan Arabirim Aygıtları" ve "Evrensel Seri Veri Yolu denetleyicileri" bölümlerine bakın. Uyarı işaretli maddelerde "Aygıt durumu"ndaki kodu okuyun.

- Kod 10: Başlatılamıyor → sürücüyü güncelleyin
- Kod 28: Sürücü yüklü değil → silip yeniden taratın
- Kod 43: Sorun bildirdi ve durdu → yeniden kurun
- Kod 22: Devre dışı → etkinleştirin

Sürücüyü "Sürücüyü güncelleştir" ya da Windows Update ile güncelleyin; düzelmezse kaldırıp "Donanım değişiklikleri için tara" çalıştırın. USB aygıtlarının tümünde aynı belirti varsa [USB aygıtı algılanmıyor](/sns-affiliate-loop/tr/2026/12/15/usb-device-not-recognized/) yazısına önce bakın.

## Başka bilgisayar ve başka fareyle ayırt edin

Aynı fareyi başka bir bilgisayarda deneyin. Orada da çalışmıyorsa farenin kendisi, çalışıyorsa bilgisayar tarafıdır. Tersine başka bir fareyi şimdiki bilgisayarda deneyin; çalışırsa eski fare, çalışmazsa bilgisayar tarafı karar verilebilir. İmleç çıkıyor ama kesiliyor ya da atlıyorsa "Ayarlar > Bluetooth ve cihazlar > Fare" bölümünden imleç hızını ve "İşaretçi hassasiyetini artır" seçeneğini kontrol edin, ayrıntı için [fare kesiliyor yazısına](/sns-affiliate-loop/tr/2026/12/15/mouse-disconnects/) bakın. Klavye de tepki vermiyorsa klavye algılanmıyor yazısına birlikte bakın.

## Özet

- Güç beslemesini ve USB bağlantısını önce inceleyin, bağlantı noktası, hub'sız ve pil sırasını deneyin
- Kablosuzda alıcıyı yeniden takma, sıfırlama ve yeniden eşleştirme işlemlerine bakın
- Aygıt yöneticisinin kodlarıyla sürücü mü devre dışı mı olduğunu belirleyin
- Başka bilgisayar ve başka fareyle karşılaştırıp cihaz mı bilgisayar mı olduğunu ayırın
- Başvurmadan önce belirtiyi, denediklerinizi ve hata kodlarını not edin

İlgili okumalar için, [mikrofon algılanmadığında kontrol sırası](/sns-affiliate-loop/tr/2026/12/15/microphone-not-detected/) yazısına da bakabilirsiniz.

## Kaynaklar

- Microsoft Destek «Mouse and keyboard problems in Windows»: [sayfa](https://support.microsoft.com/en-us/windows/hardware/input-devices/mouse-and-keyboard-problems-in-windows) (kontrol edildi: 2026-12-15)
- Microsoft Destek «Change mouse settings»: [sayfa](https://support.microsoft.com/en-us/windows/hardware/input-devices/change-mouse-settings) (kontrol edildi: 2026-12-15)
- Microsoft Destek «Error codes in Device Manager in Windows»: [sayfa](https://support.microsoft.com/en-us/windows/hardware/drivers/error-codes-in-device-manager-in-windows) (kontrol edildi: 2026-12-15)
- Microsoft Destek «Fix Bluetooth problems in Windows»: [sayfa](https://support.microsoft.com/en-us/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows) (kontrol edildi: 2026-12-15)

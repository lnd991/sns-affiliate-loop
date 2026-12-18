---
layout: post
title: "Monitörde «sinyal yok» yazdığında sorunu ayırma adımları"
description: "Monitöre sinyal gelmediğinde güç, giriş seçimi, kablo, bağlantı noktası, PC tarafındaki ayarlar ve monitör gövdesini sırayla kontrol edip sorunun monitörde mi PC'de mi olduğunu ayırma adımlarını özetliyoruz."
category: device
translation_key: iteration-145-device-monitor-no-signal
lang: tr
permalink: /tr/2026/12/15/iteration-145-device-monitor-no-signal/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51001.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%A2%E3%83%8B%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Bu makale satış ortaklığı reklamı (ürün bağlantıları) içerir.

«Sinyal yok», «No Signal», «HDMI kablosunu kontrol edin»... Monitörde bu ifade görünse de monitörün kendisi bozuk olmayabilir. Güç, giriş seçimi, kablo, PC tarafındaki ayarlardan birinde görüntü sinyali ulaşmıyor olabilir. Burada, üreticilerin destek bilgilerine dayanarak kontrol sırasını özetliyoruz.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Sinyal yok ayrımı: güç, giriş seçimi, kablo, başka cihazla kontrol, Windows ayarları sırasıyla yapılır">
<defs><marker id="arr145" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Güç / lamba</text>
<path d="M155 75H165" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr145)"/>
<rect x="170" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="240" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Giriş seçimi</text>
<path d="M315 75H325" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr145)"/>
<rect x="330" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="400" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Kablo / bağlantı noktası</text>
<path d="M475 75H485" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr145)"/>
<rect x="490" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="560" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Başka cihazla dene</text>
<path d="M635 75H645" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr145)"/>
<rect x="650" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="720" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Windows ayarları</text>
</svg>
<figcaption>Görüntü yoksa, önceki adımdan başlayarak sırayla kontrol edin ve sorunu bulduğunuz adımda müdahale edin.</figcaption>
</figure>

## Gösterilen mesajı ve gücü kontrol edin

Önce monitörde görünen ifadeyi okuyun. «Sinyal yok» görüntü sinyalinin ulaşmadığını, «HDMI kablosunu kontrol edin» bağlantının kendisinden şüphelenildiğini gösterir. Her ikisi de gücün açık olduğu varsayımıyla gösterilen mesajlardır, bu yüzden önce güç çevresine bakın.

Dell destek bilgilerine göre, güç düğmesi gibi gösterge ışığı yanmıyorsa güç sorunundan şüphelenilir. Monitörün çalışan bir prize takılı olduğunu kontrol edin, güç kablosunu çekip birkaç dakika bekledikten sonra yeniden takın; böylece güç çevresinin durumu sıfırlanır. Microsoft destek bilgilerinde de monitörün bağlı, güce bağlı ve açık olduğunun kontrol edilmesi istenir.

## Giriş seçimini, kabloyu ve bağlantı noktasını kontrol edin

Ardından monitörün giriş seçiminin gerçekten kablonun takılı olduğu bağlantı noktasıyla eşleşip eşleşmediğine bakın. HDMI 2'ye takılıyken monitör tarafı HDMI 1'de kalırsa sinyal gösterilmez.

Kablonun iki ucunu bir kez çıkarıp yeniden takın, konnektörde bükülme veya kılıfta hasar olup olmadığını kontrol edin. Başka bir kablo ile değiştirip görüntü geliyorsa, sorunun eski kabloda olduğu anlaşılır. Masaüstü PC'lerde anakart tarafına değil, ekran kartının görüntü çıkışına takılı olduğunu da kontrol edin. Birden çok görüntü çıkışı varsa başka bir çıkışı da deneyin.

Kablolar dağınıksa [kablo düzeni makalesi](/sns-affiliate-loop/tr/2026/12/09/iteration-085-home-office-cable-management/) de faydalı olur.

## Monitör tarafı mı PC tarafı mı ayırın

Kabloyu değiştirseniz de görüntü gelmiyorsa, sorunun monitörde mi PC'de mi olduğunu ayırın. Monitörü başka bir PC'ye bağlayın, başka bir monitörü aynı PC'ye bağlayın; iki yönlü kontrol edin.

Microsoft destek bilgilerinde de harici monitörün başka bir sistemde kullanılmasıyla monitör tarafı ile PC tarafının ayrılabileceği belirtilir. Dell destek bilgilerinde, monitör başka bir bilgisayara bağlandığında görüntü geliyorsa bilgisayarın ekran kartı tarafı, gelmiyorsa monitörün kendi testi yapılır. Görüntü yoksa, onarım için desteğe danışılması önerilir.

Ayrım yapmadan önce dock, dongle, adaptör gibi çevre birimlerini bir süre çıkarmak çakışma olasılığını azaltır. Görüntü titriyorsa veya çizgiler çıkıyorsa, ekran titremesini ayırma makalesi de birlikte kontrol edilebilir.

## Windows tarafındaki ayarları kontrol edin

PC çalışıyor ama görüntü yoksa Windows tarafını da kontrol edin. Windows tuşu + P ile «Genişlet» seçili mi bakın. Çünkü yalnızca ikinci ekrana çıkış veriliyor olabilir.

Windows tuşu + Ctrl + Shift + B ile ekran kartı sürücüsü bazen sıfırlanabilir. Değişiklik olmazsa yeniden başlatın; olmazsa ekran sürücüsünü geri alma veya yeniden yüklemeyi düşünün. Aygıt Yöneticisi'ndeki «Görüntü bağdaştırıcıları» altında üretici ve adı kontrol edilebilir.

Ekran ayarlarını gözden geçirirken yenileme hızı ayarı makalesi de faydalı olur. Güvenli modda başlatınca görüntü geliyorsa, arka planda çalışan programlar veya sürücü sorunun kaynağı olabilir.

## Monitör ayarlarını sıfırlama ve buna rağmen düzelmezse

Monitörün parlaklığı en düşükteyse, güç açık olsa bile görüntü yok gibi görünebilir. Dell destek bilgilerinde parlaklığı en yükseğe alma, OSD menüsünden fabrika ayarlarına sıfırlama, fiziksel hasar olup olmadığını kontrol etme gibi adımlar anlatılır.

Belirtiler devam ederse, model numarasını, gösterilen mesajı, bağlantı yöntemini ve ne zaman başladığını not edip üreticiye danışın. Garanti süresi ve onarım kanalları resmi destek sayfasından kontrol edilir.

## Özet

- «Sinyal yok» arıza anlamına gelmez; güç, giriş seçimi, kablo, PC ayarlarından biri nedeniyle sinyal ulaşmıyordur
- Güç lambası, giriş seçimi, kablonun yeniden takılması ve değiştirilmesi, başka bağlantı noktası sırasıyla kontrol edin
- Başka bir monitör ve PC ile deneyerek monitör tarafı ile PC tarafını ayırın
- Windows genişletilmiş görüntü ve sürücü sıfırlama, parlaklık ve fabrika ayarlarını kontrol edin; düzelmezse model numarası ve belirtileri kaydedip danışın

## Kaynaklar

- Microsoft «Windows'ta harici monitör bağlantısı sorunlarını giderme»: [sayfa](https://support.microsoft.com/ja-jp/windows/hardware/display-graphics/troubleshoot-external-monitor-connections-in-windows) (kontrol edildi: 2026-12-15)
- Microsoft «Windows'ta boş ekran sorunlarını giderme»: [sayfa](https://support.microsoft.com/ja-jp/windows/hardware/display-graphics/troubleshooting-blank-screens-in-windows) (kontrol edildi: 2026-12-15)
- Dell «Dell marka monitörlerde ekran veya görüntü sorunlarının nasıl giderileceği»: [sayfa](https://www.dell.com/support/kbdoc/ja-jp/000132354) (kontrol edildi: 2026-12-15)
- Dell «Bilgisayarın gücü açılıyor ama görüntü gelmiyor: ekran sorunlarını giderme»: [sayfa](https://www.dell.com/support/contents/ja-jp/article/product-support/self-support-knowledgebase/monitor-screen-video/monitors-and-screens) (kontrol edildi: 2026-12-15)

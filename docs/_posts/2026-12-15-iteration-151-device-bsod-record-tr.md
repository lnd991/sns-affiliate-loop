---
layout: post
title: "Mavi ekran çıktığında kayıt tutma yöntemi"
description: "Mavi ekran (hata denetimi / durdurma kodu hatası) çıktığında yapılacaklar: ekrandaki bilgileri, olay günlüğünü ve döküm dosyasını saklayıp nedeni daraltmak için nasıl kullanacağınızı düzenliyoruz."
category: device
translation_key: iteration-151-device-bsod-record
lang: tr
permalink: /tr/2026/12/15/iteration-151-device-bsod-record/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51007.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIGBC+DXB04Y+4U56+5ZMCH"
affiliate_advertiser: "PC WRAP"
---

Bu makale satış ortaklığı reklamı (ürün bağlantıları) içerir.

Mavi ekran, Windows'un güvenli bir şekilde çalışmaya devam edemeyeceğine karar verip işlemi durdurduğunda gösterdiği «hata denetimi (durdurma kodu hatası)» ekranıdır. Çoğu durumda yeniden başlatma normal kullanıma döndürür, ancak aynı durdurma kodu tekrarlanıyorsa kayıt tutmak nedeni daraltmaya yardımcı olur. Burada ekran çıktıktan hemen sonra saklanmaya değer bilgileri, bunların nerede tutulduğunu ve nasıl kullanılacağını ele alıyoruz.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Mavi ekran çıktığında ekranı fotoğraflayın, durdurma kodunu not edin, dökümü ve günlükleri kaydedin, sonra aramaya veya yardım istemeye geçin">
<defs><marker id="arr151" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Fotoğraf</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Durdurma kodu</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Döküm ve günlük</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Ara / danış</text>
</svg>
<figcaption>Yeniden başlatmadan önce ekranı fotoğraflayın, durdurma kodunu not edin, dökümü ve günlükleri kaydedin; ardından aramaya veya yardım istemeye geçin.</figcaption>
</figure>

## Önce ekrandaki bilgilere bakın

Durdurma kodu ekranının alt kısmında `PAGE_FAULT_IN_NONPAGED_AREA` veya `MEMORY_MANAGEMENT` gibi bir durdurma kodu ve çalışmakta olan modülün adı gösterilebilir. Ekranı akıllı telefonla fotoğraflamak yeterlidir. Meydana geldiği tarih-saat ve hemen öncesinde ne yaptığınızı da not etmek sonraki ayırmaya yardımcı olur.

- Durdurma kodu (İngilizce kod adı ve `0x...` biçimindeki sayı)
- Gösteriliyorsa modül adı (ör. `birsey.sys`)
- Meydana geldiği tarih-saat ve hemen öncesinde yaptığınız işlem (güncelleme, donanım bağlama / çıkarma, yazılım yükleme)
- Yeniden başlatmadan sonra aynı belirti sürüyor mu, yoksa ilkinde düzeldi mi

Microsoft, sürüme göre ekranın renginin ve görünümünün değiştiğini, örneğin Windows 11 24H2 ve sonrasında ekranın siyahlaştığını açıklar. Görünüm farklı olsa da durdurma kodu olarak aynı şekilde ele alınır.

## Otomatik yeniden başlatmayı durdurup döküm tutun

Durdurmadan hemen sonra PC yeniden başlarsa ekranı görmeye zaman kalmaz. Önce «Gelişmiş sistem ayarları» açılır; **Sistem Özellikleri → Gelişmiş → Başlangıç ve kurtarma → Ayarlar** yoluna gidilir ve **Hata ayıklama bilgisi yazımı** **Otomatik bellek dökümü** yapılır. Microsoft'un adımlarına göre, değişikliğin geçerli olması için ayardan sonra yeniden başlatılır.

Döküm dosyasının saklama yeri türe göre değişir.

| Döküm türü | Saklama yeri |
| --- | --- |
| Küçük bellek dökümü (256 KB) | `%SystemRoot%\Minidump` |
| Çekirdek bellek dökümü | `%SystemRoot%\MEMORY.DMP` |
| Tam bellek dökümü | `%SystemRoot%\MEMORY.DMP` |
| Otomatik bellek dökümü | `%SystemRoot%\MEMORY.DMP` |

Döküm, nedeni araştırmak için malzemedir ancak disk alanı kullanır. Boş disk alanı azsa, önce PC disk alanı temizleme rehberini izleyerek yer açmak rahatlatıcı olur.

## Olay günlüğüyle tarih-saati belirleyin

Yeniden başlattıktan sonra Olay Görüntüleyicisi'nde «Windows Günlükleri → Sistem» açılır ve durdurmanın gerçekleştiği tarih-saat civarındaki kritik hatalara bakılır. Microsoft da sorun giderme aşamasında ilk adım olarak olay günlüğündeki durdurma kodunun kontrol edildiğini belirtir. Ekranı fotoğraflamayı kaçırdıysanız buradan durdurma koduna dair ipucu bulabilirsiniz.

## Tekrarlarsa ayırma sırası

Kayıtlar tamamlandıktan sonra Microsoft'un verdiği temel adımlarla neden daraltılır.

1. Hemen öncesinde eklediğiniz donanım varsa çıkarıp yeniden başlatın
2. Başlamıyorsa güvenli modda başlatın
3. Aygıt yöneticisinde «!» işareti olan donanımlara bakın, sürücülerini güncelleyin
4. Disk alanı açın (Microsoft %10-15 aralığını önerir)
5. Windows Update'i uygulayın
6. İyileşmezse sistem geri yükleme gibi kurtarma seçeneklerini kullanın

Microsoft'un analizine göre durdurma hatalarının yaklaşık %70'i üçüncü taraf sürücülerden, yaklaşık %10'u donanımdan, yaklaşık %5'i Microsoft'un kendi kodundan kaynaklanır; kalan yaklaşık %15'i ise bellek bozulması nedeniyle çözümlenemez. Yani kayıtlar nedeni her zaman kesin olarak belirlemez. Güncelleme kontrolü için [evden çalışma PC bakımı makalesine](/sns-affiliate-loop/tr/2026/12/09/iteration-079-home-office-pc-maintenance/) de bakabilirsiniz.

## Kayıt notu şablonu

Aşağıdaki maddeleri bir nota eklemek, arama yapmayı veya desteğe başvurmayı kolaylaştırır.

- Meydana geldiği tarih-saat ve o anda kullandığınız yazılım
- Durdurma kodu ve modül adı (ekranın fotoğrafı varsa ekleyin)
- Hemen öncesinde yaptığınız işlem (güncelleme, çevre birimi bağlama / çıkarma, ayar değişikliği)
- Döküm dosyasının adı ve saklama yeri
- Denediğiniz işlemler ve ardından görülen belirtiler

Gücün kesilmesi veya yeniden başlatma normal görünmüyorsa güç kaynağı ve kabloları da paralel olarak kontrol edin. Kontrol maddeleri [evden çalışma güç ve kablolama makalesinde](/sns-affiliate-loop/tr/2026/12/09/iteration-083-home-office-power/) toplanmıştır. Ayrıca çalışma verilerinizi korumak için belirtiler sakinleştiğinde [yedekleme makalesine](/sns-affiliate-loop/tr/2026/12/09/iteration-081-home-office-backup/) bakarak yedek almanız güvenli olur.

## Özet

- Durdurma kodu ekranını, tarih-saati ve hemen öncesindeki işlemi fotoğraflayıp not alın
- Otomatik yeniden başlatmayı durdurun, `MEMORY.DMP` veya `Minidump` dökümünü tutun
- Olay günlüğünü ve kayıt notunu birlikte tutup sürücü · donanım · disk alanı sırasıyla ayırın

## Kaynaklar

- Microsoft Destek «Windows'ta beklenmedik yeniden başlatma ve durdurma kodu hatalarını giderme»: [sayfa](https://support.microsoft.com/windows/resolving-blue-screen-errors-in-windows-60b01860-58f2-be66-7516-5c45a66ae3c6) (kontrol edildi: 2026-12-15)
- Microsoft Learn «Durdurma kodu hatası veya hata denetimi sorun giderme - Windows Client»: [sayfa](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/stop-code-error-troubleshooting) (kontrol edildi: 2026-12-15)
- Microsoft Learn «Hata Denetimi Kodu Başvurusu - Windows sürücüleri»: [sayfa](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/bug-check-code-reference2) (kontrol edildi: 2026-12-15)

---
layout: post
title: "Yönlendiricinin ayarını gözden geçirmek — düzenli denetimde tutulacak ve silinecek ayarları düzenlemek"
description: "Yönlendiricinin ayarını düzenli gözden geçirmede mevcut durumun kaydı, öncelikli kontrol kalemleri, Wi-Fi ve ağın bütün ayarları, kullanılmayan işlevlerin düzenlenmesi ve değiştirilmemesi gereken yerleri sırayla toplayacağız."
category: network
translation_key: router-settings-review
lang: tr
permalink: /tr/2026/12/15/router-settings-review/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52081.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Yönlendirici, kurulduğu andaki ayarıyla yıllarca kullanılmaya bırakılabilir. Taşınma, hat değişikliği, uç cihazların yenilenmesi, misafir Wi-Fi eklenmesi üst üste gelince yönetim ekranında «bugün hâlâ gerekli ayarlar» ile «eski kalıntılar» karışır. Gözden geçirme, tüm ayarları değiştirmek değil; mevcut durumu kaydedip önceliği yüksek kalemden birer birer kontrol etmektir. Yönetim ekranının temelleri, yönlendirici yönetim ekranı kontrol listesi; değişiklik öncesi kayıt, yönlendirici ayar yedekleme kontrol listesi; denetim görüşleri için ev Wi-Fi güvenlik denetimi kontrol listesine bakın.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Yönlendirici ayarının gözden geçirilmesi kayıt, öncelikli kalemler, Wi-Fi, bütün ayarlar ve kayıt güncellemesi sırayla ilerler">
<defs><marker id="arr-router-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="78" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Kayıt</text>
<path d="M153 75H183" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-settings-review)"/>
<rect x="188" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="258" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Öncelikli kalemler</text>
<path d="M333 75H363" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-settings-review)"/>
<rect x="368" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="438" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Wi-Fi</text>
<path d="M513 75H543" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-settings-review)"/>
<rect x="548" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="618" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Bütün ayarlar</text>
<path d="M693 75H723" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-settings-review)"/>
<rect x="728" y="45" width="64" height="60" rx="10" fill="#312e81"/>
<text x="760" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Kayıt</text>
</svg>
<figcaption>Değiştirmeden önce kaydedin, önceliği yüksek kalemden ilerleyin, bitince kaydı güncelleyin.</figcaption>
</figure>

## Gözden geçirmeden önce «bugünkü ayar» bırakılır

Önce yönetim ekranına girip SSID, şifreleme yöntemi, DHCP, port açma, uzaktan yönetim gibi ana ekranları ekran görüntüsü ya da ayar dışa aktarımıyla bırakın. Apple'ın destek sayfası da ayarı değiştirmeden önce yedek almayı önerir. «Değişen gün, gerekçe, eski değer» not ederseniz bağlantı koptuğunda geri dönme kararı hızlanır. Çalışma, ayar değişikliği sırasında kopması zor olan kablolu LAN'lı bilgisayardan yapılır, bu daha güvenlidir.

## Önceliği yüksek kalemden bakılır

İçişleri Bakanlığı'nın (Soumu-sho) ev kullanıcılarına Wi-Fi açıklaması, şifrelemenin «WPA2 veya WPA3» olması, üçüncü kişilerin tahmin edemeyeceği parola, destek süresi içindeki yönlendirici, en güncel aygıt yazılımı ve yönlendirici ayarlarının düzenli kontrolü noktalarını sıralar. Bu beş nokta, her gözden geçirmede önce kontrol edilir.

Özellikle destek süresi gözden kaçan kalem. Üreticinin destek sayfasında model numarası ve bitiş tarihini kontrol edin; bitmişse ayar gözden geçirmesinden önce değiştirmeyi düşünün. Aygıt yazılımında otomatik güncelleme varsa açın, elle ise güncellemeden sonra yeniden başlatma gerekip gerekmediğini kılavuzdan kontrol edin.

## Wi-Fi ayarını birer birer kontrol edin

SSID, ilk değer ve «linksys», «buffalo» gibi genel adlardan kaçınıp size özgü bir ad olsun. Apple, desteklenen bütün bantlarda aynı ad kullanılmasını önerir. Ağı gizlemek ne çevreden bulunmasını engeller ne de güvenliği artırır; kapalı bırakılır. MAC adresi kısıtlaması da MAC adresi taklit edilebildiğinden şifrelemenin yerine geçmez.

Şifrelemede WPA3 Personal ilk adaydır, eski uç cihaz varsa WPA2/WPA3 Transitional seçilir. WEP ya da TKIP içeren ayar kalıntısı kalmadığını da kontrol edin. 2,4 GHz bandının kanal genişliği 20 MHz, kanal otomatik olsun; böylece girişimden daha az etkilenir.

## Ağın bütün ayarları ve kalan işlevler düzenlenir

| Ayar kalemi | Gözden geçirme görüşü | Karar örneği |
| --- | --- | --- |
| DHCP sunucusu | Modem ile yönlendiricinin ikisi mi atıyor | Yalnızca biri açık |
| NAT | Çift NAT olmuş mu | Yalnızca yönlendirici tek açık |
| DNS | Varsayılan mı, kendiniz mi belirlediniz | Gerekçe yoksa varsayılan. Değişecekse değeri kaydedin |
| Uzaktan yönetim | Dışarıdan yönetme planı var mı | Kullanmıyorsanız kapalı |
| UPnP ve port açma | Neden açıldığını açıklayabiliyor musunuz | Kullanılmayanlar kapatılır |
| Misafir SSID | Bugün hâlâ misafir için mi | Kullanılmıyorsa durdurulur |

Eski oyun konsolları ve eski uygulamalar için açılan portlar, o cihaz elden çıktıktan sonra da kalır. Ne için olduğunu açıklayamadığınız ayarlardan kapatmaya başlayın. Öte yandan, hikari telefon ya da internet sağlayıcısının belirlediği gibi, dokununca telefonun ya da hattın çalışmayacağı kalemler vardır. Kılavuzda «değiştirmeyin» yazan ayarlar kalır.

## Gözden geçirme sıklığı ve değişiklik sonrası kontrol

Ölçü, altı ayda bir; buna ek olarak taşınma, hat değişikliği ve yönlendirici değişiminden hemen sonra, ailedeki uç cihazlar çoğaldığında. Değişiklik bir seferde tek yapılır, her seferinde bilgisayar ve telefonda bağlantı, web toplantısı ve video oynatma kontrol edilir. Bağlanamıyorsanız Microsoft'un açıkladığı gibi modem ve yönlendirici sırayla yeniden başlatılır. Kablolu bağlantıyla ayrıştırıp önceki ayara dönersiniz.

## Özet

- Gözden geçirme değişiklik değildir, ekran kaydı ve ayar yedeğiyle başlar
- Şifreleme, parola, destek süresi, aygıt yazılımı ve düzenli kontrol beş noktası önceliklidir
- SSID, şifreleme, kanal genişliği gibi Wi-Fi kalemleri birer birer kontrol edilir
- Port açma ve UPnP gibi açıklanamayan ayarlar düzenlenir, dokunulmayacaklar kalır
- Değişiklik bir seferde tek, bağlantı kontrolü ve kaydın güncellenmesine kadar yapılır

Birlikte okunabilecekler: [DNS ayarını gözden geçirme — evdeki ad çözümlemesini denetleme maddeleri ve geri alma yöntemi](/sns-affiliate-loop/tr/2026/12/15/dns-settings-review/), VPN ayarını gözden geçirme — bağlantı hedefi, kimlik doğrulama, iletişim kapsamı ve ad çözümlemesini sırayla denetlemek

## Kaynaklar

- İçişleri Bakanlığı (Soumu-sho) «Kablosuz LAN (Wi-Fi) güvenli kullanımı (güvenliğin sağlanması) hakkında»: [sayfa](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (kontrol edildi: 2026-12-15)
- Apple Desteği «Recommended settings for Wi-Fi routers and access points»: [sayfa](https://support.apple.com/en-us/102766) (kontrol edildi: 2026-12-15)
- Microsoft Desteği «Fix Wi-Fi connection issues in Windows»: [sayfa](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (kontrol edildi: 2026-12-15)

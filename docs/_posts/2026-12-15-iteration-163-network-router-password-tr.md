---
layout: post
title: "Yönlendirici yönetim şifresini değiştirme — ilk değerden değişiklik prosedürü"
description: "Yönlendirici yönetim sayfasına giriş yapıp, yönetim şifresinin ilk değerden değiştirilmesi prosedürü düzenlenir. Değişiklikten önceki hazırlıklar, şifre seçimi, değişiklikten sonraki kontrol, erişilemezlik durumunda yapılması gerekenler açıklanır."
category: network
translation_key: iteration-163-network-router-password
lang: tr
permalink: /tr/2026/12/15/iteration-163-network-router-password/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51019.svg
---

Yönlendirici yönetim sayfası, Wi-Fi veya güvenlik duvarı gibi ev ağının ayarlarının tek bir giriste değiştirilebileceği giriş noktasıdır. İlk şifrenin kalmasıyla, açıklama kitabında veya gövde etiketindeki değeri kullanarak üçüncü bir kişi ayarları değiştirebilir. Burada, değişiklikten önceki hazırlık, değişiklik prosedürü, değişiklikten sonraki denetim, erişilemezlik durumunda yapılması gerekenler düzenlenir. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

## Yönetim şifresinin değişmesinin nedeni

Yönetim sayfasına giriş yapıldığında, Wi-Fi şifresi, dış bağlantı, DNS, yazılım güncellemesi gibi ev ağının hemen her ayarı değiştirilebilir. İlk kullanıcı adı ve şifre, kılavuzda veya cihaz gövdesinin etiketinde yazıyor, aynı modelden olanlarca tahmin edilebilir.

Japonya İçişleri Bakanlığı'nın ev Wi-Fi kullanıcıları için kılavuzunda, tahmin edilmesi zor bir şifre seçmek, yönlendirici ayarlarının düzenli olarak kontrol edilmesi noktalarına işaret edilmiştir. IPA'nın «Ağ bağlantılı ürünlerin güvenli seçimi ve kullanımı kılavuzu - detaylı sürüm»'nde de, hesap ayarı olan ürünlerin satın aldıktan sonra hemen değiştirilmesi gösterilmiştir. Wi-Fi şifresi ile yönetim şifresi farklı şeylerdir, ayrı değerler seçilir. Wi-Fi şifresinin değişikliği [Wi-Fi şifresi değişikliğinden önceki ve sonrasındaki kontrol listesi](/sns-affiliate-loop/2026/12/12/wifi-password-change-checklist/), günlük ayarlar [ev Wi-Fi güvenliğinin ayarlanması](/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/) ile ilişkilendirilebilir.

## Değişiklikten önce kontrol edilecekler

İşlemden önce aşağıdaki bilgiler not alınır. Wi-Fi kesilirse devam edebilmek için, mümkünse kablolu LAN bağlantısı ile bilgisayar kullanılır.

| Kontrol edilecekler | Neden |
| --- | --- |
| Yönetim sayfasının adresi | 192.168.0.1 gibi bir IP adresi veya üreticinin sağladığı URL. Kılavuz veya gövde etiketinde yazılı |
| Mevcut kullanıcı adı ve şifre | Girişe gerekli. Yeni değerle ayrı olarak tutulur |
| Wi-Fi'nin SSID ve şifresi | Yönetim şifresinden farklıdır. Bağlantı kopması durumunda kontrol için kullanılır |
| Ayarlık yedekleme | Varsa, değişiklikten önce alınabilir |
| Sıfırlama düğmesinin konumu | Erişilemezlik durumunda son çare olarak |

## Yönetim sayfası üzerinden değişiklik

Makine veya modeline göre ekranın adı veya yerleşimi değişiklik gösterir. Aşağıda genel bir akış açıklanmıştır, üreticinin destek sayfasına göre okunabilir.

1. LAN kablosu veya kararlı Wi-Fi ile bilgisayar yönlendiriciye bağlanır.
2. Tarayıcıda yönetim sayfasının adresi açılır.
3. Mevcut kullanıcı adı ve şifre ile giriş yapılır.
4. «Yönetici şifresi», «Giriş şifresi» veya «Sistem yönetimi» gibi bir bölüm açılır.
5. Yeni şifre seçilir, onay alanıyla birlikte yazılır ve kaydedilir.
6. Otomatik olarak çıkış yapılır, yeni şifre ile tekrar giriş yapılır.

Kaydedildikten sonra değişikliğin yansıtılması birkaç saniye sürebilir. Sayfa açılmazsa cihazı kapatmamanız gerekir.

## Şifrenin seçimi

IPA şifreyi «uzun, karmaşık, farklı» olmasını önerir. Bu yönetim şifresi için de aynıdır:

- 12 karakter üzerinde hedeflenir, uzun olduğu kadar tahmin edilmesi zor
- Diğer hizmet veya Wi-Fi şifresi ile aynı kullanılmamalıdır
- admin, şifre, doğum günü, adres gibi kolay tahmin edilebilecek değerlerden kaçınırılır
- Şifre yönetim programıyla saklanır, kağıtla yazılıyorsa kilitli bir yerde tutulur

Aile arasında paylaşılacaksa, kimlerin erişeceği ve nasıl paylaşılacağı da kararlaştırılır.

## Değişiklikten sonra denetim, erişilemezlik durumunda

Değişiklikten sonra, yeni şifre ile tekrar giriş yapıldığına bakılır. Wi-Fi'nin SSID ve şifresinin değişmediği (yönetim şifresi allein değiştiyse) de kontrol edilir. Yedekleme değişiklikten sonra yeniden alınır.

Giriş yapılamıyorsa, önce büyük harf · küçük harf, tam · yarım genişlik, giriş modu kontrol edilir. Hala girilemiyorsa, ilk değer denenir. Son çare olarak sıfırlama düğmesiyle başlatılabilir. Başlatıldığında Wi-Fi dahil tüm ayarlar ilk değere döner, yeniden yapılandırma gerekir. Yedekleme varsa önceki duruma dönülebilir, ancak giriş yapılamıyorsa geri yüklenemeyebilir. Uygulama satın önce kılavuzda yöntemin kontrol edilmesi gerekir.

## Özet

- Yönetim şifresi ilk değerden değiştirilir, Wi-Fi şifresi ile birlikte
- Değişiklik önce yönetim sayfası adresi, giriş bilgisi, Wi-Fi ayarı, yedekleme, sıfırlama düğmesinin konumu not alınır
- Değişiklikten sonra tekrar giriş yapılır, yedekleme ve şifre saklama yapılır
- Giriş yapılamıyorsa, büyük/küçük harf ve giriş modu kontrol edilir, son çare sıfırlama düğmesi

## Kaynaklar

- Japonya İçişleri Bakanlığı «Kablosuz LAN (Wi-Fi) Güvenli Kullanımı (Güvenlik Sağlaması) Hakkında»: [sayfa](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (kontrol edildi: 2026-12-15)
- IPA «Yanlış Girişe Karşı Önlem Özel Sayfası»: [sayfa](https://www.ipa.go.jp/security/anshin/measures/account_security.html) (kontrol edildi: 2026-12-15)
- IPA «Ağ Bağlantılı Ürünlerin Güvenli Seçimi ve Kullanım Kılavuzu - Detaylı Sürüm»: [sayfa](https://www.ipa.go.jp/security/guide/vuln/forconsumer.html) (kontrol edildi: 2026-12-15)

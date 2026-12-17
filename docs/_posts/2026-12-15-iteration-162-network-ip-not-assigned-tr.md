---
layout: post
title: "IP adresi alınamıyor olduğunda bölünme prosedürü"
description: "169.254 ile başlayan bir adres verildiğinde, bağlantı · yönlendiricinin DHCP · uç cihaz ayarları sırasıyla bölüp sebebe doğru inen prosedür düzenlenir."
category: network
translation_key: iteration-162-network-ip-not-assigned
lang: tr
permalink: /tr/2026/12/15/iteration-162-network-ip-not-assigned/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51018.svg
---

Evde çalışırken web toplantısına girmeye çalıştığınızda «İnternet yok» ve bağlantı bilgilerine baktığınızda 169.254 ile başlayan bir adres verildiği görünebilir. Microsoft destek bilgilerine göre, 169.254.x.x, DHCP'den adres alınamadığında uç cihazın aynı bağlantı içindeki diğer cihazlarla sınırlı iletişim kurabilmesi için kendine verdiği «link-local adres»dir (RFC 3927). Bu adres, aynı ağ içindeki cihazlar arası sınırlı iletişim için kullanılabilir ancak yönlendiriciyi aşan iletişim için uygun değildir, dolayısıyla internete çıkılamaz. DHCP, uç cihazın isteğine sunucu tarafından yanıt verip adres vb. sağlama mekanizmasıdır (RFC 2131). Bu nedenle önce iletişimin ulaştığına bakılır. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

## 169.254 ile başlayan adres «alınamadı» işaretidir

169.254/16, DHCP'den adres alınamayan uç cihazın, aynı bağlantı içindeki diğer cihazlarla sınırlı iletişim kurabilmesi için kendine verilen «link-local adres»dir (RFC 3927). Aynı ağ içindeki cihazlar arası sınırlı iletişim için kullanılabilir ancak yönlendiriciyi aşan iletişim için uygun değildir, dolayısıyla internete çıkılamaz. Bu nedenle bu adres «bozukluk olduğunu kesin kanıtlamıyor, DHCP sunucusundan yanıt alınamadığı» işaretidir. DHCP, uç cihazın isteğine sunucunun yanıt verip adres vb. sağlama işlemidir (RFC 2131). Önce bu iletişimin ulaştığına bakılır.

## Önce uç cihazın görüntüsünü ve bağlantısını kontrol edin

- Wi-Fi ise, doğru SSID'e bağlandığına (komşu odadaki SSID veya konuk ağına bağlanılmamış) bakılır
- Kablolu ise, kablonun PC ve yönlendiricinin LAN portuna takıldığı, bağlantı lambasının yakıkça bağlı olduğu
- Uç cihaz modu veya Wi-Fi'nin açık olduğu,VPN'nin bağlantısı bırakılmamış olduğu

Windows'ta, komut istemcisinde `ipconfig` çalıştırılır, kullanılan bağlantının «IPv4 adresi» ve «Varsayılan ağ geçidi» görüntülenir. 169.254 ile başlıyor ve ağ geçidi boşsa, adres alınamamış demektir.

## Yönlendiricinin DHCP'yi kontrol edin

Yönlendiricinin yönetim sayfasına giriş yapılır, DHCP sunucusu işlevinin etkin olduğu, adres dağıtma aralığının ayarlandığı, bağlantı cihazı sayısı üst sınırına ulaşılmamış olduğu kontrol edilir. Belirli bir cihaza sabit adres atanmışsa, adres çakışması da şüphe edilir. Yönetim sayfasına girilemiyorsa [yönlendiricinin yönetim sayfasında ilk ayarların kontrolü](/sns-affiliate-loop/2026/12/12/router-admin-settings-checklist/) ile ilişkin olarak incelenebilir. Tasarımın düşünce şekli [ev ağının IP adresini planlamadan önceki kontrol](/sns-affiliate-loop/2026/12/12/home-network-ip-planning-checklist/), belirli bir cihazı sabitlemek istenirse [DHCP'nin sabit ataması (rezerve) ayarlanmasından önceki kontrol](/sns-affiliate-loop/2026/12/12/router-dhcp-reservation-checklist/) ile açıklanmıştır. Yönetim sayfasına girilemiyorsa [yönlendiricinin yönetim sayfasında ilk ayarların kontrolü](/sns-affiliate-loop/2026/12/12/router-admin-settings-checklist/) de incelenebilir.

## Uç cihaz mı yoksa ağ cihazı mı bölünür

| Belirti | Şüphe edilen yer |
| --- | --- |
| 169.254 ile başlıyor, ağ geçidi boş | DHCP'den alınamıyor. Bağlantı ve yönlendiricinin DHCP |
| Başka bir cihazda normal çalışıyor | Uç cihazın ayarları veya sürücüsü |
| Hiçbir cihazda 169.254 oluyor | Yönlendirici veya üst seviye hat cihazı |
| Kablolu bağlantıda çalışıyor | Wi-Fi kısmı (sinyal, şifre, bant genişliği) |

Aynı Wi-Fi'ye farklı bir akıllı telefon veya PC bağlanıp karşılaştırma yapıldığında, bölünme daha kolay olur. Farklı bir cihazda normal çalışıyorsa uç cihaz tarafı, tüm cihazlarda 169.254 geliyorsa yönlendirici veya hat tarafının olasılığı yüksektir.

## Yeniden alım ve sıfırlama, geri dönebilecek durumda yapılır

Windows'ta, yönetici yetkisiyle komut istemcisinde `ipconfig /release` ardından `ipconfig /renew` çalıştırıldığında, adresin yeniden alınması denenir (Microsoft). İyileşmezse `netsh winsock reset` veya `netsh int ip reset`, ağın sıfırlanması işlemi yapılır; bu işlem ayarları sıfırladığından VPN veya paylaşım ayarlarını sonradan ayarlamak gerekir. Yönlendiricinin güç kablosu çıkarıp yaklaşık 30 saniye bekledikten sonra tekrar takılması (yeniden başlatma) ayarları sıfırlamadan denenebilecek temel işlemdir.

## Özet

- 169.254 ile başlayan adres, DHCP'den alınamamış anlamına gelir
- Bağlantı (SSID · kablolu), yönlendiricinin DHCP, uç cihaz sırasıyla kontrol edilir
- Başka bir cihaz veya kablolu bağlantıyla deneyerek uç cihaz mı hat mı bölünür
- Sıfırlama ayarları sıfırladığından, son çare olarak yapılır

## Kaynaklar

- Microsoft Support «Windows'ta Wi-Fi bağlantı sorunlarını giderme»: [sayfa](https://support.microsoft.com/en-us/windows/fix-wi-fi-connection-issues-in-windows-9424a1f7-6a3b-65a6-4d78-7f07eee84d2c) (kontrol edildi: 2026-12-15)
- RFC 3927 «Dynamic Configuration of IPv4 Link-Local Addresses»: [sayfa](https://www.rfc-editor.org/rfc/rfc3927) (kontrol edildi: 2026-12-15)
- RFC 2131 «Dynamic Host Configuration Protocol»: [sayfa](https://www.rfc-editor.org/rfc/rfc2131) (kontrol edildi: 2026-12-15)

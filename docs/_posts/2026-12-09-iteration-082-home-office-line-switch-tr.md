---
layout: post
title: "Evden çalışma için fiber hat geçişi — sağlayıcı değişikliği ve işlemler kontrol listesi"
description: "Evden çalışırken iletişim kalitesini korumak ve iyileştirmek için fiber hatta geçerken yapılacak işlemler ve kontrol edilecek noktalar, İçişleri ve İletişim Bakanlığı ile sağlayıcıların resmi sitelerindeki bilgilere dayanarak düzenlenir."
category: network
translation_key: iteration-082-home-office-line-switch
lang: tr
permalink: /tr/2026/12/09/iteration-082-home-office-line-switch/
date: 2026-12-09 00:00:00 +0900
image: /assets/img/post-082.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=wifi%20router&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Evden çalışırken iletişim kalitesini korumak ve iyileştirmek için yeni bir fiber hatta geçerken yapılacak işlemleri ve kontrol edilecek noktaları düzenler. Mevcut sağlayıcıdan yeni sağlayıcıya geçerken işlemlerde hata yapılırsa hat geçici olarak kullanılamaz hale gelebilir; bu nedenle önceden hazırlık önemlidir.

## Geçiş akışı

- Mevcut sağlayıcıyla iptal zamanlaması ve işlemleri
- Yeni sağlayıcıya ne zaman başvurulacağı (çakışmaması için)
- Aktivasyon tarih ve saatinin ve önceki hattın durdurulma tarih ve saatinin ayarlanması
- Gerekli işlemler ve aktivasyona kadar geçen süre
- Geçiş tamamlandıktan sonra çalışma kontrolleri (bağlantı hızı ölçümü, ping testi, büyük sitelere erişimin kontrolü)

## Sağlayıcı değiştirirken teyit edilecek noktalar

- **Kurulum çalışması gerekip gerekmediği**: Sağlayıcı değişikliğinde kurulum gerekmez; yeni sözleşme yapıyorsanız kurulum gerekir
- **Hat kurulum işine katılım**: Evden çalışma programınızla koordine edin
- **Ayarların taşınması**: Yönlendirici ayarları, Wi-Fi adı ve parolasının taşınması
- **IP adresi ve sabit IP**: İş kullanımı için sabit IP gerekip gerekmediğini kontrol edin
- **E-posta adresinizin taşınması**: Sağlayıcı e-postanızı kullanmaya devam edip edemeyeceğiniz
- **IP adresi değişikliğinin etkileri**: Dahili sistemler veya VPN bağlantıları için sabit IP gerekiyorsa önceden kontrol edin ve ayarları değiştirin

## Dikkat edilecekler ve sorunlardan kaçınma

- Geçiş yapmadan önce mevcut sözleşme sürenizi ve iptal cezanızı mutlaka kontrol edin
- Yeni sağlayıcının planlanan aktivasyon tarihinden geriye doğru hesaplayarak işinizi aksatmayacak bir program yapın
- Geçiş işlemlerini hafta içi gündüz değil, evde olduğunuz bir zamanda yapın
- Geçiş tamamlandıktan sonra bir gün iletişim hızını ve bağlantı kararlılığını kontrol edin
- Aşağıdaki kontrol listesini kullanarak sözleşme ayrıntılarının eksik kalmasından doğan iptal ücretlerini ve hatalı IP ayarlarından doğan iş durmalarını önleyin

## Sözleşme ayrıntıları teyit kontrol listesi

| Madde | Teyit edilecekler | Notlar |
| --- | --- | --- |
| İptal bildirim süresi | Kaç gün önce bildirim yapmanız gerektiği | Örneğin 30 gün |
| İptal cezası | İptalin ne kadar tutacağı | Sözleşme süresi sonunda 0 yen |
| Yeni sağlayıcı aktivasyon tarihi | Hattın ne zamandan itibaren kullanılabileceği | Yoğun dönemlerde gecikmeler olabilir |
| Sabit IP bulunup bulunmadığı | Gerekirse ek ücret ve nasıl ayarlanacağı | Örneğin iş planı |
| Sağlayıcı e-postasının devamı | Kullanılmaya devam edilip edilemeyeceği ve işlem gerekip gerekmediği | E-posta adresinizin taşınması |
| Yönlendirici ayarlarının taşınması | Mevcut ayarlarınızın kaydedilip kaydedilmediği ve yeni yönlendiriciye girildiğinde eksik kalmaması | Ayar dosyasını yedeklemeniz önerilir |

## Sık karşılaşılan sorunlar ve çözümleri

- **Hattın aktivasyon tarihinde bağlanmaması**: Yeni sağlayıcıyla işlem hatalarından veya kurulum gecikmelerinden kaynaklanır. Planlanan aktivasyon tarihinden geriye doğru hesaplayıp pay bırakın ve her ihtimale karşı önceki hattı geçici olarak askıya almayın.
- **Ayarların taşınmasının unutulması**: Yönlendirici ayarlarınızı (Wi-Fi adı ve parola) yeni sağlayıcıya taşıyamazsınız ve ilk kurulumdan yeniden başlamanız gerekir. Önceden mevcut yönlendirici ayarlarınızı ekran görüntüsü veya notla kaydedin.
- **IP adresi değişikliğinden kaynaklanan bağlantı sorunları**: Sabit IP kullanıyorsanız VPN'iniz veya dahili sistemleriniz bağlanamaz hale gelebilir. Bu, IP değişikliği bildirimlerinin eksikliğinden veya hatalı ayarlardan kaynaklanır. Sağlayıcı değişiklik işlemlerini tamamladıktan sonra mutlaka bağlantı testi yapın.

İlgili okuma olarak [evden çalışmada elektrik ve prizler](/sns-affiliate-loop/tr/2026/12/09/iteration-083-home-office-power/) ve [evden çalışmada bilgi güvenliği önlemleri](/sns-affiliate-loop/tr/2026/12/09/iteration-075-home-office-security/) yazılarına da bakabilirsiniz.

İlgili makale olarak, [hat geçişinde cayma bedeli ve iptal ücreti kontrol listesi](/sns-affiliate-loop/tr/2026/12/13/internet-contract-penalty-checklist/) yazısına da göz atabilirsiniz.

## Özet

- Geçişten önce sözleşme ayrıntılarını ve iptal işlemlerini belgelerle teyit edin
- Aktivasyon tarihinden geriye doğru planlayarak işinizi aksatmayın
- Ağ ayarlarını taşımayı unutmayın ve belgeleri saklayın
- Sözleşme ayrıntıları teyit kontrol listesini kullanarak sorunları önceden önleyin

## Kaynaklar

- İçişleri ve İletişim Bakanlığı "Tüketiciler için fiber hat geçiş rehberi": [Rehber](https://www.soumu.go.jp/main_sosiki/cybersecurity/kokumin/) (kontrol edildi: 2026-12-09)
- Flets Hikari resmi sitesi (NTT East): [Sayfa](https://flets.com/) (kontrol edildi: 2026-12-11)

---
layout: post
title: "Uzaktan çalışmada bilgi güvenliği olayı yaşandığında: ilk müdahale kontrol listesi"
description: "Şüpheli e-posta, cihaz veya belge kaybı ve hesap sızıntısı olmak üzere 3 duruma göre zararı büyütmeyen ilk müdahaleyi, saat odaklı kayıt tutmayı, iletişim kişileri ve süreleri, yeniden oluşmayı önleme adımlarını kronolojik olarak derleyen uygulamalı kontrol listesi."
category: network
translation_key: security-incident-first-response-checklist
lang: tr
permalink: /tr/2026/12/12/security-incident-first-response-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-473.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%82%BB%E3%82%AD%E3%83%A5%E3%83%AA%E3%83%86%E3%82%A3%E3%82%AD%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Bu makale satış ortaklığı reklamı (ürün bağlantıları) içerir.

Uzaktan çalışmada bir tuhaflığı fark eden de çoğu zaman yalnız siz olursunuz. Bu yüzden panikle bir şeyleri silmeye ya da kullanmaya devam etmeye çalışmayın; önceden belirlenmiş bir sırayla hareket edebilecek durumda olun. Burada «şüpheli bir e-postanın ekini açtım», «cihazı veya belgeleri kaybettim», «hesabımın ele geçirildiğinden şüpheleniyorum» olmak üzere 3 durumu kronolojik olarak düzenliyoruz. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

## 1. Fark ettiğiniz anda: önce «yaymayın»

Öncelik nedenini bulmak değil, zararın büyümesini önlemektir. JPCERT/CC, ihlal olasılığı olan sistemlerde inceleme ve koruma için ayrılabilecek şeyleri hemen ağdan izole etmeyi önerir. İnceleme ipuçlarını silmemek için sıfırlama, silme ve yeniden kurulum için talimat gelene kadar bekleyin.

- Eki açtım: Aynı e-postadaki bağlantıları ve ekleri bir daha açmayın, yanıtlamayın. Cihazı ağdan ayırın. IPA, enfekte olabilecek cihazı kurum ağına bağlamanın virüsü yayabileceği konusunda uyarır. Kişisel Veri Koruma Komisyonu'nun olay örneklerinde de uzaktan çalışan bir çalışanın virüslü e-postayı açması ve ofise gelince bilgisayarı kurum ağına bağlamasıyla bilginin sızdığı belirtilmiştir.
- Cihaz veya belge kaybı: Cihazın ekran kilidi, konum bulma ve uzaktan yönetim işlevlerinin kullanılabilir olup olmadığını kontrol edin; belgeyse nelerin yazıldığını çıkarın. İş verisi içeren cihaz için şifreleme olup olmadığını, kilidin gücünü ve içindekileri düzenleyin.
- Hesap sızıntısı: Başka bir cihazdan parolayı değiştirin ve açık oturumları sonlandırın. Çok faktörlü kimlik doğrulamayı etkinleştirin. IPA, parolanın tekrar kullanılmamasını ve çok faktörlü kimlik doğrulamayı önlem olarak önerir.

## 2. Kayıt tutun: saat ekseninde

Bildirim ve açıklama sırasında yalnızca belleğe güvenmek çelişkilere yol açar. Aşağıdaki maddeleri kronolojik olarak tek bir notta tutun.

- Fark ettiğiniz saat, açtığınız saat, işlem yaptığınız saat
- E-postanın konusu, gönderen, ek dosya adı, açılan URL
- Ekranın durumu (ekran görüntüsü)
- Yaptığınız işlemler (bağlantı kesme, kilit, parola değişikliği) ve sonuçları
- Kime, ne zaman, ne söylediniz

Kayıtları etkilenen cihazdan ayrı bir yerde saklayın.

## 3. İletişim: sıra ve süreler

Kayıtla paralel olarak şu sırayla iletişime geçin.

1. İşverenin veya işveren kurumun yöneticisi ya da güvenlik sorumlusu. IPA da tek başına karar vermeyip danışılmasını önerir.
2. Sızıntı şüphesi olan hizmetin sağlayıcısı. Yetkisiz giriş olup olmadığını kontrol edin ve parolayı değiştirin.
3. Uzman kuruluşlar. JPCERT/CC olay danışma hattı, IPA güvenli danışma masası ve polisin siber suç danışma birimi bulunur.
4. Kişisel veri söz konusuysa Kişisel Veri Koruma Komisyonu'na bildirim gerekip gerekmediğini kontrol edin.

Komisyon, olay öğrenildiğinde ivedilikle bildirilmesini ister. Dikkat gerektiren kişisel veriler, maddi zarar olasılığı, kötü niyetli amaçla sızıntı, 1.000'den fazla kişinin etkilendiği sızıntı gibi durumlar bildirim kapsamına giren örneklerdir; kötü niyet olasılığı varsa fark edildiği tarihten itibaren 60 gün içinde bildirim gibi süre ayrımları vardır. Müşteri ve iş ortaklarıyla iletişim için de olgular netleştikçe sorumlu kişi ve metni erken belirleyin.

## 4. Tekrarı önleme: nedenleri tek tek kapatın

İlk müdahale oturunca aynı olayın yinelenmemesi için gözden geçirmeye geçin.

- İşletim sistemi, yazılım ve yönlendiricinin düzeltme yamalarını uygulayın
- Parolayı tekrar kullanmayın, çok faktörlü kimlik doğrulamayı ayarlayın
- Yedek alın ve geri yükleme adımını bir kez deneyin
- Şüpheli e-postaları açmama alışkanlığını ve cihazları ağa bağlarken uyulacak kuralları belirleyin
- Taşınan cihazların şifrelenmesi ve taşıma kurallarına uyulması
- Kayıp durumunda aranacak birimlerin listesini kâğıt olarak da bir sayfa hazırlayın

İlgili olarak [uzaktan çalışmada bilgi güvenliği önlemleri](/sns-affiliate-loop/tr/2026/12/09/iteration-075-home-office-security/), [güvenlik anahtarı kullanımdan önce denetimi](/sns-affiliate-loop/tr/2026/12/11/security-key-checklist/) ve [uzaktan çalışmada bilgisayar yedekleme ve kurtarma](/sns-affiliate-loop/tr/2026/12/09/iteration-081-home-office-backup/) makalelerine de bakabilirsiniz.

## Kaynaklar

- Kişisel Veri Koruma Komisyonu «Uzaktan çalışmaya bağlı kişisel veri sızıntısı olaylarına ilişkin dikkat edilmesi gerekenler»: [sayfa](https://www.ppc.go.jp/news/careful_information/telework/) (kontrol edildi: 2026-12-12)
- Kişisel Veri Koruma Komisyonu «Sızıntı ve benzeri durumlara müdahale ve yararlı kaynaklar»: [sayfa](https://www.ppc.go.jp/personalinfo/legal/leakAction/) (kontrol edildi: 2026-12-12)
- Bağımsız İdari Kurum Bilgi İşlem Teşvik Ajansı (IPA) «Günlük hayatta bilgi güvenliği önlemleri»: [sayfa](https://www.ipa.go.jp/security/anshin/measures/everyday.html) (kontrol edildi: 2026-12-12)
- IPA «Yetkisiz oturum açmaya karşı önlemler özel sayfası»: [sayfa](https://www.ipa.go.jp/security/anshin/measures/account_security.html) (kontrol edildi: 2026-12-12)
- JPCERT Koordinasyon Merkezi «Fidye yazılımı saldırısına uğradıysanız okunacak SSS»: [sayfa](https://www.jpcert.or.jp/magazine/security/ransom-faq.html) (kontrol edildi: 2026-12-12)

---
layout: post
title: "Uzaktan çalışmada bilgi güvenliği olayı oluştuğunda: ilk müdahale denetim listesi"
description: "Şüpheli e-posta, cihaz veya belgenin kaybolması ve hesabın sızdırılması 3 durumuna göre, zararın genişlemesini önleyen ilk müdahale, zamanı merkezine alınmış kayıt, iletişim adresleri ve süreler, yeniden engelleme sırayla düzenlenmiş uygulama denetim listesi."
category: network
translation_key: security-incident-first-response-checklist
lang: tr
permalink: /tr/2026/12/12/security-incident-first-response-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-473.svg
---

Uzaktan çalışmada değişimi fark etmek ve anında karar vermek genellikle tek başınıza kalır. Bu yüzden, aceleyle bir şeyi silmeye çalışmayın veya devam etmeyin, belirli bir sırayla hareket edebilir hale gelin. Burada 'şüpheli bir e-postanın eki açıldı', 'cihaz veya belge kayboldu', 'hesap sızdırması şüphe edilir' 3 durumu zaman sırasıyla düzenliyoruz. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

## 1. Fark edilince hemen: önce 'genişlemeye çalışma'

İlk öncelik, nedene ilişkin araştırma değil, zararın genişlemesini önlemektir. JPCERT/CC, tehlike altında olan sistemin araştırma ve muhafaza için, ayırabilirlerin hemen ağdan yalıtılmasını önermektedir. Araştırma ipuçları silinmesin diye, başlangıçta sıfırlama, silme ve yeniden yükleme talimat gelene kadar bekleyin.

- Eki açıldı: Aynı e-postanın bağlantısı veya ekini açmayı ve yanıt vermeyi bırakın. Cihazı ağdan ayırın. IPA, enfekte olabilir bir cihazın kurumsal ağa bağlandığında virüsün yayılabileceği konusunda uyarıda bulunmaktadır. Kişisel Verileri Korumaya Kanonu commission olaylarında da, uzaktan çalışan bir çalışanın virüslü e-postayı açarak işe geldiğinde PC'yi kurumsal ağa bağlayarak bilginin sızdığı bildirilmiştir.
- Cihaz veya belge kayboldu: Cihazın ekran kilidi, konum kontrolü ve uzaktan işlem özelliğinin kullanılabilirliği denetlenir, belge ise neyin yazıldığı ortaya çıkarılır. İş verisi içeren cihazda şifrelemenin olup olmadığı, kilidin gücü ve neyin bulunduğu düzenlenir.
- Hesap sızdı: Başka bir cihazdan şifre değiştirin, oturum açmış olan oturumu geçersiz kılın. Çok faktörlü doğrulamayı etkinleştirin. IPA şifrelerin tekrar kullanılmaması ve çok faktörlü doğrulamanın önlem olarak önerilmesini tavsiye etmektedir.

## 2. Kayıt edin: zamanı merkezine alınarak tutun

Raporlama veya açıklama sırasında sadece belleğe güvenmek uyumsuzluklara yol açar. Aşağıdaki öğeleri zaman sırasıyla tek bir notda tutun.

- Fark edildiği saat, açıldığı saat, işlem yapıldığı saat
- E-postanın konusu, gönderici, ek dosyası adı, açılan URL
- Ekran durumu (ekran görüntüsü)
- Gerçekleştirilen işlemler (kesme, kilitleme, şifre değişikliği) ve sonuçları
- Kim, ne zaman, neyi iletildi

Kayıt, etkilenen cihazdan farklı bir yerde saklanır.

## 3. İletişime geçin: sıralama ve süre

Kayıtta devam ederken, aşağıdaki sırayla iletişime geçin.

1. İşveren veya devreden tarafın yöneticisi veya güvenlik sorumlusu. IPA da tek başına karar vermemek için danışmanlığı önermektedir.
2. Sızdığı şüphelenilen hizmetin sağlayıcısı. Yetkisiz girişin olup olmadığı kontrol edilir ve şifre değiştirilir.
3. Uzman kurum. JPCERT/CC olayı danışması, IPA'nın güvenli danışma hattı ve polisin siber suçdanışma hattı vardır.
4. Kişisel bilgi kapsamındaysa, Kişisel Verileri Korumaya Kanonu Commission'a bildirim gerekliliği denetlenir.

Komisyon, fark edildiğinde derhal bildirilmesini talep eder. Dikkat gerektiren kişisel bilgi, maddi zarar riski, amaçlı sızdırma, kişinin 1000 kişiyi aşan sızdırma gibi örnekler bildirim kapsamındadır ve amaçlı amacı riski varsa fark edilme tarihinden 60 gün içinde süre sınırı bulunmaktadır. Müşteri veya satıcıyla olan iletişim de, doğrulama ilerledikçe erken olarak yetkili ve metin belirlenir.

## 4. Yeniden engelleme: nedenleri tek tek çözün

İlk müdahale sakinleşince, aynı olayın tekrarlanmasını engellemek için gözden geçirmeye geçilir.

- İşletim sistemi, yazılım ve yönlendirici düzeltme programları uygulanır
- Şifreler tekrar kullanılmaz, çok faktörlü doğrulama ayarlanır
- Yedek alınır ve geri yükleme prosedürü bir kez denenir
- Şüpheli e-palet açılmaması alışkanlığı ve cihazı ağa bağlarken kurallar belirlenir
- Taşıma cihazının şifrelemesi ve taşıma kurallarının saçaklanması
- Kaybolduğunda iletişim penceresi listesi kâğıtta bile bir kopya hazır bulunur

İlgili makaleler olarak uzaktan çalışma bilgi güvenliği önlemleri, güvenlik anahtarı kullanımdan önce denetimi ve uzaktan çalışma PC yedekleme ve kurtarma makalelerine de bakabilirsiniz.

## Özet

- Zararı genişlemekten önce kısıtlayın, araştırmayı sonra yapın
- Zaman sırasıyla tek bir notda kayıt tutun ve etkilenen cihazdan farklı bir yerde saklayın
- Yönetici veya güvenlik sorumlusu, hizmet sağlayıcısı, uzman kurum ve gerekirse kişisel veri komisyonu ile iletişime geçin
- Düzeltme programlarını uygulayın, şifreleri tekrar kullanmayın, çok faktörlü doğrulama ayarlayın ve yedeği test edin

## Kaynaklar

- Japonya Kişisel Verilerin Korunması Komisyonu (PPC) «Uzaktan Çalışma Sonucu Oluşan Kişisel Veri Sızıntı Olayları İlişkisinde Dikkat Edilmesi Gerekenler»: [sayfa](https://www.ppc.go.jp/news/careful_information/telework/) (kontrol edildi: 2026-12-12)
- Japonya Kişisel Verilerin Korunması Komisyonu (PPC) «Sızıntı vb. Müdahale ve Yararlı Kaynaklar»: [sayfa](https://www.ppc.go.jp/personalinfo/legal/leakAction/) (kontrol edildi: 2026-12-12)
- Japonya Bilgi İşleme Teşvik Ajansı (IPA) «Günlük Bilgi Güvenliği Tedbirleri»: [sayfa](https://www.ipa.go.jp/security/anshin/measures/everyday.html) (kontrol edildi: 2026-12-12)
- Japonya Bilgi İşleme Teşvik Ajansı (IPA) «Yetkisiz Giriş Önleme Özel Sayfası»: [sayfa](https://www.ipa.go.jp/security/anshin/measures/account_security.html) (kontrol edildi: 2026-12-12)
- JPCERT Koordinasyon Merkezi «Giriş Türünde Ransomware Saldırısına Uğradıysa Okunması Gereken SSS»: [sayfa](https://www.jpcert.or.jp/magazine/security/ransom-faq.html) (kontrol edildi: 2026-12-12)

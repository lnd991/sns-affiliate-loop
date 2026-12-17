---
layout: post
title: "Gizli dosyanın dış paylaşımından önce denetimi"
description: "Uzaktan çalışma veya yan iş için dosya paylaşılırken hedef kapsamı, alıcı, bağlantı kapsamı, süresi, kaldırma ve yanlış gönderilme durumundaki yanıt denetlenir."
category: network
translation_key: secure-file-sharing-for-remote-work
lang: tr
permalink: /tr/2026/12/12/secure-file-sharing-for-remote-work/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-450.svg
---

Dosya, e-posta eki, sohbet, paylaşılan sürücü, indirme bağlantısı, bulut paylaşım bağlantısı vb. birçok yöntemle gönderilebilir. Yöntem kullanışlı olsa da, alıcı, erişim kapsamı, saklama yeri ve geri alınma yöntemi belirlenmemişse, gereksiz kişilere ulaşabilir veya sonradan geri alınamayabilir. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

## Paylaşmadan önceki denetim

### 1. Paylaşılmaya uygun bilgi mi?

- Kuruluş düzenleri, sözleşme, gizlilik yükümlülüğü, müşteri/satıcı talimatı, kişisel bilgi işleme ve yayımlanmamış bilgi denetlenir.
- Gereksiz sayfa, tablo, yorum, geçmiş, ek, meta veri ve taslaklar çıkarılır.
- Dosya adı, klasör adı, URL veya gövdeye müşteri adı veya gizli bilgi gereksiz şekilde dahil edilmez.
- Gizli bilgi işleme yapan hizmetin onaylı olup olmadığı, bireysel hesap değil iş hesabı mı, saklama bölgesi ve tutma süresi talebi var mı denetlenir.
- Dışarıya aktarılacaksa, karşı tarafın onayı, iade/silme talebi, ikincil kullanım ve paylaşım yasağı, uygulanan düzen denetlenir.

### 2. Kime, ne, ne kadar süreyle verilir?

| Öge | Denetlenecek şey |
| --- | --- |
| Alıcı | E-posta adresi, hesap, şirket adı, sorumlu kişi, kuruluş dışında olup olmadığı tek tek karşılaştırılır |
| Düzenleme/görüntüleme | Sadece okunur, yorum, düzenleme, indirme, yeniden paylaşım arasında en küçük izin |
| Paylaşım kapsamı | İsmi belirtilen kişi, kuruluş içi, bağlantıyı bilen kişi veya açık. Varsayılan paylaşım ayarları gözden geçirilir |
| Bağlantı koruması | Hizmet sağladığıysa şifre, doğrulama, indirme kısıtlaması, yazdırma kısıtlaması değerlendirilir |
| Geçerlilik süresi | Hizmet sağladığıysa bağlantı veya izin süresi ayarlanır ve el ile kaldırma planı da bırakılır |
| Mevcut paylaşım | Eski bağlantı, eski alıcı, klasörün miras alınan izinleri, açık ayar kalmadığı denetlenir |
| Bildirim | Karşı tarafı güvenli bir kanal üzerinden amaç, kapsam, süre ve iletişim adresi ile bilgilendirmek |
| Saklama yeri | Gönderim, ek, sohbet, bulut, yerel ve yedekleme kopyaları takip edilir |

Şifre veya doğrulama kodu kullanılırsa, dosyaya bağlantıdan bağımsız bir kanal üzerinden hizmetin kılavuzuna uygun olarak verilir. Ancak tüm hizmetlerde koruma özelliği olduğu için değil, bu yüzden sağlanıp sağlanmadığı denetlenir.

## Paylaşım sonrası denetim

1. Paylaşım sırasında olan kişi ve izin listesi, açık durum, bağlantı durumu açılır ve sadece istenen kişilerin girebildiği kontrol edilir.
2. Mümkünse, alıcı bakış açısı veya başka bir hesapla 'görülen kapsam' denetlenir. Test için geçici verilen izin geri alınır.
3. Gönderilmiş e-posta, sohbet, paylaşılan klasör, indirilen kopya, bildirimden gereksiz kopya çıkarılır.
4. Sözleşme süresi geldiğinde, bağlantı devre dışı bırakılır, isimle verilen izin kaldırılır, bağlantıyı bilen kişilere erişim kapatılır.
5. Amaç bittiğinde, paylaşılan dosya, paylaşılan klasör, yerel kopya, test verisi atılma yöntemi belirlenir. Yedekleme kalması durumunda kuruluşun silme düzeni denetlenir.

## Alınamadığı durumda ilk müdahale

Dosya yanlış kişiye gönderilmiş, yanlış açık ayarlanmış veya gizli bilgi karışmışsa sadece 'gönderiyi geri çek' ile yetinilmez.

1. Paylaşım hemen durdurulur, bağlantı devre dışı bırakılır, gereksiz izinler kaldırılır. Mümkünse eklenen kopyalar ve yönlendirmeler denetlenir.
2. Zaten görülebilmiş mi, ileride görülebilir mi, geri alınabilir mi kesinleştirilmeden, bilinen ve bilinmeyenler ayrı tutulur.
3. Kimlik bilgisi, API anahtarı, şifre, kişisel bilgi, sözleşme bilgisinin doğası denetlenir ve gerekli kimlik bilgisi yeniden üretimi veya devre dışı bırakma kararı verilir.
4. Alıcıya alındığı dosyayı açmamasını, paylaşmamasını, yönlendirmemesini veya kopyalamamasını, sakladığı kopyanın iade edilmesini, silinmesini veya belirlenen işleme geçmesini söylemek.
5. Kuruluş, kişisel bilgi, müşteri bilgisi veya sözleşme bilgisiyle ilgiliyse yönetici, güvenlik sorumlusu ve gerekirse kişisel verileri korumak sorumlusuna bildirilir ve kayıt tutulur. Yasal veya kuruluş düzenine göre bildirim gerekliliği denetlenir.

## Özet

En küçük bilgi, doğru alıcı, en küçük izin, onaylanmış açık kapsam, belirlenen süre ve kesin kaldırma önceliklendirilir. Paylaşılabilir olan şey ile paylaşılması uygun olan şey farklıdır.

## Kaynaklar

- Japonya Kişisel Verilerin Korunması Komisyonu (PPC) «Uzaktan Çalışma Sonucu Oluşan Kişisel Veri Sızıntı Olayları İlişkisinde Dikkat Edilmesi Gerekenler»: [sayfa](https://www.ppc.go.jp/news/careful_information/telework/) (kontrol edildi: 2026-12-12)
- Japonya Bilgi İşleme Teşvik Ajansı (IPA) «Günlük Bilgi Güvenliği Tedbirleri»: [sayfa](https://www.ipa.go.jp/security/anshin/measures/everyday.html) (kontrol edildi: 2026-12-12)
- Japonya Bilgi İşleme Teşvik Ajansı (IPA) «Kuruluşta İç Hatalı Hareket Önleme Kılavuzu»: [sayfa](https://www.ipa.go.jp/security/guide/insider.html) (kontrol edildi: 2026-12-12)
- Japonya Kişisel Verilerin Korunması Komisyonu (PPC) «Sızıntı vb. Müdahale ve Yararlı Kaynaklar»: [sayfa](https://www.ppc.go.jp/personalinfo/legal/leakAction/) (kontrol edildi: 2026-12-12)

---
layout: post
title: "Yedekleme geri yükleme tatbikatı kontrol listesi"
description: "PC ve bulut verilerinizi korumak için yedeklenecek verileri, kayıt yerini, sıklığı, sürümleri, geri yükleme testini, anahtarları, kayıtları ve hata durumunda yapılacak iyileştirmeleri gözden geçirin."
category: device
date: 2026-12-12 00:00:00 +0900
translation_key: backup-restore-drill-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B08N4TY6RV/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
image: /assets/img/post-452.svg
permalink: /tr/2026/12/12/backup-restore-drill-checklist/
lang: tr
---

Yedeklemenin kurulu olması ile gerekli verilere geri dönebilmek ayrı şeylerdir. Geri yükleme tatbikatında mevcut verilere zarar vermeden, verileri başka bir yere geri yükler, dosyaları açar, içerikleri ve yetkileri kontrol edersiniz.

## Kapsam ve hedefler

| Öğe | Kontrol edilecek şey |
| --- | --- |
| Kritik veriler | İş, faturalandırma, sözleşmeler, sertifikalar, ev bütçesi, fotoğraflar, müşteri belgeleri, devam eden projeler ve şifre kurtarma bilgilerinin yeri |
| Hariç tutulan veriler | Yedeklenmeyecekler, ayrı bir sistemde saklanacaklar ve alınamayacaklar açıkça belirtilmelidir |
| Kaybetmenin sorun olacağı süre | Hangi noktaya kadar geri dönülebilmesi gerekiyor? Değişiklikten hemen sonra, 1 gün önce, 1 hafta önce veya son sürüm |
| Tolere edilebilir kesinti süresi | Verileri geri alıp çalışmaya devam etmek için kabul edilebilir süre. Sayıları doğrulanmış gerçek değerler ve talepler olarak ayırın |
| Kayıt sıklığı | Otomatik veya manuel, günlük veya haftalık, değişiklik anında, göndermeden önce vb. Hem en son sürüm hem de eski sürümler |
| Saklama süresi | Kaç sürüm, kaç gün, kaç ay saklanacak? Yanlışlıkla silme veya bozuk yedeklemelerin fark edilme süresi |
| Kayıt yeri | PC içi, harici, NAS, bulut, ayrı bir servis. Tek bir arıza ile aynı anda kaybolup kaybolmayacağı |

IPA'nın tanıttığı kritik veriler için "3-2-1 kuralı", verilerin üç kopyasını bulundurmayı, iki farklı ortamda yedeklemeyi ve bunlardan birini uzak bir lokasyonda (offsite) saklamayı kontrol eder. Yani 1 işletme verisi + 2 yedekleme olarak okunur. Kurumunuzun gereksinimlerine ve kabul edilebilir risk seviyesine göre ayarlayın.

## Yedekleme durumunu kontrol etme

1. Son başarı zamanını, hata günlüklerini, hedef klasörleri, hedef uygulamaları, hariç tutma ayarlarını, kapasiteyi ve otomatik çalıştırma durumunu kontrol edin.
2. Yedeklemenin "yürütülmüş" mü yoksa "geri yüklenebilir" mi olduğunu ayırt edin. Sadece günlüklerdeki başarı ile yetinmeyin.
3. Hem en son sürümün hem de biraz daha eski bir sürümün okunabilir olduğunu kontrol edin. Yanlışlıkla silme ve dosya bozulmalarına karşı dayanıklı olup olmadığına bakın.
4. Şifreleme yapıyorsanız, kurtarma anahtarlarının, şifrelerin ve kurtarma kodlarının saklandığı yerleri ve onlara nasıl erişileceğini kontrol edin. Anahtarların da kaybolabilecek aynı ortamda bulunması durumundan kaçının.
5. Bulut, NAS ve harici disklerin paylaşım ayarlarını, kimlik doğrulamasını, kapasiteyi, senkronizasyon tamamlanmasını, çevrimdışı saklamayı ve periyodik sökme işlemlerini kontrol edin.
6. Kişisel bilgilerin, iş bilgilerinin, sözleşmelerin işlenmesi, saklama süreleri ve güvenli imha konularında kurumunuzun düzenlemelerine uygunluğunu kontrol edin.

## Geri yükleme tatbikatı prosedürü

1. Tatbikat için kritik dosyaları seçin. Mümkünse, yakın zamanda değiştirilen dosyaları, karmaşık formatları, büyük dosyaları ve yetki gerektiren dosyaları dahil edin.
2. Tatbikat öncesi orijinal dosyaları hareket ettirmeyin ve geri yükleme hedefini boş ayrı bir klasör, ayrı bir disk, ayrı bir PC veya ayrı bir hesap yapın. Orijinal üzerine yazmayın.
3. Dosyaları yedekten geri yükleyin ve geri yüklenen dosyaları açın. Düzenleme, kaydetme, gerekli uygulamaları başlatma, bağlantılar, ekler ve yetkilerin çalışıp çalışmadığını kontrol edin.
4. Seçilen dosyaların içeriğini, güncelleme tarihini, boyutunu, ekleri, resimleri, tabloları, yorumları ve gerekli sürümleri eksiklik açısından karşılaştırın. Mümkünse, checksum veya karşılaştırma araçlarını kullanın. Yalnızca karşılaştırılan içerik aralığını rapor edin.
5. Hangi noktaya geri dönüldüğünü kaydedin. En son sürüm değilse, kaybedilen değişikliklerin kapsamını kontrol edin.
6. Başarısız olan hedefleri, hataları, olası nedenleri, alınan önlemleri ve bir sonraki tatbikat tarihini kaydedin. Doğrulanamıyorsa, BAŞARILI (PASS) olarak işaretlemeyin.
7. Tatbikat sırasında oluşturulan kurtarma verilerini ve test verilerini orijinal verilerle karıştırmayın ve kurumunuzun yöntemine göre güvenli bir şekilde silin.

## Hataları önleme koşulları

- Yedekleme mevcut, ancak açılıp içerik kontrolü yapılmamış.
- Yedekleme ve orijinal aynı diskte, aynı hesapta veya aynı fidye yazılımının (ransomware) etki alanında.
- Sadece en son sürüm geri yükleniyor ve yanlışlıkla silmeler ve bozuk dosyalar için eski sürümler mevcut değil.
- Şifre yöneticisinin ana şifresi, kimlik doğrulaması ve kurtarma bilgileri yedekleme kapsamından dışlanmış.
- Bulutun "çöp kutusu" veya senkronizasyon silme işlemini, değiştirilemez (immutable) yedekleme, ayrı servisler veya uzak lokasyon (offsite) ile karıştırmak.
- Tatbikat sırasında canlı sistem üzerine yazmak veya tatbikat verilerini canlı sisteme karıştırmak.
- Geri yükleme prosedürünün yalnızca belirli bir kişinin hafızasında bulunması.

## Özet

Yedeklemenin varlığından daha önemli olan, belirlenen noktaya, belirlenen yere, gerekli verileri, doğrulanmış prosedürle geri yükleyebilmektir. Tatbikat sonuçlarını ve sonraki iyileştirmeleri kaydedin ve düzenli olarak tekrarlayın.

## Kaynaklar

- Bilgi İşlem Teşvik Kurumu (IPA) "Günlük hayatta bilgi güvenliği önlemleri" Düzenli yedekleme ve 3-2-1 kuralı: [Sayfa](https://www.ipa.go.jp/security/anshin/measures/everyday.html) (kontrol edildi: 2026-12-12)
- JPCERT Koordinasyon Merkezi "Fidye yazılımı (ransomware) saldırısına uğradıysanız okumanız gereken SSS" Zararın geri kazanımı: [Sayfa](https://www.jpcert.or.jp/magazine/security/ransom-faq.html) (kontrol edildi: 2026-12-12)

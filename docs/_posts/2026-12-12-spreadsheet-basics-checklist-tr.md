---
layout: post
title: "Evrek hesap yazılımı ile uzaktan çalışma yönetim tablosu oluşturma temelleri"
description: "Uzaktan çalışma proje yönetimini evrek hesap yazılımı ile başlarken, sütun tasarımı, 1 satır 1 kayıt kuralı, başlık sabitleme, SUM·COUNTIF·IF kullanımı, giriş kısıtlaması, sıralama ve filtreleme, yedekleme sırayla düzenlenir."
category: learn
translation_key: spreadsheet-basics-checklist
lang: tr
permalink: /tr/2026/12/12/spreadsheet-basics-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-870.svg
---

Uzaktan çalışırken proje bazlı tarih, çalışma süresi, tahsil tutarı ve ödeme durumu dağınık hale gelebilir. Evrek hesap yazılımı ile bunları tek bir tabloda toplayıp, toplam ve özetlemeyi otomatik çıkartabilirsiniz. Burada, Excel veya Google elektronik tabelası gibi evrek hesap yazılımıyla, zorlanmadan devam edilebilecek yönetim tablosu oluşturma temelleri düzenlenmiştir. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

## 1. Sütunlar önce belirlenir

İlk önce, bir satırın neyi içereceği belirlenir. Önerilen 'tarih, alıcı, proje adı, iş içeriği, süre, tutar, duruş' 7 sütundur. Sütunlar soldan sağa giriş sırasıyla düzenlenir ve başlık sadece ilk satırda tutulur. Tutar vergi dahil ve vergi hariç karıştırılmaz, gerekirse 'KDV', 'kaynak vergisi' ve 'ödeme tarihi' sütunları eklenir. Alıcının fatura kayıt numarasını tutan bir sütun olması sonraki doğrulamayı kolaylaştırır. Gider olarak neyin hesaba konulabileceği uzaktan çalışma gideri makalesinde düzenlenmiştir.

## 2. 1 satır = 1 kayıt kuralı korunur

Aynı proje bile, tarih veya iş farklıysa farklı satırlara ayrılır. Bir hücreye 'A Şirketi teklif 3 saat' gibi birden çok bilgi sıkıştırılmaz. Sonradan toplam ve filtreleme yapıldığında, bilgi ayrık olduğu kadar özetleme daha kolaydır. Hücre birleştirme, başlık süslemesi dışında kullanılmaz. Birleştirilmiş bir hücre varsa, sıralama ve filtreleme doğru çalışmayabilir. Tablo görünümünden daha çok, bir hücreye tek bir değer verilmeye öncelik verilir.

## 3. Başlık satırı sabitlenir

Satır arttığında aşağı kaydırıldığında hangi sütun olduğu anlaşılmaz. Başlık satırının altındaki hücre seçilir ve 'Görünüm' sekmesinden 'Pencere çerçevesini dondur' ile ilk satır sabitlenir. Google elektronik tablosunda ise 'Görünüm' → 'Dondur' ile satır sayısı belirtilir.

## 4. Giriş kısıtlamasıyla girişler eşitlenir

Duruş sütunu 'başlanmamış · işlemde · teslim edildi · ödeme alındı' gibi seçenekleri açılır liste yaparsa, ifade farkı azalır. Excel'de 'Veri' sekmesindeki 'veri doğrulama', Google elektronik tablosunda ise 'Veri' → 'veri doğrulama' kısmından ayarlanır. Tarih sütunu tarih biçimi, tutar sütunu sayısal biçimde tutulur.

## 5. SUM·COUNTIF·IF temel bilgileri

Özetleme, öncelikle aşağıdaki 3 işlevle yeterlidir.

- Toplam: =SUM(E2:E100), E sütununun süresi veya tutarını toplar.
- Adet: =COUNTIF(G2:G100,"ödeme alındı"), G sütununun 'ödeme alındı' olduğu satırları sayar.
- Koşullu ayırımı: =IF(G2="ödeme alındı","alındı","alınmadı"), ödeme alındıysa 'alındı', diğer durumlarda 'alınmadı' olarak gösterilir.

Aralık tablonun son satırına kadar geniş tutulur ve satır eklendiğinde aralık genişletilir. Formül, verinin satırı değil, tablo dışındaki özet alanına toplanırsa sıralama etkisinden az maruz kalır.

## 6. Sıralama ve filtreleme

Başlık satırı sabitlendikten sonra tablo tamamı seçilir ve filtre uygulanır. Alıcı veya duruşla filtreleme yapılırsa sadece ödenmemiş projeler denetlenir. Sıralama yapılmadan önce mutlaka tablo tamamı seçilir. Tek bir sütun seçilerek sıralama yapılırsa satır ilişkisi bozulur.

## 7. Yedekleme ve sürüm yönetimi

Önemli olan, orijinal dosyanın doğrudan üzerine yazılmamasıdır. Ay başında '2026-12_yonetim-tablosu' gibi tarihli bir isimle kopyası alınır ve büyük bir değişiklikten önce de yedek bırakılır. Bulutta ise önceki duruma sürüm geçmişinden dönülebilir. Bilgisayarda da aylık bir kez başka bir yere kopyalanarak tutulur.

## 8. Evrek hesap yazılımı için uygun olmayan durumlar

Fatura otomatik oluşturma, vergi beyanı defteri, birden çok kişinin aynı anda düzenlemesi ve binlerce satırı aşan veriler, özel yazılımla daha güvenli ve hızlıdır. Özellikle fatura ve tahsil, evrek hesap yazılımıyla yapılabilse de, kayıt arttıkça arama süresi artar. Kullanmadan önceki denetim fatura yazılımı kullanımdan önce denetim listesinde toplanmıştır.

## Özet

- Sütunlar yaklaşık 7 adede sınırlanır, 1 satır = 1 kayıt, 1 hücre = 1 değer kuralı korunur
- Başlık satırı sabitlenir, duruş giriş kısıtlamasıyla eşitlenir
- Toplam SUM, adet COUNTIF, karar IF ile başlatılır
- Sıralamadan önce tablo tamamı seçilir ve tarihli kopyası saklanır
- Fatura, beyan ve ortak düzenleme için özel yazılım değerlendirilir

## Kaynaklar

- Microsoft «SUM İşlevi»: [sayfa](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89) (kontrol edildi: 2026-12-12)
- Microsoft «COUNTIF İşlevi»: [sayfa](https://support.microsoft.com/en-us/office/countif-function-e0de10c6-f885-4e71-abb4-1f464816df34) (kontrol edildi: 2026-12-12)
- Microsoft «IF İşlevi»: [sayfa](https://support.microsoft.com/en-us/office/if-function-69aed7c9-4e8a-4755-a9bc-aa8bbff73be2) (kontrol edildi: 2026-12-12)
- Microsoft «Pencere Çerçevesini Dondurarak Satırları ve Sütunları Kilitleme»: [sayfa](https://support.microsoft.com/en-us/office/freeze-panes-to-lock-rows-and-columns-dab2ffc9-020d-4026-8121-67dd25f2508f) (kontrol edildi: 2026-12-12)
- Google «SUM»: [sayfa](https://support.google.com/docs/answer/3093669) (kontrol edildi: 2026-12-12)
- Google «COUNTIF»: [sayfa](https://support.google.com/docs/answer/3093480) (kontrol edildi: 2026-12-12)
- Google «IF İşlevi»: [sayfa](https://support.google.com/docs/answer/3093364) (kontrol edildi: 2026-12-12)
- Google «Açılır Liste Oluşturma»: [sayfa](https://support.google.com/docs/answer/186103) (kontrol edildi: 2026-12-12)
- Google «Satırları ve Sütunları Dondurma, Gruplama, Gizleme ve Birleştirme»: [sayfa](https://support.google.com/docs/answer/9060449) (kontrol edildi: 2026-12-12)
- Google «Verileri Sıralama ve Filtreleme»: [sayfa](https://support.google.com/docs/answer/3540681) (kontrol edildi: 2026-12-12)
- Google «Dosya Değişikliklerini Denetleme»: [sayfa](https://support.google.com/docs/answer/190843) (kontrol edildi: 2026-12-12)

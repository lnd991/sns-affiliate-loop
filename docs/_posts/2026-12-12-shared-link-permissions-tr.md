---
layout: post
title: "Satıcıyla dosya paylaşılırken izin ayarı"
description: "Müşteri ile dosya paylaşılmadan önce, karşı taraf başına izin, bağlantı kapsamı, süresi, klasörün mirası, sahibin aktarılması, proje bitiminde kaldırma ve bağlantı sızdığında alınacak adımlar düzenlenir. Google Drive ve OneDrive resmi yardımıyla onaylanır."
category: business
translation_key: shared-link-permissions
lang: tr
permalink: /tr/2026/12/12/shared-link-permissions/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-967.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E5%A4%96%E4%BB%98%E3%81%91HDD&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Müşteriye belge verilirken, bağlantı gönderilmeden önce karşı taraf, kapsam, süre ve kaldırma yöntemi 4 nokta belirlenir. 

## İzinler karşı taraf başına en az olarak belirlenir

Google Drive 'görüntüleyici', 'görüntüleyici (yorum yapabilir)', 'düzenleyici', OneDrive ise 'görebilir', 'inceleyebilir', 'düzenleyebilir', 'indirilemez' seçenekleri sunar. Teslim edilenler görüntüleyici, düzeltme talebi yorum yapabilir, ortak çalışma gereken kişi yalnızca düzenleyici yapılır. Düzenleme izni yeniden paylaşma veya silmeyi içerebileceği için, büyük sayıda kişiye verilmez.

| Karşı taraf | İzin örneği | Dikkat edilmesi gerekenler |
| --- | --- | --- |
| Müşteri sorumlusu | Görüntüleyici | İndirme izni ayrı olarak denetlenir |
| Düzeltme talep eden | Görüntüleyici (yorum yapabilir) | Düzenleme verilmez |
| Ortak çalışan | Düzenleyici | Yeniden paylaşma olup olmadığı denetlenir |

## 'Bağlantıyı bilen herkes' müşteri verileri için kullanılmaz

'Bağlantıyı bilen herkes' (OneDrive 'tüm kullanıcılar'), bağlantıyı bilen giriş yapmayan bile kişilerin açabileceği anlamına gelir. Müşteri bilgisi, sözleşme veya kişisel bilgi 'kısıtlanmış' (OneDrive 'sadece eklenen kullanıcılar') olarak ayarlanır ve ismi girilen kişilere verilir.

## Süresi 'ayarlanabilecek kapsamı' anlamak ve kullanmak

Google Drive'ın süresi iş veya okul hesabı için 1 yıl içinde, klasörde yalnızca görüntüleyici şeklindedir. OneDrive'ın süresi ve şifresi eklenen bağlantıda ayarlanabilir ancak normal bağlantılarla uygulanamaz. Kaldırma tarihi takvime kaydedilir ve el ile de kaldırılır.

## Klasör ve dosya karıştırılmamalıdır

Klasör paylaşılırsa, içindeki dosyalara da izin miras olarak geçer. Google Drive'da, üst klasörden daha düşük bir izin dosyaya verilemez. Proje başına klasörler ayrılır ve kısıtlanmak istenen dosya başka bir klasöre taşınır. OneDrive'da da, üst klasör paylaşımının etkisini engelleyen bir ayar vardır.

## Sahibin aktarılması

Görevlendirilmiş kişi değişimi veya işten ayrılma sırasında, dosyanın sahibi aktarılır. Google Drive'da paylaşım menüsünden 'sahipliği devret' seçeneği kullanılır. Klasör taşınsa da içindeki dosyaların sahibi değişmediği için, dosya başına denetlenir. İş hesabında, devredilen kişi aynı kuruluşun kullanıcısıyla sınırlıdır.

## Gönderilmeden önce ve sonra denetlenir

- Giriş yapılmamış durumda, gizli pencere üzerinden bağlantı açılır ve neyin göründüğü denetlenir.
- Müşteriyle aynı izne sahip başka bir hesap (test için) üzerinden açılır ve görünen kapsam, yorum veya düzenleme imkanı denetlenir.
- Testte verilen izin hemen geri alınır.
- 'diğer bağlantı' veya eski paylaşımın kalmadığı erişim listesinde denetlenir.

## Proje bitiminde çıkartılır

Bağlantıyı devre dışı bırakmanın yanı sıra, ismi girilen kişinin izni ve eklenen bağlantı da silinir. OneDrive'da, doğrudan izin, grup, klasör veya bağlantı arasında en yüksek izin önceliklidir, bu yüzden bir ayarı düşürmek başka bir bağlantının düzenleme izni verebileceği anlamına gelir. Google Drive'da da 'erişim iznini kaldır' ile tek tek çıkarılır. Karşı tarafın kaldırması da onaylanır.

## Bağlantı sızdığında

1. Hemen bağlantı kapsamı 'kısıtlanmış' veya 'sadece eklenen kullanıcılar' olarak değiştirilir.
2. Eklenen bağlantı silinir ve gerekirse OneDrive'ın normal bağlantısı devre dışı bırakılır (yeni bir URL'ye dönüşür).
3. Paylaşım sırasında olan kişi listesi açılır ve tanınmayan kişi veya dışarıdaki kullanıcı olup olmadığı denetlenir.
4. İndirilen kopya veya yönlendirme olasılığı denetlenir.
5. Müşteri bilgisi söz konusuysa yöneticiye, müşteriye ve kişisel veri koruma sorumlusuna bildirin; kişisel veri koruma komisyonunun belgelerinden bildirim gerekip gerekmediğini kontrol edin.

Bağlantı silindiğinde, indirilen kopya silinmez. Verilen bilgi kaydedilir ve gerekirse müşteri ile iletişime geçilip kimlik bilgileri değiştirilir.

Genel paylaşım öncesi denetim için [gizli dosyanın dış paylaşımından önce denetimi](/sns-affiliate-loop/tr/2026/12/12/secure-file-sharing-for-remote-work/) ve bulut depolama seçimi için [bulut depolamada dosya paylaşılmadan önce denetimi](/sns-affiliate-loop/tr/2026/12/11/cloud-storage-sharing-checklist/) makalelerine de bakabilirsiniz.

## Kaynaklar

- Google Drive Yardım «Google Drive'da Dosya ve Klasör Paylaşma ve Erişim İzni Yönetimi Hakkında»: [sayfa](https://support.google.com/drive/answer/7166529?hl=ja) (kontrol edildi: 2026-12-12)
- Google Drive Yardım «Dosyanın Sahibini Başka Bir Kullanıcı Yapma»: [sayfa](https://support.google.com/drive/answer/2494892?hl=ja) (kontrol edildi: 2026-12-12)
- Microsoft Destek «Microsoft OneDrive'da Dosya ve Klasör Paylaşma»: [sayfa](https://support.microsoft.com/ja-jp/onedrive/share-files-and-folders-in-microsoft-onedrive) (kontrol edildi: 2026-12-12)

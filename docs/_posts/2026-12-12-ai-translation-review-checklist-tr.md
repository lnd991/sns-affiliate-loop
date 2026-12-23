---
layout: post
title: "Yapay zekâ çevirisini kullanmadan önce kontrol listesi"
description: "Yapay zekâ çevirisine özgün metni vermeden önce özgün metnin verilme şeklini, terim ve üslup belirtmesini, özel ad ve rakamların karşılaştırılmasını, geri çeviriyi, kültürel ifadeleri ve insanca son kontrolü sırayla yapma adımlarını özetliyoruz."
category: ai
translation_key: ai-translation-review-checklist
lang: tr
permalink: /tr/2026/12/12/ai-translation-review-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1307.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20review&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

Yapay zekâ çevirisi belge ve e-postaların taslağını kısa sürede hazırlar; ama anlam eksikleri, terim tutarsızlıkları ve doğal olmayan ifadeler bırakır. İş ortaklarına gönderilecek veya yayımlanacak metinlerde kullanım öncesi kontrol sırasını belirlemek gözden kaçanları azaltır. Araç seçimi için [yapay zekâ yazım aracı seçme kontrol listesi](/sns-affiliate-loop/tr/2026/12/13/ai-writing-tool-selection-checklist/), gizli bilginin ele alınışı için [yapay zekâ sohbetini güvenli kullanma kontrol listesi](/sns-affiliate-loop/tr/2026/12/13/ai-chat-work-safety-checklist/) yazılarına da bakabilirsiniz.

## 1. Amacı ve okuyucuyu belirleyin

- Şirket içi taslak mı, müşteriye gidecek belge mi, yayımlanacak yazı mı
- Okuyucu alanda bilgili biri mi, ilk kez okuyan biri mi
- Tutar, tarih, sözleşme koşulu, güvenlikle ilgili talimatlar gibi hatanın kabul edilemeyeceği kısımlar nerede

Önce taslak için mi bitmiş ürün için mi karar verin.

## 2. Özgün metni olduğu gibi verin

- Başlık, paragraf, tablo ve maddelerin yapısını bozmadan verin
- Önceki-sonraki bağlamı ile terim anlamlarının açıklamasını ekleyin
- "Aşağıdaki özgün metindir" diye talimat ile özgün metni net ayırın
- Uzun belgeleri bölüm bölüm ayırın; aynı terim listesini her seferinde ekleyin
- Özgün metindeki yazım hatalarını kendiliğinizden düzeltmeyin; anlamı değiştirecek düzeltmeleri yazardan sorun

Gizli bilgi ve kişisel bilgi olduğu gibi yapıştırılmaz; değiştirin veya öğrenmeye kullanılmayan sözleşmeli bir araç kullanın.

## 3. Terimleri ve üslubu belirtin

- Çevrilecek ve çevrilmeyecek terimleri (ürün adı, kod, URL) belirleyin
- Aynı terim aynı karşılıkla kullanılsın (örnek: workspace her yerde aynı karşılıkla yazılır)
- Üslubu belirtin (kibar resmî dil veya sade dil, hitap düzeyi, birinci şahıs)
- Çıktı biçimi ile yazımı belirtin (Markdown korunur, 13 Aralık 2026, 1.000 yen)

DeepL'nin API'si terim listesi, üslup kuralları ve çeviri belleği ile ifadeleri sabitleyebilir; Google Cloud Translation da terim listesiyle ürün adları ve belirsiz sözcüklerin karşılığını belirleyebilir.

İstek cümlesi örneği:

> Aşağıdaki Japonca metni İngilizceye çevirin. Okuyucu yurt dışındaki iş ortağıdır ve üslup kibar bir iş yazısıdır. "見積書" quotation olarak, "納品" delivery olarak sabit kalsın; tutar, tarih ve model numaraları değiştirilmesin. URL ve ürün adları çevrilmesin; belirsiz kısımlara "[doğrulanacak]" notu eklensin.

## 4. Özel adları ve rakamları karşılaştırın

Yalnızca çeviriyi okumayın; özgün metinle yan yana koyup tek tek karşılaştırın.

| Kontrol edilecek madde | Bakılacak yer |
| --- | --- |
| Kişi, şirket, ürün adları | Yazılış değişmemiş mi, resmî yazımla aynı mı |
| Model numarası, kod, URL | Çevrilmiş veya simgeleri eksilmiş mi |
| Tutar, oran | Basamak, ondalık nokta, para birimi simgesi, tam-geniş karakter değişmiş mi |
| Tarih, süre | Yıl-ay-gün sırası, süre sınırı, haftanın günü kaymış mı |
| Olumsuzluk, koşul | "…yapmaz" veya "…durumunda" tersine dönmüş mü |

Rakamları özgün metinde ve çeviride aynı değerle aratın; kişi ve ürün adlarının yazımını resmî siteden kontrol edin.

## 5. Geri çeviriyle doğrulayın

Geri çeviri, çeviriyi yeniden özgün dile çevirip anlamın özgün metinle uyup uymadığına bakma yöntemidir.

- Yalnızca sözleşme, tutar, adımlar gibi önemli paragraflarda yapın
- Öznenin, olumsuzluğun, koşulun, zamanın, miktarın değişmediğine bakın
- Özgün metinle birebir aynı cümle olması gerekmez; anlam kayması aranır
- Üslup ve doğallık değerlendirmesi için kullanılmaz

Kayan kısımları özgün metne dönüp yeniden çevirin veya birine kontrol ettirin.

## 6. Kültürel ifadelere bakın

- Atasözü ve deyimleri anlamını açıklayarak veya yakın bir ifadeyle değiştirin
- Mevsim selamları, etkinlikler, dini ifadeler okuyucunun kültürüne uygun mu kontrol edin
- Hitaplar ve isimlerin söyleniş sırası yerel alışkanlığa göre ayarlanır
- Benzetme, şaka ve reklam metni birebir çevrilmez; amaç önceliklidir
- Renk, sayı, hayvan gibi çağrışımların başka anlam taşımadığını kontrol edin

Kararsız kaldığınızda "bu ifade yerel okuyucaya nasıl ulaşır" sorusunu yapay zekâya açıklatın; kararı insan verir.

## 7. Son kontrolü insan yapın

- Hem özgün metni hem çeviriyi okuyabilen biri anlam hatasını, eksikleri ve fazladan eklemeleri kontrol eder
- Terim ve üslubun tutarlılığı ile yayımlanmaya veya gönderilmeye uygun ifadeler bakılır
- Kesinleşen terimler terim listesine geri eklenir, kimin neyi düzelttiği kaydedilir

ISO 17100:2015 çeviri hizmetlerinin kalite gereksinimlerini belirleyen bir standarttır; makine çevirisi ham çıktısı kapsam dışıdır. Yapay zekâ çevirisi taslak sayılır, temel yaklaşım insan kontrolünden geçtikten sonra kullanmaktır.

## Özet

- Amacı ve okuyucuyu belirleyin, son kontrolün insanca yapılacağı varsayımıyla kullanın
- Özgün metni yapı ve bağlamı korunarak verin; terim, üslup ve yazımı belirtin
- Özel adları ve rakamları özgün metinle yan yana karşılaştırın
- Geri çeviriyi anlam kayması kontrolünde kullanın, üslup değerlendirmesinde kullanmayın
- Kültürel ifadeleri yerel okuyucuya nasıl ulaşacağına kadar görün

## Kaynaklar

- ISO «ISO 17100:2015 Çeviri hizmetleri — Çeviri hizmetleri için gereksinimler»: [sayfa](https://www.iso.org/standard/59149.html) (kontrol edildi: 2026-12-13)
- DeepL «API belgeleri»: [sayfa](https://developers.deepl.com/docs) (kontrol edildi: 2026-12-13)
- Google Cloud «Sözlük oluşturma ve kullanma (Gelişmiş)»: [sayfa](https://cloud.google.com/translate/docs/advanced/glossary) (kontrol edildi: 2026-12-13)

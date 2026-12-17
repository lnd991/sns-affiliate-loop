---
layout: post
title: "AI görüntü üretiminde kompozyksiyon seçimi — anahtar · yerleşim · oran belirtme"
description: "AI görüntü üretiminde ”ekranın görünmesi zor”, “ayna kara geçiyor” gibi durumlar söz konusu olduğunda, model sınırı nedeni değildir. Resmi dokümanların birlikte önerdiği, kompozisyonu · ortam · atmosphere · an · ürün · bakış · ışık gibi belirgin bilgilerle ayırmak準則idir. Çalışma · belge düzeninde görüntü kullananlara, belirtilme sırası düzenlenir."
category: ai
translation_key: iteration-180-ai-image-composition
lang: tr
permalink: /tr/2026/12-15/iteration-180-ai-image-composition/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51036.svg
---

AI görüntü üretiminde “ekranın görünmesi zor”, “ayna kara geçiyor” gibi durumlar ortaya çıktığında, sebep model sınırı değildir. Resmi dokümanların birlikte önerdiği, kompozisyonu · ortam · atmosphere · an · ürün · bakış · ışık gibi belirgin bilgilerle ayırmak準則idir. Çalışma · belge düzeninde görüntü kullananlara, belirtilme sırası düzenlenir. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Kompozyksiyon seçimi · oran · anahtar · yerleşim · bakış · ışık sırasıyla ilerler">
<defs><marker id="arr180" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Uygulama ve oran</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Anahtar ve yerleşim</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Bakış ve ışık</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Bir kez bir değişiklik</text>
</svg>
<figcaption>Oranı önce karar vererek, anahtar · yerleşim yazılır, son olarak bakış düzenlenir, bir önceki bir değişiklikle düzeltir.</figcaption>
</figure>

## Kompozyksiyon üç kategoriye bölünür

OpenAI'nın görüntü üretimi hazırlama kılavuzu, önce görüntülenen şeyi belirler, ardından anahtar · kompozisyon · tarım · kısıtlama şeklinde belirtilmesi önerir. Karmaşık talepler «sahne · anahtar · detay · kısıtlama» gibi başlıklarla parçalandığında daha okunabilir olur.

| Öğe | Belirtilen şey | Örnek |
| --- | --- | --- |
| Anahtar | Ne, ekrana ne kadar büyük yer kaplar | masa ortasında dizüstü bilgisayar, ekranın üçte bir büyüklüğünde |
| Yerleşim | Ne, nerede yerleştirilir | kişi sağa doğru, pencerede sol arkada |
| Oran | Çıktının genişlik · yüksekliği oranı | uzunluk · genişlik oranı 16:9 |
| Bakış | yükseklik · mesafe · lens | göz yüksekliği, 50 mm eşdeğer yakını |
| Kısıtlama | alınmayacak şey | hiçbir metin veya logo yok |

## İlk olarak en-boy oranı belirlenir

Kompozisyon tasarlanmadan önce, çıkış en-boy oranı belirlenir. Google Cloud'un Imagen kılavuzunda, kare (1:1, varsayılan), 4:3, 3:4, 16:9, 9:16 olmak üzere beş tür açıklanmıştır. Midjourney'de «--ar», OpenAI API'de ise «size» (örneğin 1024x1024, 1536x1024, 1024x1536) şeklinde belirtilir. Özel boyutlar dikey ve yatay olarak 16'nın katı olmak zorundadır, oran ise 1:3'den 3:1'e kadar olabilir.

Oran değiştiği zaman sığılacak alan da değişir. uzun olarak çalışmak istediğinizde, kare şeklinde hazırlanmış bir kompozisyonu geniş bir biçimde uygulamak isterseniz, anahtar elements sığmaz veya daha küçük görünür. Seçilen konum aracıyla değişir, önce onaylayın.

## Kamera kelimesi «görünüş»ün ipucudur

«yakınlaşma», «ayrıdan bakış», «makro lens» gibi kelimeler kompozisyonu açıklamak için kullanılır. Japonya İçişleri Bakanlığı'nın kılavuzunda, kameranın yakınlığı (yakın · uzak), konumu (yukarıdan · aşağıdan), lensi (35 mm, 50 mm, balık göz, geniş açı, makro), aydınlatma öğelerini ayrı ayrı açıklamıştır.

Ancak, OpenAI'nın kılavuzunda, kamera belirtimi «görünüşün ipucu» olarak değerlendirilir, hassas optically işlem garanti edilmez. Sayısal değer yerine, «yakın», «uzak», «yukarıdan», «aşağıdan» belirtmek daha doğru sonuç verir.

## Anahtarın · konumunun · eklenmesini belirtin

Anahtar · nesne konulurken, konumu sadece, konumun en boyu da görülür, eylemi de ilgili olur. «Ekranın üst kısmında bir dizüstü bilgisayar» örneğinde, «bilgisayarın üst kenarı ekranın üst kenarından biraz aşağı, el ile yazılıyor» gibi ayrıntılar yazıldığında, karşıtlık artar.

## Değişiklik bir kez bir nokta

Görüntü yapımı tek bir seferde tamamlanmaz, önceki görüntü üzerine yapılan değişiklikle oluşturulur. OpenAI'nin kılavuzu, bir defada tek bir değişiklik yapma ve korunacak ayrıntıları her seferinde yeniden yazma önerir. bir özelliğin · dokunun · aydınlatma gibi tutmak istediğiniz öğeleri yazın, «yalnızca X'i değiştir» gibi açıklayın.

Birden çok öğe için «daha büyük», «daha küçük» gibi genel ifade yerine, «Boşlukta», «küçük kitchen» gibi bakış açısı belirtin. Antrpik'in kılavuzu «yapma» yerine «şeklinde yazın» önerir. Uzun metnin özetlenmesi [AI ile uzun metin özetleme kontrol listesinde] daha ayrıntılı olarak açıklanmıştır.

## Çok kısaltıldığında geri dön

Uzun cevaptan sonra karar verilemiyorsa, geri dönüp tümünü yeniden çıkarmaz, eksik olan kısmı adlandırarak ekletirsiniz.

- «Nedenleri tek tek ekle»
- «Rakam ve tarihi tamamla»
- «Karşıt seçeneği de 1 cümleyle karşılaştır»

Tümüne geri dönmek yerine, eksik olan yönü isimleterek belirtmek daha iyidir.

## Şablon olarak kullanabilirsiniz

```text
Amaç: (hangi amaç için kullanılacak)
Korunacak bilgiler: rakam · tarih · istisna · kanıt
Uzunluk: 3 cümle içinde
Biçim: madde işaretli
Yazılmayacaklar: giriş · tekrar edilen özet · genel açıklama
Bilinmeyenler: «bilinmiyor» olarak işaretle
```

Aynı talimatı tekrar kullanacaksanız, [AI araçlarını yönetmek ve kalıcı hale getirmek kontrol listesi](/sns-affiliate-loop/2026/12/13/ai-prompt-library-checklist/) gibi bir şablon olarak saklamak, her seferinde yeniden yazma işini azaltır.

## Özet

- Kompozyksiyon · anahtar · yerleşim · oran · bakış · ışık olarak üçe bölünür
- Oranı önce belirleyin, anahtar · yerleşim yazılır, bakış · ışık düzenlenir
- Değişiklik bir kez bir yapı olarak yapılır, korumak istenen öğeler açıkça belirtilir
- Çok kısaldığında, eksik olan yönü isimleterek geri ekler

## Kaynaklar

- OpenAI «Görüntü Üretimi İçin İstem Oluşturma»: [sayfa](https://platform.openai.com/docs/guides/image-generation) (kontrol edildi: 2026-12-15)
- Google Cloud «İstem Oluşturma Kılavuzu»: [sayfa](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (kontrol edildi: 2026-12-15)
- Midjourney «Parametre Listesi»: [sayfa](https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameters) (kontrol edildi: 2026-12-15)
- OpenAI «Görüntü Üretimi»: [sayfa](https://platform.openai.com/docs/guides/image-generation) (kontrol edildi: 2026-12-15)

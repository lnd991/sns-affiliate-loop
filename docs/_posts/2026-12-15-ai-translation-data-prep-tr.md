---
layout: post
title: "Yapay zekâ çevirisine verilecek verilerin düzenlenmesi — özgün metin, terim ve simgeleri hazırlama adımları"
description: "Yapay zekâ çevirisine özgün metni vermeden önce amacı belirlemeyi, gereksiz ögeleri çıkarmayı, cümleleri kısa bölümlere ayırmayı ve terim sözlüğü ile ekleme simgelerini koruyan düzenleme adımlarını topluyoruz."
category: ai
translation_key: ai-translation-data-prep
lang: tr
permalink: /tr/2026/12/15/ai-translation-data-prep/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52189.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIGBC+EQH8S2+4LJQ+5ZMCH"
affiliate_advertiser: "CJ School"

---

Yapay zekâ çevirinin sonucu tuhaflaştığında sebep yalnızca çeviri tarafında değildir; çoğu kez verilen özgün metinde bulunur. Özgün metni kısaltıp düzenlemek, terimleri belirlemek ve simgelerin yerini korumak bile çevirinin kontrolünü kolaylaştırır. Yapay zekâ çevirisine vermeden önceki düzenleme adımlarını topluyoruz. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Yapay zekâ çevirisine verilecek veriler, amaç, özgün metin, terim ve simge sırasıyla düzenlenir">
<defs><marker id="arrow-ai-translation-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Amaç</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Özgün metin</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Terim</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Simge</text>
</svg>
<figcaption>Özgün metni olduğu gibi vermezsiniz; amaç, özgün metin, terim ve simge sırasıyla düzenlersiniz.</figcaption>
</figure>

## Amacı ve okuru önce belirleyin

"Neyin için çevrildiğini" tek cümleyle yazın. Belgeleri yalnızca okumaksa genel anlam yeterlidir; müşteriye gönderilecek e-posta veya yayımlanacak duyuru metni olduğu gibi kullanılabilir doğruluk ister. Şirket içine ve müşteriye yönelik metinde açıklamayı tamamlama biçimi değişir. Üslup, tarih ve para biriminin yazılışı, çevrilip çevrilmeyeceği kararsız ürün adı da bu aşamada belirlenirse düzeltmeler azalır. Kullanım amacına göre araç seçimi [yapay zekâ çevirisinin kullanım ayrımı](/sns-affiliate-loop/tr/2026/12/15/ai-translation-when-to-use/) yazısında düzenlenmiştir.

## Özgün metinden çevrilmeyecek olanları çıkarın

PDF'den veya web sayfasından kopyalanan özgün metinde sayfa numarası, üst bilgi, içindekiler, reklam, dipnot kalıntıları ve OCR yanlış tanıması gibi çevrilmesi gerekmeyen ögeler karışır. Bunları bırakırsanız kısa parçalar topluca çevrilir ve asıl metnin bağlantısı anlaşılmaz hâle gelir. Yalnızca asıl metni çıkarın; paragraf ortasındaki satır kırılmalarını birleştirin, tek satıra sıkışmış birden çok paragrafı ayırın. Tabloyu hücre hücre kontrol edin, birleşmiş hücrelere ve boş alanlara işaret koyun. Şekil altyazısını ve tablo başlığını asıl metinden ayrı ele alın.

## Cümleyi kısaltın, paragrafı tek konuya bölün

Yapay zekâ çevirisinde cümle uzadıkça, özne atlandıkça ve gösterme sözleri arttıkça yanlış okuma kolaylaşır. Bir cümlede iki veya daha çok konu varsa anlamın kesildiği yerden bölün. "yapılmasın" koşulu veya "A durumunda B" karşılık ilişkisi bölündükten sonra da bağlantısını korusun. "bu", "o", "aynı şirket" gibi sözler somut adla değiştirilir. Bir paragrafa yalnızca tek konu koyun; adımları madde listesine geçirin. Başlığı asıl metinle karıştırmayın; bağımsız kısa cümle yaparsanız çeviride de yapı korunur.

## Terim sözlüğünü ve yazım kurallarını önce kurun

Özel adları ve iş terimlerini çevirmeden önce belirleyin. Cloud Translation'ın terim sözlüğü alanı özgü terimleri tutarlı çeviren bir sözlüktür; tek söze veya beş sözcüğün altındaki kısa ifadelere uygundur. Dosya olarak TSV, CSV ve TMX kullanılabilir; TSV/CSV başlık satırı olmadan girilir, dil kayıt anında belirtilir. Varsayılan olarak büyük ve küçük harf ayrımı yapılır. DeepL'nin terim sözlüğüne de TSV/CSV karşılıklı çeviriler girilebilir; boyutu ve tek maddenin uzunluğu sınırlıdır. Azure Translator'ın belge çevirisi de CSV, XLIFF ve TSV terim sözlüklerini destekler. Ürün adını, şirket adını, görev unvanını ve çevrilmeyecek kısaltmaları içine koyun; hitap, tarih biçimi ve birim yazımını da ayrı tabloya toplayın.

## Ekleme simgelerini ve biçimi bozmayın

Biçim ve simgeler, çeviride kaybolmaya veya kaymaya yatkın bölümlerdir. HTML etiketleri, Markdown simgeleri, ekleme değişkenleri ({name} gibi), URL, e-posta adresi, kod ve dosya adı çevrilecek hedef değildir. Bulunuyorsa benzersiz geçici simgeyle değiştirip çevirin, çeviriden sonra geri koymanız kesin sonuç verir. Geçici simge asıl metinde bulunmayan bir dizi olsun ve karşılık tablosunu bırakın. Tabloda sütun sırasını düzgün tutun; satır sonu kodunu ve karakter kodunu (UTF-8) da kontrol edin.

## Göndermeden önce kontrol listesi

Göndermeden önce aşağıdaki maddeleri yukarıdan kontrol edin.

| Kontrol yeri | Sık görülen bozulma | Vermeden önceki önlem |
| --- | --- | --- |
| Ad, iletişim bilgisi, müşteri adı | Kişisel bilgi veya gizliliğin özgün metinde kalması | Değiştirip silin; hizmet tarafındaki ele alınışı kontrol edin |
| Başlık ve satır sonu | Paragrafın ortadan kesilmesi | Paragraf birimine dönün; başlığı ayırın |
| Terim | Aynı sözün farklı çevrilmesi | Terim sözlüğüne girin; çevrilip çevrilmeyeceğini belirleyin |
| Simge ve değişken | Etiketlerin veya { } işaretlerinin kaybolması | Benzersiz geçici simgeyle değiştirip çeviriden sonra geri koyun |
| Rakam, tarih, birim | Basamak ayırıcının veya biçimin değişmesi | Biçimi belirleyin; çeviriden sonra özgün metinle karşılaştırın |

Kişisel Bilgileri Koruma Komisyonu üretken yapay zekâ hizmetlerinin kullanımına uyarı yayımladı. Ad veya iletişim bilgisi içeren özgün metni göndermeden önce hizmet tarafındaki ele alınışı kontrol edin; gerekiyorsa çıkarın veya değiştirin. Dosya adını, oluşturanı, değişiklik geçmişini ve gizli satırlarla sütunları da kontrol edin.

## Özet

- Amacı ve okuru belirleyip çevrilecek kapsamı daraltın
- Çevrilmeyecek ögeleri çıkarın; cümleyi kısaltın, paragrafı tek konuya indirin
- Terim sözlüğünü ve yazım kurallarını önce kurun; ekleme simgelerini geçici simgeyle koruyun
- Göndermeden önce kişisel bilgiyi kontrol edin; çeviriden sonra özgün metinle yan yana bakın

Yapay zekâya vermeden önceki genel veri düzenlemesi yapay zekâ sohbetine verilecek verilerin düzenlenmesi yazısına, çevirinin kontrolü [yapay zekâ çevirisinin kontrol adımları](/sns-affiliate-loop/tr/2026/12/15/ai-translation-review-check/) yazısına bakın.

## Kaynaklar

- Kişisel Bilgileri Koruma Komisyonu «Üretken yapay zekâ hizmetlerinin kullanımına ilişkin uyarılar»: [sayfa](https://www.ppc.go.jp/news/careful_information/230602_AI_utilize_alert) (kontrol edildi: 2026-12-15)
- Google Cloud «Terim sözlükleri oluşturma ve kullanma (Gelişmiş)»: [sayfa](https://cloud.google.com/translate/docs/advanced/glossary) (kontrol edildi: 2026-12-15)
- Microsoft Learn «Azure Translator belge çevirisi nedir?»: [sayfa](https://learn.microsoft.com/en-us/azure/ai-services/translator/document-translation/overview) (kontrol edildi: 2026-12-15)
- DeepL «Terim sözlüğü oluşturma»: [sayfa](https://developers.deepl.com/docs/api-reference/glossaries) (kontrol edildi: 2026-12-15)

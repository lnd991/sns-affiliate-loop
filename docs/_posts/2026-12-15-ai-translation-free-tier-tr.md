---
layout: post
title: "Yapay zekâ çevirisinde ücretsiz kotayı anlamak — karakter sayısı, özellik ve verilerin ele alınışıyla karşılaştırmak"
description: "DeepL'in ücretsiz sürümü, Google Cloud Translation ve Azure Translator'ın resmî bilgilerine dayanarak ücretsiz kotanın karakter sayısını, kullanılabilen özellikleri, sayma farkını, kendi kullanım amacınıza yetip yetmeyeceğinin hesabını ve yapıştırmadan önce veri kontrolünü düzenliyoruz."
category: ai
translation_key: ai-translation-free-tier
lang: tr
permalink: /tr/2026/12/15/ai-translation-free-tier/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52194.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIGBC+EQH8S2+4LJQ+5ZMCH"
affiliate_advertiser: "CJ School"

---

Yapay zekâ çevirisinde "ücretsiz kullanılabilir" ifadesinin içeriği hizmete göre tamamen değişir. Ekrandan kullanılan çeviri aracı ayın karakter sayısı ve özellikle sınırlanırken API ayın ücretsiz payı veya saat başı üst sınırla sınırlanır. Yalnızca rakam karşılaştırması özellik ve üst sınır farkını gözden kaçırır. Burada her şirketin resmî sayfasında kontrol edilebilen kapsam üzerinden ücretsiz kotayı okuma yöntemini ve yetip yetmeyeceğini sağlama adımlarını düzenliyoruz. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Ücretsiz kota, karakter sayısı, kullanılabilen özellik, verilerin ele alınışı ve kullanım amacına yeterlilik sırasıyla kontrol edilir">
<defs><marker id="arrow-ai-translation-free-tier" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Karakter sayısı</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Kullanılabilen özellik</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Verilerin ele alınışı</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Amaca göre karar</text>
</svg>
<figcaption>Karakter sayısının büyüklüğüyle yetinmezsiniz; özellik ve verilerin ele alınışını da sırayla kontrol edersiniz.</figcaption>
</figure>

## Ücretsiz kota «karakter sayısı, özellik, verilerin ele alınışı» üçlüsüyle belirlenir

Ücretsiz kota, karakter sayısı, özellik ve verilerin ele alınışı olarak üçe ayrılıp görülür. Karakter sayısının ay başı mı saat başı mı olduğu uzun süreli kullanımdaki davranışı değiştirir. Metin çevirisi yapılabilse bile dosya çevirisi, terim sözlüğü ve düzen koruması ayrı kota olabilir. Ücretsiz sürümde girilen içeriğin ele alınışı ücretli sürümden farklı olabildiğinden verilerin ele alınışı karakter sayısından önce kontrol edilir.

## Araç tipi ücretsiz kota: DeepL'in ücretsiz sürümü

DeepL'nin fiyat sayfasında ücretsiz sürümün metin çevirisi ayda 50 bin karakter, dosya çevirisi ayda bir kez olup dosya başı 5 MB, terim sözlüğü tek adet (dil çifti başına beş madde) ve kayıtlı çeviri bir adet olduğu belirtilir. Metni ekranda çevirmek için yeterlidir; ancak PDF veya Word'ü her gün çevirme kullanımına uygun değildir. Dosya çevirisi sayısı, ücretsiz sürümün yetip yetmeyeceğinin sınırını oluşturur.

## API tipi ücretsiz kota: Google Cloud Translation ve Azure Translator

API'de de ücretsiz pay bulunur. Google Cloud Translation'ın fiyat sayfasında Basic ve Advanced'in ikisinde de ilk ay 500 bin karaktere kadar ücretsiz olduğu, her ay 10 dolarlık kredi olarak uygulandığı belirtilir. Kredi Basic ile Advanced'in toplamıdır; devir yoktur ve biçimlendirilmiş belge çevirisine uygulanmaz. Azure Translator'ın fiyat sayfasında ücretsiz F0 katmanında ayda 2 milyon karaktere kadar (standart çeviri ile özel çevirinin öğreniminin birleşimi) ücretsiz olduğu belirtilir. Ancak Microsoft Learn'ün sınırlar sayfasında F0'ın saat başı 2 milyon karakter, istek başı bütün hedef diller toplam 50 bin karakter olduğu yazılıdır. API ücretsiz kotayı aşınca ücretlendirileceğinden kartın kayıt durumunu ve harcama üst sınırı ayarını önce kontrol edin.

## Aynı belgede bile karakter sayısının sayılışı farklıdır

Karakter sayısının sayılışı da hizmete göre değişir. Google boşlukları da içerek tek karakter (kod noktası) birimiyle sayar; isteğe dahil edilen çevrilmemiş karakterler de kapsamdadır. Azure hedef dil başına sayar; örneğin 3.000 karakterin üç dile çevrilmesi 9.000 karakter olarak ele alınır. DeepL ayın toplam karakter sayısıyla sınırlar. Aynı belgede bile çevrilecek dil sayısı veya boşluk bulunup bulunmaması tüketimi değiştirdiğinden basit karşılaştırma olmaz.

## Kendi kullanım amacınıza yetip yetmeyeceğini hesaplayın

Önce sık çevirdiğiniz belgenin karakter sayısını kelime işlemcinin karakter gösterimiyle sayın; sefer başı karakter sayısını ayın tekrar sayısıyla çarpın. 10 bin karakterlik belgenin ayda beş kez çevrilmesi toplam 50 bin karakter eder; DeepL'in ücretsiz sürümünün ay kotasıyla aynı büyüklüktedir. Dosya çevirisi karakter sayısından ayrı olarak sayı kotasını da tüketir. Üst sınıra yaklaşınca isteği kısa bölümlere ayırın, çevrilecek dili daraltın, başka hizmeti birlikte kullanın sırasıyla başvurun. Neyin hangi araca bırakılacağı [yapay zekâ çevirisinin kullanım ayrımı](/sns-affiliate-loop/tr/2026/12/15/ai-translation-when-to-use/) yazısında, yapay zekâ sohbeti tarafındaki ücretsiz kotayla farkı yapay zekâ sohbetinin ücretsiz kotasını anlamak yazısında toplanmıştır.

## Ücretsiz kotayı kullanmadan önce kontrol edilecek verilerin ele alınışı

Girilen özgün metnin ele alınışı ücretsiz sürümle ücretli sürümde aynı olmayabilir. DeepL'nin karşılaştırma tablosunda ücretsiz sürümde "öğrenimde kullanılmaz" maddesi bulunmazken ücretli planda bulunur. Müşteri adı, sözleşme öncesi belge ve personel bilgisi gibi şeyleri yapıştırmadan önce şirket kuralları ile gizlilik politikasını kontrol edin; gerekiyorsa özel adları değiştirin. Çevirinin kontrol adımları [yapay zekâ çevirisinin kontrol adımları](/sns-affiliate-loop/tr/2026/12/15/ai-translation-review-check/) yazısında toplanmıştır.

## Özet

- Ücretsiz kotada karakter sayısını, özelliği ve verilerin ele alınışını birlikte görün
- DeepL'in ücretsiz sürümü ayda 50 bin karakter ve dosya ayda bir kez; API'de Google ayda 500 bin karakter, Azure'ın F0'ı ayda 2 milyon karakter
- Karakter sayısının sayılışı hizmete göre değişir; çevrilecek dil sayısı ve boşluk tüketimi değiştirir
- Kendi belgenizin karakter sayısı ile ayın tekrarından hesaplayın; sınır yakınsa bölme ve birlikte kullanımla başvurun
- Gizli belgeyi ücretsiz sürüme yapıştırmadan önce öğrenim kullanım ayarı ile koşulları kontrol edin

## Kaynaklar

- DeepL «Fiyatlandırma»: [sayfa](https://www.deepl.com/en/pro) (kontrol edildi: 2026-12-15)
- Google Cloud «Cloud Translation fiyatlandırması»: [sayfa](https://cloud.google.com/translate/pricing) (kontrol edildi: 2026-12-15)
- Microsoft Learn «Hizmet sınırları - Translator»: [sayfa](https://learn.microsoft.com/en-us/azure/ai-services/translator/service-limits) (kontrol edildi: 2026-12-15)
- Microsoft Azure «Foundry Tools'da Azure Translator fiyatlandırması»: [sayfa](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/translator/) (kontrol edildi: 2026-12-15)

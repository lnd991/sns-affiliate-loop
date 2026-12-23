---
layout: post
title: "Yapay zekâ görsel üretimine verilecek verilerin düzenlenmesi — malzeme, biçim, hak ve kayıt sırayla hazırlanır"
description: "Yapay zekâ görsel üretimine referans görselleri veya malzemeleri vermeden önce kullanım amacı ile çıktı biçiminin kararlaştırılmasını, malzemelerin görev ayrımını, dosya biçimi ve boyutun eşitlenmesini, hak ve kişisel bilginin kontrolünü, üretim kaydının tutuluşunu özetliyoruz."
category: ai
translation_key: ai-image-data-prep
lang: tr
permalink: /tr/2026/12/15/ai-image-data-prep/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52187.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20data%20prep&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

Yapay zekâ görsel üretimi yalnızca istemin verildiği bir iş değildir. Mevcut fotoğrafın düzenlenmesi veya kişi ile ürün referans görsellerinin birleştirilmesi gibi elde bulunan malzemenin girişe verildiği durumlar artıyor. Malzeme adları veya biçimleri karışıksa hangi görselin ne görevi olduğu anlaşılmaz, yeniden üretim artar. Vermeden önce verileri amaç ve çıktı, malzemenin görevi, biçim ve boyut, hak ve kayıt olmak üzere dört bölüme ayırıp düzenleme adımlarını özetliyoruz. 

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Görsel üretimine verilecek verilerin düzenlenmesi, amaç ile çıktı, malzemenin görevi, biçim ve boyut, hak ve kayıt sırasıyla ilerler">
<defs><marker id="arraidataprep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Amaç ve çıktı</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Malzemenin görevi</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Biçim ve boyut</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Hak ve kayıt</text>
</svg>
<figcaption>Amacı belirleyip malzemeyi seçtikten sonra biçimi düzenleyip hak kontrolü ile kaydı bir bütün olarak tamamlayın.</figcaption>
</figure>

## Önce kullanım amacı ile çıktı biçimini belirleyin

İlk olarak görselin neye kullanılacağını belirleyin. Blog kapak görseli, belge illüstrasyonu, sosyal medya gönderisi veya ürün kırpımı için gereken en-boy oranı ve çözünürlük farklıdır. OpenAI'nin görsel üretim kılavuzunda çıktı boyutu olarak 1024x1024 (kare), 1536x1024 (en geniş), 1024x1536 (boy uzun) gibi ölçüler gösterilir; özel boyut en ve boyda 16'nın katı, oran 1:3 ile 3:1 arasıdır. Google Cloud'nun Imagen kılavuzunda da 1:1, 4:3, 3:4, 16:9 ve 9:16 oranları düzenlenmiştir. Saydamlık gerekiyorsa PNG veya WebP seçilir. Hangi görselde yapay zekâ kullanılacağı kararı [yapay zekâ görsel üretiminin kullanım ayrımı](/sns-affiliate-loop/tr/2026/12/15/ai-image-when-to-use/) yazısında düzenlenmiştir.

## Malzemeleri göreve göre ayırın

Referans görselleri yığıp vermek yerine tek tek görev belirleyin. OpenAI'nin istem kılavuzu her giriş görselini numara ile amacı (konu, üslup, kıyafet, arka plan gibi) ile tanımlayıp nasıl birleştirileceğini, hangi ögenin nereye taşınacağını anlatmayı önerir. Klasörleri konu, üslup, arka plan, yazı diye ayırın, dosya adına da görevi koyun. Tekrar veya eski sürüm karışmaması için her görevde en güncel 1-2 görselle sınırlayın.

| Malzeme | Görev örneği | Vermeden önce kontrol |
| --- | --- | --- |
| Kişi fotoğrafı | Konu, kıyafet | Kişinin onayı, arka planda görünenler |
| Ürün fotoğrafı | Biçim, doku | Model numarasının güncelliği, arka plan |
| Logo ve yazı | Hava, kısıt | Kullanım hakkı, üretim sonrası üstüne konulamayacağı |
| Referans görsel | Üslup, renk düzeni | Geliş yeri, ticari kullanım izni |

## Dosya biçimi ve boyutunu eşitleyin

Yapay zekâya vermeden önce biçimi, piksel sayısını, en-boy oranını ve dosya boyutunu kontrol edin. OpenAI'nin görsel üretim kılavuzuna göre düzenleme girişi PNG, JPEG, WebP gibi raster görsellerdir; SVG çıktı alınsa bile giriş raster varsayılır. İşaret katmanı (daire içine alma talimatı için saydam görsel) kullanıldığında kaynak görselle aynı genişlik ve yükseklikte saydam PNG hazırlanır. Kaynak görsel ile ek görselin her biri en fazla 16.777.216 piksel, ek dosyası 50 MB'dir. Maske biçimi ve boyutu modele veya uç noktaya göre değişir; hizmet özelliklerini kontrol edin. Saydamlık gerekiyorsa arka planı kırpılmış PNG hazırlayıp çıktıda saydamlığın kaybolup kaybolmadığını gözle kontrol edin. Dosya adı tarih, amaç, görev ve sıra numarası birleşiminde olursa kayıtla karşılaştırma kolaylaşır. Kompozisyon belirtme için [yapay zekâ görsel üretiminde kompozisyon belirtme püf noktaları](/sns-affiliate-loop/tr/2026/12/15/iteration-180-ai-image-composition/) yazısı da faydalı olur.

## Hakları ve kişisel bilgiyi kontrol edin

Malzemede görünen kişilerin onayı ile görselin kullanım izni işin içine girer. Kişi görünen fotoğraflar yalnızca kişinin onaylı olanlarla kullanılır; sosyal medyadan veya arama sonuçlarından derlenen görseller kullanılmaz ilkesidir. Müşteri fotoğrafları, gizli belgeler, başkalarının eserleri veya logoları için de şirket içi kurallar ile hizmetin koşulları kontrol edilir. Kişisel bilginin ele alınışı Kişisel Bilgileri Koruma Komisyonu'nun «Kişisel Bilgilerin Korunması Kanunu vb.» sayfasından kontrol edilebilir. Fotoğrafta çekim yeri ve zaman gibi ek bilgiler kalır; verilecek kopyadan gereksiz bilgileri çıkarın, kaynak dosyayı ayrıca saklayın. Bulut kullanıldığında öğrenmeye kullanılmayan ayar veya saklama süresini de kontrol edin. Anonimleştirme adımları yapay zekâya vermeden önce veriyi anonimleştirme kontrol listesinde toplanmıştır.

## Üretim kaydını bırakın

Yeniden üretimi azaltmak için ne verildiğini ve ne çıktığını bırakın. Karşılaştırmadan önce temsili istem, referans görseller ve çıktıyı ölçüt olarak saklayın; sonraki farkları karşılaştırmak kolaylaşır. Karşılaştırırken istem, referans görseller, boyut, kalite ve çıktı biçimini eşitleyip birer birer koşulu değiştirin. Tabloya tarih, amaç, model adı, istem, referans görsellerin dosya adı ile geliş yeri, en-boy oranı, çıktı dosya adı ve seçilme sebebi yazılır. Aynı çıktıyı yeniden elde etmek istediğinizde seed gibi rastgele sayı ayarının kullanılabileceğini resmî belgelerden kontrol edin (destek hizmete göre değişir).

## Özet

- Kullanım amacı ile çıktı biçimini (oran, boyut, saydamlık) önce belirleyin
- Referans görselleri göreve göre ayırıp en güncel 1-2 görselle sınırlayın
- Biçim, piksel ve boyut sınırlarını kontrol edip kaynak dosyayı koruyun
- Kişi, hak ve kişisel bilgi kontrolü ile üretim kaydını birlikte bırakın

## Kaynaklar

- OpenAI «Görsel istemleri (Image prompting)»: [sayfa](https://developers.openai.com/api/docs/guides/image-prompting) (kontrol edildi: 2026-12-15)
- OpenAI «Görsel üretimi (Image generation)»: [sayfa](https://developers.openai.com/api/docs/guides/image-generation) (kontrol edildi: 2026-12-15)
- Google Cloud «Imagen istem kılavuzu»: [sayfa](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (kontrol edildi: 2026-12-15)
- Kişisel Bilgileri Koruma Komisyonu «Kişisel Bilgilerin Korunması Kanunu vb.»: [sayfa](https://www.ppc.go.jp/personalinfo/) (kontrol edildi: 2026-12-15)

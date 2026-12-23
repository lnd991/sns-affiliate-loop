---
layout: post
title: "Yapay zekâ çevirisinde çıktıyı doğrulamak — geçme ölçütü ile hata sınıflamasından başlayan değerlendirme adımları"
description: "Yapay zekâ çevirinin metnini nereye kadar kabul edeceğinizi önce belirlemeyi, hataları sınıflandırıp saymayı, örnek seçimi ile kayıt yöntemini eşitlemeyi ve aynı koşullarla karşılaştırılabilir kılmayı amaçlayan adımları düzenliyoruz."
category: ai
translation_key: ai-translation-verify-output
lang: tr
permalink: /tr/2026/12/15/ai-translation-verify-output/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52179.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20verify%20output&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

Yapay zekâ çevirinin metni doğal görünse bile anlamı ters dönmüş veya bir rakamı eksik olabilir. Tersi olarak hafif gündelik anlatım da okurun anlayıp doğru davranmasına yetiyorsa yeterlidir. Bu yüzden "iyi görünüyor mu" değil, kullanım amacına göre geçme ölçütünü önce belirleyip hataları sınıflandırarak sayar ve her seferinde aynı adımlarla karşılaştırılabilir bir biçime koyarsınız. 

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Yapay zekâ çevirinin doğrulaması, geçme ölçütünü belirlemek, hataları sınıflandırmak, örnekleri kontrol etmek, kaydedip karşılaştırmak sırasıyla ilerler">
<defs><marker id="arr-ai-translation-verify-output" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Ölçütü belirleyin</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Hataları sınıflandırın</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Örnek kontrolü</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Kayıt ve karşılaştırma</text>
</svg>
<figcaption>Doğrulama ölçütten başlar; sayılan hata ile koşulu kaydedip sonraki seferle aynı ölçüyle karşılaştırırsınız.</figcaption>
</figure>

## Önce "geçme" ölçütünü belirleyin

Önce değerlendirme ölçütünü belirleyin. Kimin okuyacağı belge olduğu, yanlış giderse ne olacağı, nereye kadar hatanın kabul edileceği çeviriyi görmeden söze bağlanır. Sözleşme, sağlık ve güvenlik metninde tek önemli hata bile başarısızlık; duyuru e-postasında hafif birkaç hata kabul, gibi bir çizgi çekilir. Ölçüt sonradan belirlenirse çizgi çevirinin izlenimine göre kayar. Özgün metnin verilme yöntemi [yapay zekâ çevirisini kullanmadan önce kontrol listesi](/sns-affiliate-loop/tr/2026/12/12/ai-translation-review-checklist/)nde düzenlenmiştir.

## Hataları sınıflandırıp sayın

Yalnızca "yer yer tuhaf" diye kaydederseniz sonraki seferle karşılaştırılamaz. MQM'in hata türbilimi terim, doğruluk, dil geleneği (akıcılık), üslup, yerel kullanım, okura uyum ile tasarım ve işaretleme olmak üzere yedi büyük boyuttan kurulur. Kullanım amacına göre maddeleri daraltıp her seferinde aynı maddeleri kullanın. Doğruluk "eksik, ekleme, yanlış çeviri", terim "belirtilen karşılıktan farklı" gibi belirtiyi kısa ekleyin. Aynı yere birden çok hata yığılırsa sayı şişer; en ağır olanını tek tutun. Özgün metnin kendisi şüpheliyse çeviri hatasından ayrı bir sütuna ayırın.

| Boyut | Bakılan örnek | Gözden kaçması kolay nokta |
| --- | --- | --- |
| Doğruluk | Yadsımanın ters dönmesi, koşulun eksilmesi, öznenin karışması | Akıcı okunduğundan anlam kayması göze batmaz |
| Terim | Ürün adı, unvan ve iş terimlerinin karşılıklarının dağınıklığı | Eş anlamlıyla değişince ayrı şey gibi görünmesi |
| Yerel kullanım | Tarih, para birimi, adres ve birim biçimi | Özgün metnin biçiminin olduğu gibi kalması |
| Tasarım ve işaretleme | Başlık, tablo satırı, bağlantı, Markdown simgeleri | Yalnızca çevirinin yapıştırılıp yapının bozulması |

## Bütün metni okumak mı, örnek seçmek mi

MQM'in kılavuzu, bütün metni değerlendirmenin en güvenli olduğunu ancak maliyet yüzünden örnek değerlendirmenin yaygın olduğunu açıklar. Seçim yöntemi rastgele ile katmanlıdır. Katmanlıda başlık veya giriş bölümü, tablo, altyazı, dipnot ile makine çevirisinin bırakıldığı bölümler gibi risk eğriliğini gözeterek seçilir. Seçim yöntemi ile kapsamı kaydedip sonraki seferde de aynı koşulu tutarsınız. Her seferinde farklı bölümü okursanız iyileşip iyileşmediğini veya kolay mı olduğunu ayıramazsınız.

## Rakam, özel ad ve yapıyı kurala bağlı karşılaştırın

İnsan okumasından önce belirlenmiş karşılaştırmayı bitirirsiniz. Özgün metinle çevirinin rakamlarını yan yana koyup tutarın, tarihin, model numarasının ve oranın tutup tutmadığına bakırsınız. URL, kod ve ürün adının çeviride değişip değişmediğini de aramayla sağlarsınız. Başlık sayısını, tablonun satır ile sütununu, madde listesinin madde sayısını da sayarsınız. Tablo sayılarının sağlaması yapay zekânın kurduğu tablonun sayılarını sağlama adımlarıyla olduğu gibi kullanılır. Bu aşamanın hatalarını "kurala bağlı kontrol" olarak insan değerlendirmesinden ayırıp kaydederseniz çevirinin kalitesini ile işin kalitesini ayrı görürsünüz.

## Karşılaştırılabilir biçimde kaydedin

Tek bir değerlendirmede model adı ile sürümü, tarih, istem, terim sözlüğü veya üslup belirlemesi, özgün metin, çeviri, yargılayan kişi, her hatanın türü ile ağırlığı ve geçip geçmediği bırakılır. Terim sözlüğünü veya üslup kuralını düzelttiğinizde aynı deneme kümesiyle yeniden çevirip önceyi ve sonrayı karşılaştırırsınız. DeepL'nin API'si terim sözlüğüyle karşılığı sabitler, üslup kurallarıyla tarih, rakam ve noktalama biçimini belirleyebilir, çeviri belleğiyle onaylanmış çeviriyi yeniden kullanabilir. Ayarı değiştirdiğinizde iyiye giden bölümü ile kötüye giden bölümü ikisini de görüp kabul kararını verirsiniz. Yeniden çevirmek mi elle düzeltmek mi olduğu da hatanın türüyle ayrılır. Terim terim sözlüğüne, üslup elle düzeltmeye gider; anlam bozulan bölüm koşul değiştirilip yeniden çevrilir.

## Sık görülen tuzaklar

- Akıcılığın çekimine girip anlam hatasını gözden kaçırmak
- Yapay zekâya kendi çevirisini notlandırmak ve sonucu olduğu gibi geçmek saymak
- Ters çeviride dönen cümlenin benzemesini tek kanıt yapmak
- Deneme kümesini her seferinde değiştirip iyileşmeyi karşılaştırılamaz kılmak

Sonda [yapay zekâ çevirisinin kontrol adımları](/sns-affiliate-loop/tr/2026/12/15/ai-translation-review-check/) yazısındaki gibi özgün metni ile çeviriyi yan yana koyup bitirirsiniz.

## Özet

- Geçme ölçütü çeviriyi görmeden önce belirlenir
- Hatalar aynı tür ile ağırlıkta sayılır
- Örneğin seçim yöntemi kaydedilir; her seferinde aynı koşul tutulur
- Rakam ile yapı kurala bağlı karşılaştırılıp insan değerlendirmesinden ayrı bırakılır
- Ayar değişince aynı deneme kümesiyle önce ve sonra karşılaştırılır

## Kaynaklar

- MQM Council «MQM hata türbilimi»: [sayfa](https://themqm.org/mqm-pillars/typology/) (kontrol edildi: 2026-12-15)
- MQM Council «Örnekleme»: [sayfa](https://themqm.org/guidance/sampling/) (kontrol edildi: 2026-12-15)
- Japonya Çevirmenler Birliği (JTF) «Çeviri kalitesi değerlendirme kılavuzu»: [sayfa](https://www.jtf.jp/tips/translation_quality_guidelines) (kontrol edildi: 2026-12-15)
- DeepL «Özelleştirme»: [sayfa](https://developers.deepl.com/docs/customize/overview.md) (kontrol edildi: 2026-12-15)

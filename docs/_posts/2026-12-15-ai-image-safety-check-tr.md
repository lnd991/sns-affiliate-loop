---
layout: post
title: "Yapay zekâ görsel üretimini güvenli kullanma kontrolü — giriş, istem, çıktı ve köken sırasıyla sağlamak"
description: "Yapay zekâ görsel üretiminde malzemeyi girmeden önce bakılacak noktaları, kaçınılacak istemleri, çıktının kontrolünü, köken ve kaydın bırakılışını evden çalışmada veya yan işte kullanım durumlarına göre düzenliyoruz."
category: ai
translation_key: ai-image-safety-check
lang: tr
permalink: /tr/2026/12/15/ai-image-safety-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52172.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20safety%20check&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

Yapay zekâ görsel üretimi kolaydır; buna karşılık girilen malzeme, verilen istem, ortaya çıkan görsel ve sonrasındaki ele alınışın her adımında kontrol edilecek bir nokta vardır. Evden çalışmada veya yan işte görsel üretirken üretimin öncesi ve sonrasında neyin sağlanacağını "giriş, istem, çıktı, köken" olmak üzere dört bölüme ayırıp düzenliyoruz. 

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Yapay zekâ görsel üretiminin güvenlik kontrolü giriş, istem, çıktı ve köken sırasıyla yapılır">
<defs><marker id="arr-ai-image-safety-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Giriş</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-safety-check)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. İstem</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-safety-check)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Çıktı</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-safety-check)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Köken</text>
</svg>
<figcaption>Üretmeden önce giriş ile istemi, ürettikten sonra çıktı ile kökeni kontrol edersiniz.</figcaption>
</figure>

| Aşama | Kontrol edilecek şey | Gözden kaçması kolay nokta |
| --- | --- | --- |
| Giriş | Malzemenin hakları, kişinin onayı, kişisel bilgi bulunup bulunmadığı | Yüz fotoğrafının veya çalışan kartının göründüğü hâlde gönderilmesi |
| İstem | Gerçek kişi, marka ve aldatıcı içerikten kaçınmak | Havayı kastederken belirli bir kişiye yaklaşması |
| Çıktı | Yazı, rakam, parmak, logo ve betimlenişteki eğrilik | Temiz görünüp kontrolün atlanması |
| Köken | Üst veri, üretim kaydı, yayımlamadan önce yeniden kontrol | Paylaşım sonrası üst verinin kaybolması |

## Girmeden önce malzemenin kaynağını ve haklarını sağlayın

Referans görselleri, yüz fotoğrafları, müşteri belgeleri ve logolu fotoğraflar girildiği anda dış hizmete gönderilir. Malzemenin sizin üretiminiz olup olmadığını, kişinin onayının bulunup bulunmadığını, iş verisinin dışarı gönderilip gönderilemeyeceğini önce kontrol edin. Yüz fotoğrafı, çocuk görünen fotoğraf veya çalışan kartı görünen görseller özellikle dikkatli ele alınır. OpenAI'nin kullanım politikası da başkalarının mahremiyetini ihlal eden kullanımı ve onsuz benzer kişi görünümünün kullanılmasını yasaklar. Vermeden önceki düzenleme [yapay zekâ görsel üretimine verilecek verilerin düzenlenmesi](/sns-affiliate-loop/tr/2026/12/15/ai-image-data-prep/) yazısında toplanmıştır.

## İstem, "üretilebilecekler"den belirlenir

Gerçek bir kişiye benzetilmiş görseller, reşit olmayanları cinsel biçimde betimleyen içerikler, insanları kandıran sahte belge görselleri ve marka logosunu aynen yeniden üreten istemlerden kaçının. OpenAI'nin kullanım politikası kişinin onsuz benzer görünümünün veya sesinin gerçeklik izlenimi verecek biçimde kullanılmasını yasaklar. Google'nin üretken yapay zekâ yasak kullanım politikası da kandırma amaçlı kişiden kişiyi taklit etmeyi ve yalnızca insan yapımı sanarak yanıltan kaynak karışmasını sayar. Aktarılacak içeriği önce yazın; kişiye veya markaya dayanmadan anlatılabileceğini düşünün.

## Engellendiğinde kaçamak yol aramak yerine istemi değiştirin

Güvenlik filtresi üretimi durdurabilir. Sözleri farklı söyleyip boşluk aramak yerine amaca dönüp istemi yeniden kurun. Google'nin politikası da güvenlik filtresini veya kötüye kullanım önlemlerini aşma davranışını yasaklar. Açıklama şemasıysa gerçek kişiyi soyut biçimle değiştirmek, fotoğraf yerine tablo veya şema ile anlatmak gibi seçenekleri seçin. Eğitim, kayıt, bilim ve sanat hassasiyetinden istisna tanınabilir; ancak bunu kendiniz karar vermeyin, hizmetin gösterdiği işleyişe uyun.

## Çıktıda olgu ve görünüşü birlikte kontrol edin

Üretilen görselde ilk bakışta temiz olsa da parmak veya yazıların bozulması, sayının tutmaması, gerçek logo veya kişiye benzeme gibi şeyler olabilir. Belge veya yazıda kullanacaksanız görünen kişileri, arka planı, yazıları ve rakamları tek tek kontrol edin. Kişilerin betimlenişinde rol, yaş, cinsiyet ve vatandaşlığın belirli bir hayale kayıp kaymadığını da gözden geçirin. Yazıyı tam olarak okutmak istenen şemalarda veya ögelerin yerinin anlam taşıdığı şemalarda uygun olmayabilir. Nerede kullanılacağı kararı [yapay zekâ görsel üretiminin kullanım ayrımı](/sns-affiliate-loop/tr/2026/12/15/ai-image-when-to-use/) yazısına faydalı olur.

## Kökeni ve kaydı bırakıp yayımlamadan önce gözden geçirin

C2PA, dijital içeriğin kaynağı ile düzenlemeleri kaydetmek için Content Credentials teknik standardını sunar. Destekleyen hizmetlerde üretimin köken bilgisi eklenir; ancak sosyal medyaya paylaşınca üst veri kaybolabilir. Hizmet adı, model, tarih, istem, referans malzemeler, düzeltme geçmişi ve kontrol eden kişiyi tabloya bırakın; görselin değiştirilip silinebilir durumunu koruyun. Telif hakkıyla ilişkisi için Kültür İşleri Ajansı'nın "Yapay zekâ ve telif hakkı hakkında" görüşü ile kontrol listesi ve kılavuzu da faydalıdır. Yayımlama ve teslim öncesi hak kontrolü [yapay zekâ ile görsel üretmeden önce güvenlik kontrol listesi](/sns-affiliate-loop/tr/2026/12/12/ai-image-generation-safety-checklist/) doğrultusunda yürütülür.

## Özet

- Girişte malzemenin hakları ile kişisel bilgi bulunup bulunmadığını önce kontrol edin
- Gerçek kişi, marka veya insanı kandıran görsel istemeyin
- Engellendiğinde aşma yolu aramayın; amaca dönüp istemi değiştirin
- Çıktıda yazıya, rakama, benzerliğe ve eğriliğe bakın
- Köken ve üretim kaydını bırakın; yayımlamadan önce hakları yeniden kontrol edin

İlgili yazılar: [yapay zekâ çevirisini güvenli kullanma kontrolü — girilen bilgi, çıkan çeviri ve kalan kanıtı ayrı ayrı görmek](/sns-affiliate-loop/tr/2026/12/15/ai-translation-safety-check/), [yapay zekâ toplantı tutanağını güvenli kullanma kontrolü — vermeden önce, çıktıktan sonra ve paylaşmadan önce bakılacak noktalar](/sns-affiliate-loop/tr/2026/12/15/ai-minutes-safety-check/)

## Kaynaklar

- OpenAI «Kullanım politikaları»: [sayfa](https://openai.com/policies/usage-policies/) (kontrol edildi: 2026-12-15)
- Google «Üretken yapay zekâ yasak kullanım politikası»: [sayfa](https://policies.google.com/terms/generative-ai/use-policy) (kontrol edildi: 2026-12-15)
- Kültür İşleri Ajansı «Yapay zekâ ve telif hakkı hakkında»: [sayfa](https://www.bunka.go.jp/seisaku/chosakuken/aiandcopyright.html) (kontrol edildi: 2026-12-15)
- C2PA «Ana sayfa»: [sayfa](https://c2pa.org/) (kontrol edildi: 2026-12-15)

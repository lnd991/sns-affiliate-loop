---
layout: post
title: "AI'ya iş vermemememesi gereken durumlar — görev ayırma kriterleri"
description: "AI ile ne yapılabilir, insanın nasıl karar vermesi gerektiği, geri alınamazlık, kişisel veri · hak · miktar, sorumluluk açısından düzenlenir. AI'a bırakılmadan önceki kontrol prosedürü düzenlenir."
category: ai
translation_key: iteration-181-ai-not-delegate
lang: tr
permalink: /tr/2026/12-15/iteration-181-ai-not-delegate/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51037.svg
---

AI, taslak hazırlama, özetleme, düzenleme, karşılaştırma materyali oluşturma için uygundur ancak her işi AI'ye bırakmak doğru değildir. AI'ya iş verip vermeyeceğine karar verirken, AI'nın zekâsı değil, «başarısız olduğunda ne olur» kritéri öne çıkar. Burada, evden çalışma veya yan işte AI kullanılmadan önce karar verilecek kriterler düzenlenir. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Görevlendirmeden önce, geri alınabilir mi, bilgi · hak · miktar, insan tarafından son karar verilebilir mi sırasıyla kontrol edilir">
<defs><marker id="arr181" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Görevi yazıya dök</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr181)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Geri alınabilir mi</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr181)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Bilgi · hak · miktar</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr181)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. İnsan tarafından最終 karar</text>
</svg>
<figcaption>Görevlendirmeden önce, hatanın etkisi ve kimlerin sorumluluğu olduğunu sırayla kontrol edin.</figcaption>
</figure>

## Görevlendirmeden önce «geri alınabilir mi» şeklinde böl

İlk bölünme, hatanın耐었다ysa geri alınabilir mi şeklindedir. Taslak hazırlama, özetleme, madde işareti düzenleme, seçenekler karşılaştırma gibi işler, çıktıyı silip değiştirebilirler. Öte yandan, e-posta gönderme, makale yayımlama, ödeme, dosya silme gibi işlemler geri alınması zor olduğundan, AI'a görev vermez, insanın onayla kontrol edilir.

## Kişisel veriler veya hassas bilgiler içeren işlemler

Müşteri listesi, identity bilgisi, sağlık bilgisi, müşterinin kullanım dışı bilgi gibi veriler, AI servisine girilmeden önce durulur. Japonya Veri Koruma Kurumu, üretken AI hizmetlerinin kullanımıyla ilgili uyarılarını yayınlamıştır. OpenAI da uyarıda bulunmaktadır. Giriş verisinin öğrenme için kullanılıp kullanılmayacağı, saklama süresi hizmetine göre değişir, bu nedenle sözleşme veya ayarlar kontrol edilir, gerekirse kişisel isim gizlenir. Daha fazla bilgi [evden çalışma AI sohbetini güvenli kullanma kontrol listesinde](/sns-affiliate-loop/2026/12/13/ai-chat-work-safety-checklist/) açıklanmıştır.

## Haklar · sözleşme · miktar içeren değerlendirme

Telif hakkı, sözleşme koşulları, ücret, vergi, hukuki değerlendirme, AI'nın çıktısına güvenerek yapılmaz, insan karar alır. Japonya Hükümeti Telif hakkı Araştırma Komitesi «AI ve Telif hakkı Hakkında Bakış Açısı» ve Çalışma Grubunun raporunu desteklemektedir. AI, kriterleri listelemek veya konuştuğu noktalar üzerinde kullanılır, nihai karar, kanıtı doğrulayan kişi alır.

## Kritik görevler ve insan tarafından erişilebilirlik

Japonya Ekonomi · Sanayi Bakanlığı ve İçişleri Bakanlığı'nın AI işletmeci rehberi, geliştirici · sağlayıcı · kullanıcı gibi farklı rollerdeki AI riskleri ve önlemleri gösterir. Kullanıcı olarakta, çıktının hatasını müşteri veya iş ortağına açıklayabilmelidir. İkna, kredi, tıbbi · hukuki danışmanlık gibi, diğer kişinin yaşamını etkileyen kararları AI'ya bırakmak uygun değildir, insan tarafından değerlendirilebilecek durumda tutulur.

## Denemek için küçük bir işlevi seçin

Hemen büyük bir işi AI'ya bırakmak yerine, test etmek kolay olan bir işlevi seçin. Örneğin, toplantı notlarını düzenleme, uzun bir dosyanın özetini çıkarma, tablo metinleri düzenleme, e-posta metni taslaklama. Çıktı, her zaman okunur, sayılar veya özel adlar kaynak döküman ile karşılaştırılır. Görevi büyütmek için, hata eğilimi ve çalışma azalması dikkatle incelenir. İşleri bölme yapısı [AI ajanına iş devretmek kontrol listesi](/sns-affiliate-loop/2026/12/13/ai-agent-delegation-checklist/) ile [AI çıkışını doğrulama kontrol listesi](/sns-affiliate-loop/2026/12/13/ai-fact-checking-checklist/) ile açıklanmıştır.

## Görevlendirme öncesi kontrol listesi

| Kontrol edilecekler | Görevlendirilebilir örnekler | İnsanın devam etmesi gerekenler |
| --- | --- | --- |
| Geri alınabilir mi | Klavye düzenleme, özetleme, fikir çıkarma | Gönderme, yayın, ödeme, silme |
| Bilgi türü | Kamuya açık bilgi, anonimleştirilmiş metin | Kişisel bilgi, hassas bilgiler, sağlık bilgisi |
| Haklar · miktar | Konu özetleme, karşılaştırma tablosu | Sözleşme, ücretlendirme, vergisel · hukuki karar |
| Sorumluluk | Şirket içi araştırma | Müşteriye yönelik yanıt, karşı tarafı etkileyen karar |

## Kullanıcının sorumluluğu

Bir hata olduğunda, yapay zeka devreye girmez. İnsan tarafından düzenlenmesi gerekir. Birden fazla hata çıkıyorsa, «*yaptığınızı*» ilk cümleyle başlatmak, metni derken tekrar denemek veya yapay zeka ile ilgili bilgiyi dışarıdan almak mümkün değildir. İstemciye doğru bir cevap vermek için, soldan deneyip, bir sonraki çıkış yapmak gerekir. Serbest çalışanlar için, [doğrulama prosedürü kontrol listesi](/sns-affiliate-loop/2026/12/12/freelance-capacity-planning-checklist/) ve [AI için yapılandırma metodu kontrol listesi](/sns-affiliate-loop/2026/12/12/freelance-capacity-planning-checklist/) da bakılabilir.

## Özet

- AI'a vermemesi için, مسئولिय کیทำให้, 기원, isimlendirme sırasıyla ayırma
- Bilgiler · haklar · miktar · tahlil, kişi tarafından denetli
- Bildirim · doğrulama · progresiyon, insan tarafından işletilmiştir
- Başka bir işe başlamadan önce, küçük bir işi deneyin, çıktının doğruluğunu ve kaydını tutun

## Kaynaklar

- İş Sağlığı ve Refah Bakanlığı «Serbest çalışan · bireysel işletme sorunları 110»: [sayfa](https://freelance110.mhlw.go.jp/) (kontrol edildi: 2026-12-15)
- İş Sağlığı ve Refah Bakanlığı «Serbest çalışan çalışanının uygun şekilde gerçekleştirilmesi için kılavuz»: [sayfa](https://homeworkers.mhlw.go.jp/guideline/) (kontrol edildi: 2026-12-15)
- Kültür Bakanlığı «Ulusal dil politikası (saygı dili rehberi gibi)»: [sayfa](https://www.bunka.go.jp/seisaku/kokugo_nihongo/kokugo_shisaku/index.html) (kontrol edildi: 2026-12-15)
- İş Sağlığı ve Refah Bakanlığı «Uzaktan çalışmanın uygun şekilde başlatılması ve yürütülmesi için kılavuz»: [sayfa](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (kontrol edildi: 2026-12-15)

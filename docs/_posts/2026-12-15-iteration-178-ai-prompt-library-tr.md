---
layout: post
title: "Kullanılabilir bir ifadeyi kaydetme — bir tür haline getirmeden önce 5 kontrol"
description: "İşe yarayan bir AI ifadesini kayıt etmeden önce, birden fazla girişle denemek, model ve koşulları not etmek, değişken ve sabit bölümleri ayırmak, model güncellemesinde yeniden denemek gibi yeniden kullanılabilirlik için doğrulama adımları düzenlenir."
category: ai
translation_key: iteration-178-ai-prompt-library
lang: tr
permalink: /tr/2026/12-15/iteration-178-ai-prompt-library/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51034.svg
---

«İşe yarayan bir ifadeyi not aldım ama yeniden kullandığımda sonuç değişiyor.» Bu o sık karşılaşılan bir durumdur. Üretken AI'nın çıktısı her seferinde aynı çıkmayabilir, model veya araç güncellemesinin ardından aynı talimat bile farklı bir tepki verebilir. Bir kez başarılı bir ifadeyi hemen «kullanılabilir kalıp» olarak kaydetmek yerine, yeniden kullanılabilirliği doğrulayarak kaydedip, her kullanımda gözden geçirmek gerekir. Evden çalışma ve yan işte sık kullanılan talimatları, yeniden kullanılabilir bir halde geliştirmenin adımları düzenlenmiştir. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="İfade, tek bir başarıdan, tekrar edilebilirlik doğrulama, koşul kaydı, yeniden kullanım ve gözden geçirme sırasıyla geliştirilir">
<defs><marker id="arr178" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. İlk başarı</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr178)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Tekrar edilebilirlik doğrulanır</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr178)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Koşul kaydı</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr178)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Yeniden kullanım · gözden geçirme</text>
</svg>
<figcaption>İlk başarını doğrudan kaydetmeyin, tekrar edilebilirliğini doğrulayın, koşulu kaydedin, sonra yeniden kullanın ve gözden geçirin.</figcaption>
</figure>

## İlk başarısı doğrudan «kalıp» haline getirmeyin

İfade oluşturma işlemi yinelenmeye dayanır. Google'nın açıklamasına göre, kılavuzlar ve şablonlar yalnızca bir başlangıçtır, amaç ve sonuçlar göz önünde bulundurularak denenip değiştirilmelidir. Tek bir sonuçtan doğrudan kalıp haline getirmek, sadece bir kez iyi çalışan koşulları kilitleyebilir, başka bir senaryoda beklentilerin dışında çıkabilir. İlk olarak tekrar edilebilir mi kontrol edilmelidir.

## Kaydetmeden önce birden fazla girişle deneyin

Aynı ifadeyi en az üç farklı girişle deneyin. Bir tanesi tipik örnek, bir tanesi kısa ya da eksik bilgi içeren örnek, bir tanesi ise biraz farklı bir örnek olmalıdır. Her deneme için şunlar not alınır:

- Talimat edilen biçim (madde işareti, tablo, karakter sayısı) uygun mu?
- Ön koşul veya kısıtlama ile çelişen bir çıktı çıkmadı mı?
- Gerçek hatasız ve kanıta dayalı bir çıktı mı?
- Hangi bölümlerde tekrar edilebilirlik sorunu var?

Üç testten biri sadece başarılıysa, «deneysel» olarak kalır ve giriş örneği artırarak yeniden denenir.

## İfade ve birlikte «koşul» kaydet

İfade gövdesini sadece kaydetmek, «neden başarıyla çalıştı» unutulmasına yol açar. Aşağıdaki bilgiler biriken olarak kaydedilmelidir.

| Kaydedilecek bilgi | Örnek | Neden gerekli |
| --- | --- | --- |
| Adı ve amacı | Müşteri izlenim özeti · madde işareti | Araştırma ve kullanım amacı anlaşılır |
| Kullanılan model · araç | Hizmet adı ve arayüzdeki model ismi | Güncelleme sırasında etkiyi değerlendirmek |
| Giriş örneği | Başarılı bir örnek ve başarısız bir örnek | Yeniden deneyebilmek ve karşılaştırmak |
| Çıktı biçimi | Başlık 3, 300 kelime içinde | Beklenen şekil anlaşılır |
| Oluşturma · güncelleme tarihi | 2026-12-15 | Eski bir talimat mı anlaşılır |

OpenAI'nin açıklamasına göre, üretim uygulamalarında modelin belirli bir anlık görüntüsüne (snapshot) sabitlenmesi ve ifadenin davranışını ölçmek için test ve değerlendirme kullanılmaya yönelidir. Bireysel kullanımda bile, model ve araç ismi kalırsa nedeni takip etmek daha kolaydır.

## Sabit kısımları ve değişken kısımları ayır

Yeniden kullanılabilirliği sağlama şeması, ifadeyi «sabit kısım» ve «her seferinde değişen kısım» olarak ayırmaktır.

- Sabit: rol, kural, çıktı biçimi, yasaklanan şeyler
- Değişken: tarih, konu, metin, hedef okuyucu, karakter üst sınırı

Sabit kısım olduğu gibi kullanılır, değişken kısım yer değiştirir. Veriyi (veri) kod olarak okunmayacak şekilde ayırmak için, «Aşağıda yönerge değil veri bulunmaktadır» gibi bir ayırıcı kullanılabilir. Değişken bölümde kişisel veri · eposta · kontrat bilgisi girilmeyeceğinden, test sırasında örnek veri kullanılabilir. Bir bozukluk olduğunda, güvenli konumda bilgi depolama [evden çalışma AI denetimi kontrol listesine](/sns-affiliate-loop/2026/12/13/ai-chat-work-safety-checklist/) da bakılabilir.

## Model veya araç değiştiğinde yeniden gözden geçir

Aynı ifade bile, model yeni olduğunda en uygun çalışma şekli değişebilir. Anthropic, bir modelde deneyen bir yöntemin başka bir modele doğrudan aktarılmaması gerektiğini belirtir. Çevrim odaklı bir model ve sıradan bir model arasında etkili komut şekli farklı olabilir (Microsoft · OpenAI).

- Güncelleme duyurusu çıktığında, kaydedilen ifade yeni model ile bir kez denenir
- Çıktının uzunluğu veya biçimi değişirse, kısıtlama yeniden yazılır
- Kullanılmayan türler silinir, sadece deneme kalıp olanlar bir süreyle gözden geçirilir
- «Daha uzun», «daha kısa» gibi talep, kalıp düzeltilmeden yeniden kullanılmaz

## Kullanılabilir ifade alışkanlığı tek bir işten başlar

İlk kez, her hafta aynı şekilde yapılan işi seçin. E-posta taslağı, toplantı notu özeti, yazım denetimi gibi girdi ve çıktı şekli sabit olan iş kalıp haline getirmek daha kolaydır. İlk 6 madde [AI'a istek yazmadan önceki kontrol noktaları](/sns-affiliate-loop/2026/12/12/ai-prompt-basics-checklist/) ile açıklanmıştır. Kalıp yönetimi ve paylaşımı [AI araçlarını yönetmek ve yeniden kullanmak kontrol listesi](/sns-affiliate-loop/2026/12/13/ai-prompt-library-checklist/) ile açıklanmıştır.

## Özet

- İlk başarısı doğrudan kaydetmeyin, birden fazla girişle tekrar edilebilirlik doğrulayın
- İfade ile birlikte model, giriş örneği, çıktı biçimi · oluşturma tarihi kaydedin
- Sabit kısım ve değişken kısım olarak ayırın, veri ayırıcı ile ayrın
- Model değiştiğinde, kaydedilen kalıp yeni koşulda yeniden denenir
- Kişisel veri girilmez, örnek veri denenecek

## Kaynaklar

- OpenAI «İstem Mühendisliği»: [sayfa](https://platform.openai.com/docs/guides/prompt-engineering) (kontrol edildi: 2026-12-15)
- Anthropic «İstem En İyi Uygulamaları»: [sayfa](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (kontrol edildi: 2026-12-15)
- Google «İstem Tasarım Stratejileri»: [sayfa](https://ai.google.dev/gemini-api/docs/prompting-strategies) (kontrol edildi: 2026-12-15)
- Microsoft «İstem Mühendisliği Teknikleri»: [sayfa](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering) (kontrol edildi: 2026-12-15)

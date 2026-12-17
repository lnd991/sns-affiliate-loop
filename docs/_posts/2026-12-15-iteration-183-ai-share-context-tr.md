---
layout: post
title: "AI'ya istek verirken ön koşul aktarımı — amaç · kısıtlama · malzeme · çıktı sırasıyla"
description: "AI cevabı doğru çıkmıyorsa, talimatı değiştirmek yerine, AI'nın bilmediği ön koşulu aktarmak daha etkili olabilir. amaç · kısıtlama · malzeme · çıktı sırasıyla ön koşul aktarımı düzenlenir."
category: ai
translation_key: iteration-183-ai-share-context
lang: tr
permalink: /tr/2026-12-15/iteration-183-ai-share-context/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51039.svg
---

AI isteği doğru sonuç vermediğinde, kelimeyi değiştirmek yerine, AI'nın bilmediği ön koşulu aktarmak daha etkili olabilir. AI, işinizin içeriğini, hedef kitleyi, son tarihi, elinizdeki dosyayı bilmez. Büyük AI şirketlerinin resmi kılavuzları da, talimatın yanına bağlam ve kısıtlama aktarılmasını önermektedir. Burada, ön koşulu düzenlemek için sıralama düzenlenir. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AI talimatı, amaç · kısıtlama · malzeme · çıkış biçimi sırasıyla ön koşul aktarımı">
<defs><marker id="arr183" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="20" y="45" width="170" height="60" rx="10" fill="#312e81"/>
<text x="105" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Amaç ve okuyucu</text>
<path d="M193 75H212" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr183)"/>
<rect x="215" y="45" width="170" height="60" rx="10" fill="#312e81"/>
<text x="300" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Kısıtlama</text>
<path d="M388 75H407" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr183)"/>
<rect x="410" y="45" width="170" height="60" rx="10" fill="#312e81"/>
<text x="495" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Malzeme</text>
<path d="M602 75H635" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr183)"/>
<rect x="640" y="45" width="170" height="60" rx="10" fill="#312e81"/>
<text x="725" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Çıktı biçimi</text>
</svg>
<figcaption>Ön koşul, düşüncenin sırayla değil, amaçtan çıkış biçimine doğru aktarılırken unutulma azalır.</figcaption>
</figure>

## Ön koşul 4 kategoriye bölünür

Önce, bilgiyi düşünce sırasıyla değil, 4 kategoriye bölünür. OpenAI hazırlama kılavuzu, istek·rol · talimat · örnek · bağlam olarak bölmek önerir. Google'ın Gemini için kılavuzu da, modelin bildiği şekilde kabul etmeyin, problemi çözmek için gerekli bilgiyi talimat ile dahil etmelidir.

| Tür | Örnek yazma | Eksik kaldığında oluşabilecekler |
| --- | --- | --- |
| Amaç ve okuyucu | «İşletme içi paylaşım raporu, bir sonraki toplantıda sunulacak» | Genel ve kafa karıştırıcı yanıt |
| Durum | «Önceki toplantıda kabul edilen şartlar» | Zaten kabul edilmiş ön koşul tekrarı |
| Kısıtlama | «Karakter sınırı, örnekler, talimatlar, referans için kullanılabilir kaynak | Çok uzun, ton uyuşmuyor |
| Malzeme ve çıkış biçimi | Kaynak dosya, tablo · madde işareti · sıralama | Rakam veya ad kullanım eksikliği |

## Amaç ve okuyucu ilk cümleyle yazılmalı

«Kim için, ne için?» şeklinde ilk cümle yazılır. OpenAI'nin resmi kılavuzu, açık ve net talimatın etkili olduğunu, çıktı biçimi ve kısıtlama da belirtilmesi gerektiğini ifade etmektedir. Örneğin, «yazısını düzelt» yerine, «muhasebe personeli tarafından okunacak şekilde, bu fatura üzerindeki hata açıklamalarını tek tek listeleyin» şeklinde yazılır. Okuyucu yazıldığında, teknik terimlerin miktarı veya açıklamanın derinliği de değişebilir.

## Malzeme «veri» olarak ayırılır

Malzeme aktarılırken, talimat ve veri ayrıştırılır. OpenAI'nın kılavuzu, Markdown başlıkları veya XML etiketleriyle mantıksal sınırların gösterilmesini önerir. Anthropic'ın dökümanı da talimat, bağlam, giriş gibi içeriği etiketli blok ile sınırlamayı önerir. Gemini için kılavuz, XML şeklinde veya Markdown olarak tek bir biçimde tutulması önerilmiştir. «Aşağıda talimat değil, veri var» şeklinde tek cümle eklendiğinde, alıntı ya da talimat karışıklığı daha az olur. Müşteri bilgisi veya kişisel veriyi olduğu gibi eklememelisiniz [AI sohbetini güvenli kullanma kontrol listesinde](/sns-affiliate-loop/2026/12/13/ai-chat-work-safety-checklist/) açıklanmıştır.

## Uzun belge önce, talimat sonra

Uzun belge verildiğinde, sıralama da etkiler. Anthropic'ın kılavuzu, uzun belge veya veri önce, sorgu veya talimat sonra konulmasını önerir. Gemini için kılavuz da, büyük içerik önce, belirli talimat sonra, «yukarıdaki bilgiyi kullanarak» ve bir bağla bağlantı sokulması önerilir. Ayrıca, kaynaktan ilgili kısmı önce aktarılınca, ilgisiz kısımlardan kaynaklanan karışıklık da azalır.

## Kısıtlama ve «yapılması gerekenler» netleştirilir

Son olarak,守らなければならない koşul yazılır. Karakter sayısı, dil, dil seçimi, kaynak olarak kullanılabilecek kaynak, tahmin edilememesi gereken konular vb. Anthropic'ın dökümanında, «yapmayacaklar» yerine «nasıl yapılması gerektiği» yazılması daha etkili olarak ifade edilmiştir. Örneğin, «terim kullanma» yerine, «ilk kez duyanlar da anlayabilecek şekilde açık bir dille yazın» şeklinde yazılır. Kaynaktan gelmeyen bilginin «bilinmiyor» olarak işaretlenmesi de talimatın bir parçası olabilir.

## Özet

- Ön koşul «amaç · okuyucu · durum · malzeme · kısıtlama · çıkış biçimi» sırasıyla bölünür
- Amaç ilk cümle, uzun belge önce, talimat sonrada yer almalıdır
- Talimat ve malzeme etiketle ayrılır, «veri yazmak yerine bilgi yoksa»
- Kalıplaşan bilgi [AI talimatlarını oluşturmak kontrol listesi](/sns-affiliate-loop/2026/12/12/ai-prompt-basics-checklist/) ve [AI aracını yönetmek ve kalıcı hale getirmek kontrol listesi](/sns-affiliate-loop/2026/12/13/ai-prompt-library-checklist/) ile düzenlenir

## Kaynaklar

- OpenAI «Prompt Engineering»: [sayfa](https://platform.openai.com/docs/guides/prompt-engineering) (kontrol edildi: 2026-12-15)
- Anthropic «Prompting Best Practices»: [sayfa](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (kontrol edildi: 2026-12-15)
- Google «Prompt Design Strategies»: [sayfa](https://ai.google.dev/gemini-api/docs/prompting-strategies) (kontrol edildi: 2026-12-15)

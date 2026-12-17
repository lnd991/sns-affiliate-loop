---
layout: post
title: "AI cevabı çok uzun olduğunda — önce boşalt, sonra incele"
description: "AI sohbet cevabı uzun olduğunda, önce uzunluk·biçim·tutulacak bilgiyi belirterek kısa hale getirme yöntemi, geri dönen cevabı kısaltma ve çok kısa çıktığında yeniden genişletme düzenlenir."
category: ai
translation_key: iteration-177-ai-answer-too-long
lang: tr
permalink: /tr/2026-12-15/iteration-177-ai-answer-too-long/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51033.svg
---

AI sohbette cevap çok uzun olduğunda, direkt yanıt atlamadan önce «neyi kalmak istediğimi» belirterek, genellikle tek seferde kısa hale getirebilirsiniz. Uzunluk AI'ın kişiliği değil, genellikle talimatın eksikliğinden kaynaklanır. OpenAI, Google, Anthropic'ın resmi kılavuzları bile, çıkış biçimini ve kısıtlamaları belirli bir şekilde belirtmeyi önermektedir. Burada, ilk önce kısa talep etme ve geri dönen yanıtı kısaltma yöntemleri, kısa çıktı olduğunda düzenleme ayrı olarak düzenlenmiştir. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Uzun yanıt, uzunluk·biçim·tutulacak bilgiyi belirterek kısa hale getirilir">
<defs><marker id="arr177" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. İstek</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr177)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Uzun yanıt</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr177)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Şart ekle</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr177)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Kısa yanıt</text>
</svg>
<figcaption>Uzunluk·biçim·tutulacak bilgiyi belirttiğinde, yanıt gerekli kısıma yakınlaşır.</figcaption>
</figure>

## Uzun yanıt genellikle «belirsiz talimat» nedeniyle oluşur

AI, açıklamayı çok detaylandırmaya çalıştığında, girintiyi, geçmişi, istisnaları, sonuçları ekleme eğilimindedir. Özellikle «hakkında öğretin» gibi kapsam geniş bir talep yapıldığında, cevabın tamamını kapsamaya çalışıp uzun olur. Buna karşınız, okuyucu «1 cümle ile» veya «3 maddeyle» diye kararlaştığında, AI o kareye uyarak bilgiyi seçer. Talimatın temel yapısı [AI'a istek yapmadan önce kontrol edilecek 6 şey](/sns-affiliate-loop/2026/12/12/ai-prompt-basics-checklist/) ile açıklanmıştır.

## İlk cümlede uzunluğu belirle

En etkili yol, talebin ilk cümlesinde uzunluğu belirtmektir. Uzunluk belirtmesinin her modelde aynı şekilde etkili olduğu söz konusu değildir ancak belirli bir şekilde ifade edildiğinde niyet daha iyi iletilir.

- «Bir cümleyle sonuç. Ardından tek satırda neden»
- «3 madde halinde, her madde tek satır»
- «200 karakter içinde. Giriş olmadan»
- «Tablo olarak. Satır 3 projeye kadar»

«Kısalt» yerine sayının belirtilmesi, ne kadar kısaltılacağını paylaşmayı kolaylaştırır. Ancak, karakter sayısının kesin olarak korunacağı bir garanti yoktur, sonuçta kendi kontrol edersiniz.

## Biçimi belirlerse kısaltmak daha kolay

Uzunlukla birlikte, biçimi belirleriz.

| İstenen şey | Talimat örneği |
| --- | --- |
| Sonuç | «Bir cümleyle sonuç. Ardından 1 satır neden» |
| Yöntem | «3 ila 5 madde. Her madde fiil ile başlar» |
| Karşılaştırma | «Tablo olarak. Satır 3 aday, sütun maliyet·çalışma·dikkat etmesi gerekenler» |
| E-posta metni | «150 karakter içinde. Selam yok, gönderilebilir şekil» |

Tablo veya madde işareti belirtildiğinde, AI aynı içeriği yazıyla tekrar etme olasılığı düşer.

## Tutulacak bilgiyi önce belirleyin

Kısalttığında, önemli koşullar düşebilir. Silmek istemediğiniz şeyleri önce sıralayın.

- Rakam, tarih, para miktarı, adları
- İstisna veya koşul («...sadece ... olduğunda»)
- Karar vermesi gereken kanıt
- Bilinmeyen nokta («Bilinmiyor» olarak yazın)

«Sadece kısalt» yerine «bu 4 öğeyi koru» şeklinde eş zamanlı olarak istediğinizde, kısaltmanın yan etkileri azalır.

## Geri dönen cevabı kısa yapma

Zaten uzun olan yanıta, aşağıdaki şekilde ek talep yaparsınız:

- «Bu yanıtı 3 cümleyle özetle. Yeni bilgi ekleme»
- «Aynı içeriğin tekrarlarını sil»
- «Önson söz ve selamı çıkarıp, sonuçtan başlayarak yeniden yaz»
- «Sadece son özet kısmını bırakın»

Antr'okik kılavuz «~yapma» yerine «~şeklinde yaz» şeklinde talimat vermenin daha etkili olduğunu belirtmektedir. Uzun metnin özetlenmesi [AI ile uzun metin özetleme kontrol listesi](/sns-affiliate-loop/2026/12/13/ai-document-summary-checklist/) ile ilgili olarak incelenebilir.

## Çok kısa çıktığında geri dön

Uzun cevaptan sonra karar verilemiyorsa, geri dönüp tümünü yeniden çıkarmaz, eksik olan kısmı adlandırarak ekletirsiniz.

- «Nedenleri tek tek ekle»
- «Rakam ve tarihi tamamla»
- «Karşıt seçeneği de 1 cümleyle karşılaştır»

Tümüne geri dönmek yerine, eksik olan yönü adlandırarak belirtmek daha iyidir.

## Şablon olarak kullanabilirsiniz

```text
Amaç: (hangisi için kullanılacak)
Korunacak bilgiler: rakam · tarih · istisna · kanıt
Uzunluk: 3 cümle içinde
Biçim: madde işaretli
Yazılmayacaklar: giriş · tekrar edilen özet · genel açıklama
Bilinmeyenler: «bilinmiyor» olarak işaretle
```

Aynı talimatı tekrar kullanacaksanız, [AI araçlarını yönetmek ve tekrar kullanmak kontrol listesi](/sns-affiliate-loop/2026/12/13/ai-prompt-library-checklist/) gibi bir şablon olarak saklamak, her seferinde yeniden yazma işini azaltır.

## Özet

- Uzunluk «kısalt» değil, sayı ve biçimle belirlenir
- Korunacak bilgiler (rakam · tarih · istisna · kanıt) önceden belirlenir
- Geri dönen yanıt «özetle · tekrarları sil» adımlarıyla kısaltılır
- Çok kısa olduğunda, eksik olan yönü isimleterek geri ekler

## Kaynaklar

- OpenAI «İstem Mühendisliği»: [sayfa](https://platform.openai.com/docs/guides/prompt-engineering) (kontrol edildi: 2026-12-15)
- Google «İstem Mühendisliği Stratejileri»: [sayfa](https://ai.google.dev/gemini-api/docs/prompting-strategies) (kontrol edildi: 2026-12-15)
- Anthropic «İstem En İyi Uygulamaları»: [sayfa](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (kontrol edildi: 2026-12-15)

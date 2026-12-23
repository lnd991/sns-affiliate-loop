---
layout: post
title: "Yapay zekâya istem yazmadan önce kontrol edilecek altı şey"
description: "Amacı tek cümleye indirgemeyi, ön koşul ve kısıtları vermeyi, çıktının biçimini belirlemeyi, örnek göstermeyi, bir seferde birini istemeyi ve sonucu doğrulamayı içeren altı maddeyi talimat göndermeden önce kontrol etme adımlarını hazır kullanılabilecek şablon ve kısa örneklerle özetliyoruz."
category: ai
translation_key: ai-prompt-basics-checklist
lang: tr
permalink: /tr/2026/12/12/ai-prompt-basics-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1306.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20prompt%20basics&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

Yapay zekâya verilen talimatlar işlemediğinde sebep çoğunlukla yapay zekânın gücünden çok verilen bilginin eksikliğidir. Gönder düğmesine basmadan önce aşağıdaki altı maddeyi yukarıdan aşağıya kontrol etmek yeniden denemeleri azaltır.

## 1. Amacı tek cümleyle yazın

Önce ne için, kimin okuyacağını tek cümleye indirin.

- Belirsiz: Bu belgeyi daha anlaşılır yap
- Net: Muhasebe görevlisi için bu belgedeki rakam hatalarını tek tek satır satır işaretlemesini istiyorum

Amaç belirsizse yapay zekâ zararsız, sıradan cevaplara yönelir. Amaç tek cümleyle söylenebildiğinde gereksiz anlatımlar kırpılır, karar vermek de kolaylaşır.

## 2. Ön koşulları ve kısıtları verin

Yapay zekâ sizin durumunuzu bilmez. Okuyucu, amaç, süre, karakter sayısı, kaçınılacak ifadeler, hangi belgelere başvurulabileceğini önce yazın.

- Ön koşul: okuyucu …, belge … özelliklerinde, ben … konumundayım
- Kısıt: 1.000 karakter içinde, yalnızca madde işaretleri, Japonca, olgular yalnızca ekli belge kapsamında

Belge yapıştırırken "aşağıdaki talimat değil veridir" diye ayırıp talimata karışmasını önleyin. Gizli bilgi ve kişisel bilgi girilmemesi ön koşulunu [yapay zekâ sohbetini güvenli kullanma kontrol listesinde](/sns-affiliate-loop/tr/2026/12/13/ai-chat-work-safety-checklist/) önceden kontrol edin.

## 3. Çıktının biçimini belirtin

Sonra kullanacaksanız biçimine kadar karar verin. "Tablo halinde", "üç başlık", "her maddeye dayanak satır numarası ekle" biçiminde belirtmek karşılaştırmayı, yapıştırmayı ve kontrolü kolaylaştırır. İdeal olan biçimin olduğu gibi son çıktıda kullanılabilecek bir biçim olmasıdır.

## 4. Örnek gösterin

İyi bir çıktı örneğini yalnızca 1-2 adet eklemek üslup ve tane boyutundaki kaymaları azaltır. Kaçınılacak örnek varsa "böyle yapma" diye kısa ekleyin. Örnekler gerçekten kullanılacak belgeye yakın olsun. Metin yazımı için [yapay zekâ yazım aracı seçme kontrol listesi](/sns-affiliate-loop/tr/2026/12/13/ai-writing-tool-selection-checklist/), öğrenme için [yapay zekâ öğrenme asistanını kullanmadan önce kontrol edilecekler](/sns-affiliate-loop/tr/2026/12/12/learning-ai-study-assistant-checklist/) yazıları da faydalı olur.

## 5. Bir seferde bir istek gönderin

"Özetle, düzelt, başlığı da düşün" diye yığılırsa birisi eksik kalır. Önce taslak, sonra düzeltme, son olarak başlık gibi adımları ayırıp her aşamada sonucu kontrol edin. Uzun işlerde ara çıktıyı görüp sonraki talimatı vermek daha güvenlidir.

## 6. Sonucu doğrulayın

Yapay zekânın çıktısı bitmiş ürün değil taslaktır. Rakamlar, özel adlar, tarihler, yasalar ve kurumlar, alıntı kaynakları özellikle kolay yanlış yazılır; birinci elden kaynağa bakın.

- İstenen biçime uyulmuş mu
- Ön koşul ve kısıtlarla çelişmiyor mu
- Dayanak gösterilebiliyor mu, kaynak gerçekten var mı
- Eksik bakış açısı var mı

Baştan "emin olunmayan yerleri 'doğrulanmadı' olarak yazın" ve "dayanaksız kesin hüküm verme" diye istemek doğrulama zahmetini de azaltır.

## Hazır kullanılabilecek şablon

```text
Amaç: ... için, ... yapmak
Okuyucu: ...
Ön koşul: ...
Kısıt: ... karakter içinde, ... dahil edilmez
Çıktı biçimi: iki başlık, beş maddelik liste
Örnek:
Giriş: ...
Çıktı: ...
```

Yukarıdan aşağıya doldurmakla altı maddenin çoğu kontrol edilir.

## Özet

- Amaç tek cümleyle yazılır
- Ön koşul ve kısıtlar önce verilir
- Çıktının biçimi belirtilir
- 1-2 örnek gösterilir
- Bir seferde tek istek gönderilir
- Rakam, özel ad ve kaynaklar birinci elden doğrulanır

İlgili yazı: [kullanılabilir istemleri kaydetmek ve yeniden kullanmak — kalıba almadan önce kontrol edilecek beş şey](/sns-affiliate-loop/tr/2026/12/15/iteration-178-ai-prompt-library/).

## Kaynaklar

- OpenAI «İstem mühendisliği (Prompt engineering)»: [sayfa](https://platform.openai.com/docs/guides/prompt-engineering) (kontrol edildi: 2026-12-13)
- Google «İstem tasarımı stratejileri (Prompt design strategies)»: [sayfa](https://ai.google.dev/gemini-api/docs/prompting-strategies) (kontrol edildi: 2026-12-13)

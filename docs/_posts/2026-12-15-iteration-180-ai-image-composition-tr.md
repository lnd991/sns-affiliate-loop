---
layout: post
title: "AI görsel üretiminde kompozisyonu belirtme yolu — ana özne · yerleşim · oranı söze dökmek"
description: "AI görsel üretiminde istediğiniz kompozisyon çıkmadığında ana öznenin büyüklüğü, yerleşimi, en-boy oranı, bakış açısı, korunacak ögeleri sırayla belirtme düşünce biçimini düzenliyoruz."
category: ai
translation_key: iteration-180-ai-image-composition
lang: tr
permalink: /tr/2026/12/15/iteration-180-ai-image-composition/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51036.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20composition&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI görsel üretiminde «ana özne istediğim yerde yok», «arka planda gömülüyor» hissettiğinizde neden yalnızca modelin sınırı olmak zorunda değildir. Resmi belgelerin ortak önerisi, kompozisyonu his diliyle değil ana özne · yerleşim · oran · bakış açısı gibi somut bilgiye ayırarak yazmaktır. İş ve belge hazırlamada görsel kullananlar için belirtme sırasını düzenliyoruz. 

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Kompozisyonun belirtilmesi kullanım ile oran, ana özne ile yerleşim, bakış açısı ile ışık, düzeltme sırayla ilerler">
<defs><marker id="arr180" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="85" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Kullanım ile oran</text>
<path d="M165 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="215" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="290" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Ana özne ile yerleşim</text>
<path d="M370 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="420" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="495" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Bakış açısı ile ışık</text>
<path d="M575 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="625" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="700" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Tek tek düzelt</text>
</svg>
<figcaption>Oranı kararlaştırıp ana özne ile yerleşimi yazın, sonunda bakış açısını düzenleyin, tek bir değişiklikle düzeltin.</figcaption>
</figure>

## Kompozisyon «ana özne · yerleşim · oran» diye ayrılır

OpenAI'ın görsel üretim komut kılavuzu önce gereken görseli belirleyip konuyu, kompozisyonu, biçemi, kısıtları yazmayı önerir. Karmaşık istek «sahne · konu · ayrıntı · kısıtlar» gibi başlıklara ayrıldığında okunması kolaylaşır.

| Öge | Somut yazılacak şey | Örnek |
| --- | --- | --- |
| Ana özne | Neyin, görüntünün ne kadarında | Masanın ortasında dizüstü bilgisayar, görüntünün yaklaşık 3'te 1'i |
| Yerleşim | Neyin nereye konacağı | Kişi sağa yakın, pencere sol arkada |
| Oran | Çıktının en-boy oranı | Yatay 16:9 |
| Bakış açısı | Yükseklik · mesafe · lens | Göz hizası, 50mm benzeri yakın çekim |
| Kısıtlar | Girmesini istemedikleriniz | Gereksiz yazı ve logo yok |

## En-boy oranını önce kararlaştırın

Kompozisyonu düşünmeden önce çıktının en-boy oranını belirleyin. Google Cloud'un Imagen kılavuzunda kare (1:1, varsayılan), 4:3, 3:4, 16:9, 9:16 olmak üzere 5 tür açıklanır. Midjourney `--ar` ile, OpenAI'ın API'si `size` (1024x1024, 1536x1024, 1024x1536 gibi) ile belirtir. Özel boyut en ve boyda 16'nın katıdır, oran 1:3 ile 3:1 arasındadır.

Oran değişince girecek alan da değişir. Dikey istediğiniz hâlde yatay kompozisyonu zorlarsanız ögeler kenardan kesilir ya da ana özne küçülür. Belirtme yeri araçtan araca değiştiğinden önce kontrol edin.

## Kamera sözcükleri «görünüş» ipucu olarak kullanılır

«Kuşbakışı», «alt açı (low angle)», «makro lens» gibi sözcükler kompozisyonu aktarmaya yardım eder. Imagen'ın kılavuzunda kameranın yakınlığı (yakın · uzak), konumu (kuşbakışı · alttan), lensi (35mm, 50mm, balıkgözü, geniş açı, makro) ve aydınlatma madde olarak düzenlenir.

Ancak OpenAI'ın kılavuzu kamera özelliklerini «görünüş ipucu» olarak değerlendirir ve doğru fizik simülasyonu garantilemez. Sayıdan çok yakın mı uzak mı, yüksek konumdan mı alçak konumdan mı bilinçli olmak kullanmayı kolaylaştırır.

## Ana öznenin yönünü · bakışını · el ayaklarını belirtin

Kişi ya da eşya koyarken yalnızca konum değil büyüklük ilişkisi, bakış yönü, eşyayla ilgilenme biçimi yazılır. OpenAI'ın kılavuzundaki örnekte «tüm bedeni koyup ayaklara kadar göster», «açık kitaba bakıyor», «direksiyonu doğal tutuyor» biçiminde duruş ve hareket somutlaştırılır.

Yalnızca «masanın üstünde kahve» derseniz fincanın büyüklüğü de yönü de belli olmaz. «Ön masada beyaz fincan, kulp sağda, arkada açık defter» diye eklemek yerleşimin belirsizliğini azaltır.

## Düzeltirken tek bir değişiklik, korunacakları da yazın

Çıktıyı tek seferde kesinleştirmeye çalışmayın, önceki görseli girdi alarak düzeltmeleri yığımlayın. OpenAI'ın kılavuzu tek seferde tek değişiklik istemeyi, korunacak ayrıntıları her seferinde yeniden yazmayı önerir. Kişinin yüzü, yerleşim, aydınlatma gibi korunacak ögeleri sıralayıp «değişecek olan yalnızca X» diye açık yapın.

Kaçınılacak öge için olumsuz komut yerine görünmesini istemediklerinizi olduğu gibi yazmak ipucudur. Imagen'ın kılavuzunda «duvar, çerçeve» gibi düz betimleme önerilir, «duvarsız», «duvarı gösterme» gibi komut dilinden kaçınılacağı açıklanır.

## Buna rağmen bozuluyorsa gözden geçirme

OpenAI'ın kılavuzu model sınırı olarak yerleşime duyarlı kompozisyonda ögeleri doğru koymakta güçlük olduğunu, yazının konumunu ve okunabilirliğini artırmanın hâlâ zor olduğunu sayar. Şu sırayla gözden geçirirseniz ayırt etmek kolaylaşır.

- Oran ile kompozisyon çelişiyor mu (dikey orana yatay sahneyi sıkıştırmıyor musunuz)
- Ögelere fazla göz dikti mi (ana özne, yan özne, arka plan, yazıyı tek seferde koymuyor musunuz)
- Konum sözcüğü belirsiz mi («sağa yakın» yerine «görüntünün sağ 3'te 1'i» yapın)
- Yazı ve logo, üretimden sonra düzenlemeyle üstüne konulamayacak mı

Günlük komut yazmanın temeli [AI'ya komut yazmadan önce kontrol edilecek 6 madde](/sns-affiliate-loop/tr/2026/12/12/ai-prompt-basics-checklist/) yazısıdır. İşte görsel üretimin kontrol maddeleri AI görsel üretiminin işte kullanım kontrol listesi, hak ve güvenlik tarafı [AI ile görsel hazırlamadan önce güvenlik kontrol listesi](/sns-affiliate-loop/tr/2026/12/12/ai-image-generation-safety-checklist/) yazısına da bakılır.

## Özet

- Kompozisyonu ana özne, yerleşim, oran, bakış açısı, kısıt diye ayrı yazın
- En-boy oranını önce belirleyin, girecek alanla çelişmeyen kompozisyon yapın
- Düzeltirken tek bir değişiklik yapın, korunacak ögeleri açık gösterin

## Kaynaklar

- OpenAI «Image prompting»: [sayfa](https://developers.openai.com/api/docs/guides/image-prompting) (kontrol edildi: 2026-12-15)
- Google Cloud «Imagen prompt guide»: [sayfa](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (kontrol edildi: 2026-12-15)
- Midjourney «Parameter List»: [sayfa](https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameters) (kontrol edildi: 2026-12-15)
- OpenAI «Image generation»: [sayfa](https://platform.openai.com/docs/guides/image-generation) (kontrol edildi: 2026-12-15)

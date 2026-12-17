---
layout: post
title: "AI'ya iş verme ve vermemek — karar kriterleri"
description: "Evden çalışma veya yan işte AI kullanılırken, neyi AI'ya vermeyi uygun görüleceğini, neyi insan denetimi altına alınacağını, alınamaz durumu, geri alınabilirliği, denetimin kolaylığı ve sorumluluk açısından düzenlenir."
category: ai
translation_key: iteration-185-ai-good-bad-tasks
lang: tr
permalink: /tr/2026/12-15/iteration-185-ai-good-bad-tasks/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51041.svg
---

AI, taslak hazırlama ve bilgi düzenleme gibi işleri hızlıca yapabilir. Ancak her işi AI'ya bırakmak doğru değildir. AI'a iş verip vermemeye karar verirken, AI'nın zekâsının üstünde, «hata yapıldığında ne olur» sorusu cevaplanırsa karar daha güvenli olur. Burada, evden çalışma ve yan işte AI kullanılırken, AI'a verilecek iş ve verilmemesi gereken iş ayrılması düzenlenir. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="İş, AI'a bırakılabilir, insan denetimiyle bırakılır, AI'a bırakılmaz olarak üçe bölünür">
<defs><marker id="arr185" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="220" height="60" rx="10" fill="#312e81"/>
<text x="120" y="82" text-anchor="middle" fill="#ffffff" font-size="16">AI'ya bırak</text>
<path d="M235 75H295" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr185)"/>
<rect x="305" y="45" width="220" height="60" rx="10" fill="#312e81"/>
<text x="415" y="82" text-anchor="middle" fill="#ffffff" font-size="16">İnsan denetimiyle bırakılır</text>
<path d="M530 75H590" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr185)"/>
<rect x="600" y="45" width="180" height="60" rx="10" fill="#312e81"/>
<text x="690" y="82" text-anchor="middle" fill="#ffffff" font-size="15">Bırakılmaz</text>
</svg>
<figcaption>Geri alınamaz işler sağa doğru olur. Karar verilirken «insan denetimiyle bırakılır» seçeneği değerlendirilir.</figcaption>
</figure>

## Karar vermeden önce 3 soru

İşlem kapsamı, aşağıdaki 3 soru ile belirlenir.

- **Geri alınabilir mi**: Taslak, özet, kutuplaştırma gibi işler geri alınabilir. Gönderme, yayın, silme, ödeme gibi işlemler geri alınamaz.
- **Çıktı doğrulanabilir mi**: Rakamların tekrar hesaplanabilmesi, orijinal metinle karşılaştırma gibi doğru olup olmadığın kişinin doğrulayabileceği işler.
- **Sorumluluk kimdedir**: Müşteri ile olan iletişim, sözleşme, vergi, hukuki kararların nihai sorumluluğu kişiye aittir.

Bu 3 soru, işi «AI'ya bırakır», «insan denetimiyle bırakılır», «bırakılmaz» olarak bölmektedir.

## AI'a uygun işler

- Taslak: E-posta veya makale taslağı, başlık önerileri
- Özetleme ve düzenleme: Toplantı notlarının özeti, uzun metnin kısaltılması
- Dönüşüm: Yazım hatalarının düzeltimi, madde işaretine dönüştürme, çeviri taslağı
- Fikir üretimi: Seçenekler veya doğrulama noktalarının bulunması

Bunların hepsi, nihai ürünün bir kişi tarafından okunup kullanılması gerekir. Yinelemeli işlerin otomasyonu [AI ile işsel otomasyon kontrol listesi](/sns-affiliate-loop/2026/12/13/ai-work-automation-checklist/) ile açıklanmıştır.

## İnsan denetimiyle bırakılacak işler

- Müşteri yönelik metin: Gerçekler ve sözlaşmış içerik ile karşılaştırılmalıdır
- Sayısal hesaplama: Fatura veya teklif tutarları tekrar hesaplanır
- Kişisel bilgi içeren işlem: Müşteri listesi veya hesap bilgisi, girişten önce uygunluğu kontrol edilir
- Sözleşme · vergi · hukuki konuların özetlenmesi: Karar bir uzman tarafından doğrulanır

Kişisel Veri Koruma Komitesi, üretken AI hizmetlerinin kullanımıyla ilgili uyarıları yayınlamıştır. Kişisel bilgi girilmeden önce, hizmetin kullanım şartları ve giriş bilgisi öğrenme için kullanılıp kullanılmayacağı ayarları kontrol edin. Yerel bilgisayarda çalışan AI kullanılıyorsa [yerel AI ile çalışma kontrol listesi](/sns-affiliate-loop/2026/12/13/ai-local-ai-privacy-checklist/) da incelenebilir.

## AI'a verilmeyen işler

- Nihai karar: Sözleşme, vergi beyanı, işe alım gibi sorumluluk gerektiren karar
- Dışarı doğru işlem: E-posta gönderme, satın alma, silme, yayınlama AI ile doğrudan gerçekleştirilmez
- Kişisel bilgi ve hassas bilgi girişi: Girilecek bilginin önceden sınırı belirlenir
- Kanıtlanmamış bilgi: Kaynak gösterilmeyen sayı veya gerçik, doğrudan kullanılmaz

AI ajanları gibi bir dizi işlem yürüten sistemler kullanıldığında, erişim ve denetim noktaları önceden belirlenir. Ayrıntılar [AI ajanına iş devretme kontrol listesi](/sns-affiliate-loop/2026/12/13/ai-agent-delegation-checklist/) ile açıklanmıştır. Çalışma ortamında AI kullanımına yönelik kılavuz, Ekonomi, Sanayi ve Teknoloji Bakanlığı'nın «AI İşletmeci Rehberi Araştırma Toplantısı» ile açıklanmıştır.

## Task yapıldıktan sonra kayıt tutulur

Ne yapıldı, hangi çıktı elde edildi, ne iş yapıldı, kim tarafından onaylandı kısaca kaydedilir. Aynı işlem tekrar edilecekğinde, önceki kayıt ya da yapılan hata bakılarak ne kadar görevlendirilebileceği kendi kaydı üzerinden değerlendirilir. Üretilen metin veya görüntü yayınlandığında telif hakkına da dikkat edilmelidir, Kültür Bakanlığı «AI ve Telif hakkı Hakkında» ve ilgili denetim listesini yayımlamıştır.

## Özet

- AI'a iş verilip veremeyeceği, geri alınabilirliği, denetimin kolaylığı ve sorumluluk kriterlere göre bölünür
- Taslak · özet · dönüştürme · fikir üretimi AI'ya bırakılır
- Sayı · müşteri · kişisel bilgi · bilgi · hukuk · mükafa · vergilendirme · hukuki kararlar insan tarafından denetlenir
- Sona yönlendirme · gönderme · silme · ödeme · AI'ya bırakılmaz
- Kişisel bilgi ve telif hakkına dikkat edilir, AI ile yapılan işler kaydedilir

## Kaynaklar

- Kişisel Veri Koruma Komitesi «Üretken AI Uygulamalarının Kullanımı İle İlgili Uyarı vb. İşlemler»: [sayfa](https://www.ppc.go.jp/news/careful_information/230602_AI_utilize_alert) (kontrol edildi: 2026-12-15)
- Kültür Bakanlığı «AI ve Telif hakkı Hakkında»: [sayfa](https://www.bunka.go.jp/seisaku/chosakuken/aiandcopyright.html) (kontrol edildi: 2026-12-15)
- Japonya Sanayi ve Teknoloji Bakanlığı «AI İşletmeci Rehberi Araştırma Toplantısı»: [sayfa](https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/index.html) (kontrol edildi: 2026-12-15)
- Japonya Bilgi İşlem Sanayii Derneği (IPA) «AI İşletmeci Rehberi Araştırma Toplantısı»: [sayfa](https://www.ipa.go.jp/disc/committee/expert-group-on-aigfb.html) (kontrol edildi: 2026-12-15)

---
layout: post
title: "Yapay zekâ toplantı tutanağına verilecek verilerin düzenlenmesi — ses, belge ve katılımcı bilgisini eşitleme adımları"
description: "Yapay zekâ toplantı tutanağının doğruluğu girilen veriyle belirlenir. Toplantının amacını, ses ve transkripsiyonu, dağıtılan belgelerle katılımcı adlarını, saklanacak bilgileri ve gündem başına bölümlemeyi vermeden önce düzenleme adımlarını topluyoruz."
category: ai
translation_key: ai-minutes-data-prep
lang: tr
permalink: /tr/2026/12/15/ai-minutes-data-prep/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52188.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIGBC+EQH8S2+4LJQ+5ZMCH"
affiliate_advertiser: "CJ School"

---

Toplantının sesini ve belgelerini olduğu gibi yapay zekâ tutanağına verirseniz ana fikir bulanıklaşır veya söylenmeyen içerik eklenir. Yapay zekâ tutanağın kalitesi, özetleme isteminden çok girilen veriyle değişir. Burada toplantının öncesi ve sonrasında eşitlenmesi gereken veriler ile vermeden önce gözden geçirme sırasını düzenliyoruz. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Yapay zekâ tutanağına verilecek veriler, amaç ve gündem, ses ve taslak, belge ve katılımcı, saklanacak bilgi ve bölümleme sırasıyla düzenlenir">
<defs><marker id="arr-ai-minutes-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Amaç ve gündem</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-minutes-data-prep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Ses ve taslak</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-minutes-data-prep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Belge ve katılımcı</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-minutes-data-prep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Saklama ve bölümleme</text>
</svg>
<figcaption>Verileri amaçtan başlayarak sırayla eşitlersiniz; sonunda kişisel bilgiyi saklayıp gündem başına bölümleyebilirsiniz.</figcaption>
</figure>

## Önce "neyin kalacağını" belirleyin

Yapay zekâya vermeden önce toplantının amacını ve kalmasını istediğiniz şeyi tek satırla belirleyin. Karar mı, yapılacak iş mi, tartışmanın akışı mı, sözlerin özgün hâli mi gerektiği veriyi değiştirir. Gündem varsa başlıkları olduğu gibi bölüm birimi yapabilirsiniz. Katılımcılara "bu toplantı yapay zekâ ile kaydedilecek" demek de sonraki kontrolleri azaltır. Toplantı türüne göre uygunluk [yapay zekâ toplantı tutanağının kullanım ayrımı](/sns-affiliate-loop/tr/2026/12/15/ai-minutes-when-to-use/) yazısında düzenlenmiştir.

## Sesi ve transkripsiyonu eşitleyin

Ses ve taslak, yapay zekâ tutanağın çekirdek verisidir. Google Meet'in yardımında transkripsiyona yalnızca toplantıda söylenen sözlerin girdiği, sohbet yazışmalarının girmediği belirtilir. Transkripsiyon düzenleyicinin Google Drive'ına kaydedilir, duraklatılamaz ve her başlatmada ayrı dosya üretilir. Uzun toplantının işlenmesinin fazla zaman aldığı da bildirilir.

Kayıtta sekiz saatlik üst sınır vardır; altyazıları birlikte kaydetmek de mümkündür. Bu yüzden toplantı ortada kesilirse veya birden çok dosyaya bölünürse saat ve gündem notu ekleyip sırayı tamamlayın. Zor duyulan yerlere işaret koyun; gerekirse dağıtılan belgelerden içeriği doğrulayın.

## Belgeyi ve katılımcı adlarını önce verin

Tutanağın hataları çoğu kez özel adların veya kısaltmaların yanlış duyulmasından doğar. Dağıtılan belgeleri, gündemi, katılımcıların adlarını ve görevlerini, yalnızca şirkette bilinen kısaltmaların anlamını sesle birlikte verirseniz yapay zekâ bağlamı karıştırması zorlaşır. Tablo ve grafik bozulabilir; yalnızca ana fikirleri yazıyla çıkarırsanız ele alınması kolaylaşır. Dosya adına da tarih ve toplantı adı koyun; sonradan karşılık ilişkisi izlenebilsin.

## Kişisel bilgiyi ve gizli bilgiyi çıkarın

Kayıt ve transkripsiyonda onay ile paylaşım kapsamının kontrolü gerekir. Ad, iletişim bilgisi, sağlık ve değerlendirme gibi özete gerekmeyen bilgileri saklayın veya kırpın. Kişisel bilginin ele alınışından endişe ediyorsanız Kişisel Bilgileri Koruma Komisyonu'nun yayımladığı kılavuza (genel bölüm vb.) bakın.

Dış yapay zekâ hizmetine verirken öğrenmeye kullanılıp kullanılmayacağını ve saklama süresini de kontrol edin. OpenAI'nin kurumsal açıklamasında varsayılan olarak müşteri verisinin model öğrenimine kullanılmadığı, Enterprise gibi bazı planlarda saklama süresinin seçilebildiği belirtilir. Ancak bireysel ile kurumsal, plana göre koşullar farklıdır; sözleşme içeriğini şirket kurallarınızla karşılaştırın.

## Uzun toplantıyı gündemle bölümleyin

Hepsini bir seferde verirseniz ana fikirler öncesi ile sonrası karışabilir. Gündeme göre bölün; her bölümün başına "tarih, gündem, katılımcı, belge adı" yazın. Bölüm başına "yalnızca kararlar", "yalnızca yapılacak işler" diye isteyin; bütünün özetini sona bırakınca sonucu kontrol etmesi kolaylaşır. Yapay zekâya "belgede bulunmayan şeyi eklemesin", "belirsiz noktayı belirsiz yazsın" deyin.

## Vermeden önce kontrol listesi

| Madde | Kontrol edilecek şey |
| --- | --- |
| Amaç | Neyin kalacağı toplantı olduğu, çıktının belirlenip belirlenmediği |
| Ses ve taslak | Eksik bölümler, çok dosyalılık, zor duyulan yerlerin işaretleri |
| Belge ve ad | Dağıtım belgesi, katılımcı adları, kısaltmaların anlamı |
| Gizlilik | Onay, saklanacak bilgi, saklama süresi ve paylaşım kapsamı |
| Bölümleme | Gündeme göre bölünme ve her bölümün başlığı |
| İstem | Veri ile istemi ayırmak, çıktı biçimini belirtmek |

Verdikten sonra da özel adları ve sayısal değerleri insan karşılaştırır. Taslağı düzeltme adımları yapay zekâ transkripsiyon taslağını düzeltme kontrolünde, tutanağın bütününün kontrol maddeleri yapay zekâ toplantı tutanağını işte kullanma kontrol listesinde toplanmıştır.

## Özet

- Amaç ile çıktıyı önce belirleyip gündemi başlık birimi yapın
- Transkripsiyon çok dosyalı olabilir; saat ve gündemle sırayı tamamlayın
- Belgeyi, katılımcı adlarını ve kısaltmaları vererek özel ad hatalarını azaltın
- Kişisel bilgiyi saklayın; dış hizmetin öğrenim kullanımını ve saklama süresini kontrol edin
- Uzun toplantıyı bölümleyin; belirsiz noktayı belirsiz yazmasını isteyin

İlgili yazılar: [yapay zekâ çevirisine verilecek verilerin düzenlenmesi — özgün metin, terim ve simgeleri hazırlama adımları](/sns-affiliate-loop/tr/2026/12/15/ai-translation-data-prep/)

## Kaynaklar

- Google Meet Yardım «Google Meet'te transkripsiyonları kullanma»: [sayfa](https://support.google.com/meet/answer/12849897) (kontrol edildi: 2026-12-15)
- Google Meet Yardım «Video toplantıyı kaydetme»: [sayfa](https://support.google.com/meet/answer/9308681) (kontrol edildi: 2026-12-15)
- OpenAI «OpenAI'de kurumsal gizlilik»: [sayfa](https://openai.com/enterprise-privacy/) (kontrol edildi: 2026-12-15)
- Kişisel Bilgileri Koruma Komisyonu «Kişisel Bilgilerin Korunması Kanunu vb.»: [sayfa](https://www.ppc.go.jp/personalinfo/) (kontrol edildi: 2026-12-15)

---
layout: post
title: "Kış statik elektrikten masaüstü cihazlarını koruma — şarjı azaltma ve önceden boşaltma"
description: "Kışta statik elektrik neden olur ve PC ile çevre birimlerini kullanmadan önce nasıl boşaltılacağını, masa etrafındaki statik elektriği azaltma yöntemini düzenleriz."
category: desk
translation_key: iteration-160-desk-static-electricity
lang: tr
permalink: /tr/2026/12/15/iteration-160-desk-static-electricity/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51016.svg
---

Kışta, sandalyeden kalkarken veya kapı koluna dokunduğunuzda statik elektrik hissi artar. Statik elektrik yalnızca «pat!» diyen bir rahatsızlık olarak düşünülür ancak PC ve çevre birimlerinin elektronik bileşenleri için arıza kaynağı olabilir. EOS/ESD Derneği (Electrostatic Discharge Association), statik elektrik boşaltması (ESD)'nin parçaları andaki şekilde bozacabileceğini, aynı zamanda fark edilmeyen potansiyel zarar bırakıp daha sonra erken arızaya yol açabileceğini açıklamaktadır. Burada, şarjı azaltma yöntemleri ve cihaza dokunmadan önceki prosedürü düzenliyoruz. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Şarjı azaltma, güvenli bir şekilde boşaltma, çok fazla dokunmama sırasıyla cihazları koruma">
<defs><marker id="arr160" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="220" height="60" rx="10" fill="#312e81"/>
<text x="120" y="82" text-anchor="middle" fill="#ffffff" font-size="16">Şarjı azaltmak</text>
<path d="M235 75H285" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr160)"/>
<rect x="295" y="45" width="220" height="60" rx="10" fill="#312e81"/>
<text x="405" y="82" text-anchor="middle" fill="#ffffff" font-size="16">Güvenli bir şekilde boşaltmak</text>
<path d="M520 75H570" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr160)"/>
<rect x="580" y="45" width="210" height="60" rx="10" fill="#312e81"/>
<text x="685" y="82" text-anchor="middle" fill="#ffffff" font-size="16">Çok fazla dokunmama</text>
</svg>
<figcaption>Şarjı oluşturmadan, cihaza dokunmadan önce statik elektriği kaçırarak ve çok fazla dokunmadan, sırasıyla hareket edilir.</figcaption>
</figure>

## Statik elektrik cihazlara ne yapar?

Statik elektrik boşaltması, şarj yüklenmiş nesne ve başka bir nesne arasında elektrik yükünün aniden akmasıdır. İnsan vücudu bile, yürürlük veya giysilerin çekişmesiyle binlerce volt şarj alabilir. EOS/ESD Derneği, elektronik bileşenler küçük olduğundan küçük bir boşaltma bile etkileyebileceğini belirtir. Zarar görünür bir şekilde anında ortaya çıkabilir veya görünmez bir zarar bırakıp daha sonra erken arızaya yol açabilir. «Dokunduğunda bozulmamış gibi görünen» bir şey, güvenliğin kanıtı değildir.

## Kışta şarj neden daha fazla birikir?

Şarj miktarı, malzemenin türüyle birlikte temas ve ayrılma hızı ve nem oranından da etkilenir (EOS/ESD Derneği). Hava kuru olduğunda, giysi, halı ve sandalye oturma yüzesinde oluşan elektrik yüzeyden kaçmak zorlaşır, vücuda birikir. Japonya Meteoroloji Ajansı, hava kuruluğunun yangın ve yayılma gibi tehlikeli hava koşulları için kuru uyarısı verir. [masaüstü tohum cihazı kullanım öncesi kontrolü](/sns-affiliate-loop/2026/12/11/desk-humidifier-checklist/) da incelenebilir.

## Masa etrafında şarjı azaltma

Şarj, sürtünme ve kuru birleştiğinde daha çok oluşur. Cihaza dokunmadan önce fleece veya nişanese giymemek, halinin üzerine ayak sürmemek, sandalye yerekte çevirmemek gibi küçük düzenlemelerle vücuda biriken yük azalabilir. Kuru günlerde nemlendirici kullanın, su dizisi ve tank temizliğini kılavuz dahilinde yapın. Toz silerken cihazın kılavuzunda belirtilen yöntemi izleyin.

## Cihaza dokunmadan önce statik elektriği kaçırma

Metal masa kirişi veya kapı kolu gibi yüze Toplanabilir bir metal nesneye dokunarak işe başlayın. PC içini açacaksanız önce güç kesin ve kabloları çıkarın. Sık parça değiştirenler için liste üzerinden de düşünebilirsiniz. EOS/ESD Derneği, açıkta static hassas parçalarla çalışırken liste üzerinden grounding yapılması gerektiğini belirtir. Eldivenler de izolant malzemeden değil, iletken veya statik dağıtıcı olan seçin. Parçaları çıkarıp takma işleminin dikkat edilmesi gerekir.[klavye PCB'sinin hot swap desteği kontrolü](/sns-affiliate-loop/2026/12/12/keyboard-pcb-hotswap-checklist/) da incelenebilir.

## Dokunma şekli ve iş sırası

- Pin veya konektor metal uçlarına doğrudan dokunmayın, devre kartının kenarını veya metal braket tutun
- Parçayı çıkardıktan sonra, statik elektrikten koruma torbası veya orijinal kutuya koyun
- Zeminle doğrudan temas etmeyin, statik elektriği azaltma çalışma yüzeyinde çalışın
- Birden çok parçayı aynı çıkarmayın, değişecek parçayı sadece çıkarın
- Kabloları bağlamadan önce, metal ile temas ederek uç tutun

Dizüstü bilgisayar içini temizlerken de, şarj almaya devam eden fırça ile güçle sürüklemek yerine, üreticinin kılavuzunda belirtilen araçlar ve prosedürü önceliklendirin.[dizüstü bilgisayar fan temizleyici kullanım öncesi kontrolü](/sns-affiliate-loop/2026/12/12/laptop-fan-cleaner-checklist/) da incelenebilir.

## Depolama ve taşıma

ESD Derneği, statik hassas parçaların, düşük şarjlı, iletken ve statik dağıtıcı ambalajla kaplanması gerektiğini belirtir. Evde, satın alınan statik elektrikten koruma torbasını atmayın ve saklayın, plastik poşet veya kumaş poşet'in yerine kullanın. Taşırken parçaları dışarıdan poşete veya araç yastığına koymayın.

## Masa denetim listesi

| Denetim durumu | Yapılacaklar |
| --- | --- |
| Havanın kuruluğu | Nemlendirmeyi çok fazla veya çok az yapmaktan kaçının, su dizisi ve bakım yapın |
| Kalkış anı | Sandalye ve giysiyle sürtünmeyle şarjalanabilir, hemen parçaya dokunmayın |
| Cihazı açma | Metal ile temas edip şarjı dökün, sonra güç kesin ve kabloları çıkarın |
| Araç ve eldiven | İzolant eldivenlerden kaçının, iletken veya statik dağıtıcılıktan onaylayın |
| Saklama | Parçaları çıkmadan çekmeceye koymayın, statik elektrikten koruma torbası veya orijinal kutuda saklayın |

## Özet

- Statik elektrik anında arızaya neden olabileceği gibi, görünmez zarar bırakabilir
- Kuru mevimle nemlendirme ve sürtünmeyi azaltın
- Cihaza dokunmadan önce metal ile temas edip şarjı dökün, uçlara doğrudan dokunmayın
- Parçaları statik elektrikten koruma torbasıyla saklayın, statik elektriği azaltma yüzeyinde çalışın

## Kaynaklar

- EOS/ESD Derneği, Inc. «ESD Overview»: [sayfa](https://www.esda.org/esd-overview/) (kontrol edildi: 2026-12-15)
- EOS/ESD Derneği, Inc. «Part 2: Principles of ESD Control»: [sayfa](https://www.esda.org/esd-overview/esd-fundamentals/part-2-principles-of-esd-control/) (kontrol edildi: 2026-12-15)
- EOS/ESD Derneği, Inc. «Part 3: Basic ESD Control Procedures and Materials»: [sayfa](https://www.esda.org/esd-overview/esd-fundamentals/part-3-basic-esd-control-procedures-and-materials/) (kontrol edildi: 2026-12-15)
- Japonya Meteoroloji Ajansı «Hava Durumu Uyarı ve Uyarı Türleri»: [sayfa](https://www.jma.go.jp/jma/kishou/know/bosai/warning_kind.html) (kontrol edildi: 2026-12-15)

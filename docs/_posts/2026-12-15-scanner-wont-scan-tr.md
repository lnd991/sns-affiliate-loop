---
layout: post
title: "Tarayıcı okumadığı sırada denetim — güç ve bağlantı, Windows'a ekleme, uygulama seçimi, belge ve kapak sırasıyla"
description: "Tarayıcı okumadığı sırada, güç ve bağlantı, Windows'a tarayıcı ekleme, okuma uygulamasının seçimi, belge ve kapak durumu sırayla ayrım yapılır."
category: device
translation_key: scanner-wont-scan
lang: tr
permalink: /tr/2026-12-15/scanner-wont-scan/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56033.svg
---

Tarayıcı ile okuma başlatılamadığı sırada, neden tarayıcı gövdesiyle sınırlı değildir. Güç girilmemiş, PC'ye cihaz olarak eklenmemiş, okuma uygulaması seçilmemiş, bunlardan biri olması sıklıkla vardır. Az yüküyle sırayla denetlenir. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Tarayıcı okumadığı sırada güç ve bağlantı, tarayıcı ekleme, uygulama seçimi, belge ve kapak sırayla denetlenir">
<defs><marker id="arr52005" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Güç ve bağlantı</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52005)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Tarayıcı ekleme</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52005)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Uygulama seçimi</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52005)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Belge ve kapak</text>
</svg>
<figcaption>Önce cihazın PC tarafından görüldüğü denetlenir, sonra uygulama tarafına bakılır.</figcaption>
</figure>

## Güç ve bağlantı denetlenir

Tarayıcının gücünün açık olduğu ve USB kablosu veya LAN kablosunun çıkarılmadığı denetlenir. Kablosuz bağlantıda, tarayıcı ve PC'nin aynı ağda olduğu denetlenir. Çok işlevli cihazda, yazıcı olarak tanınmasına rağmen tarayıcı olarak eklenmemiş olabilir. Microsoft destek sayfası da, tarayıcı eklemeden önce güç ve bağlantı kontrolünü açıklamaktadır. USB hub üzerinden kullanılıyorsa, bir kez doğrudan bağlanarak denenir.

## Windows'a tarayıcı eklenir

'Ayarlar' → 'Bluetooth ve cihazlar' → 'Yazıcılar ve tarayıcılar' kısmında, hedef tarayıcının listede olduğu denetlenir. Listede yoksa ekleme seçilir ve üretici sürücüsü veya uygulaması eklendikten sonra yeniden denenir. Microsoft'un 'Install and use a scanner in Windows' kılavuzunda da Windows'a tarayıcı ekleme prosedürü açıklanmaktadır. Ağ üzerindeki tarayıcı, IP adresi değiştiğinde bulunamayabilir.

## Okuma uygulaması denetlenir

Windows'un 'Windows Fax and Scan' veya üretici uygulaması ile okuma denenir. Uygulamaya göre kullanılan tarayıcıyı seçmek için ayrı bir ayar olabilir. Okuma çözünürlüğü çok yüksekse, ortada durduğu gibi görünür. Önce çözünürlüğü standart ayarlara döndürüp denenir, başarılı olursa biraz artırılır. Kaydetme klasörüne yazma izni de gözden geçirilir.

## Belge ve kapak durumu denetlenir

Belge okuma yüzü aşağı doğru doğru konuma konur. ADF (otomatik belge akışı) kullanılırsa, belgeler düzenlenip kılavuzlara dayanır ve adet spesifikasyon içinde tutulur. Kapak açık kaldığında parlaklık sensörü hatalı çalışabilir. Cam yüzeyi kirliği veya parmak izi, yumuşak bir bezle hafifle silinir. Kalın bir kitap okunurken, kapak güçlü bir şekilde bastırılmamalıdır.

## Belirtilere göre ayrım yapılır

| Belirti | Şüpheli yer | Denetlenecek şey |
| --- | --- | --- |
| Listede görünmüyor | Bağlantı • ekleme | Güç, kabel, cihaz ekleme |
| Okuma başlatılmıyor | Uygulama • seçim | Uygulama içi tarayıcı seçimi, çözünürlük |
| Ortada duruyor | Belge • ADF | Belge düzenleme, cam kirliği |
| Yazıcı çalışıyor | Tarayıcı işlevi | Tarayıcı olarak eklenmiş mi |

## Düzeltilemediğinde denetim

Buraya kadar düzeltilemediğinde, farklı bir USB bağlantı noktası veya farklı bir PC ile denenir ve sürücünün güncel olup olmadığı denetlenir. Microsoft yazıcı desteği de, cihaz bulunamadığında ayrımı açıklamaktadır. Hiçbir PC'de okunamıyorsa, tarayıcı gövdesi veya ADF arızası da düşünülür ve üretici desteğine danışılır.

## Özet

- İlk olarak güç, kabel ve ağ bağlantısı denetlenir
- Windows yazıcı ve tarayıcı listesinde eklendiği denetlenir
- Uygulama içi tarayıcı seçimi ve çözünürlük ayarı denetlenir
- Belge yerleştirme, ADF ve cam kirliği gözden geçirilir, düzeltilmezse üreticiden danışılır

PC çevresindeki bakım ve çevre cihazı seçimi makalelerine de bakabilirsiniz. İlgili makaleler olarak tarama karanlık olduğunda ve okunamıyorsa denetim, yazıcı yazdırma yavaş olduğunda denetim ve ekran koyu kaldığında denetim makalelerine de bakabilirsiniz.

## Kaynaklar

- Microsoft Destek «Windows'da Tarayıcıyı Yükleyin ve Kullanın»: [sayfa](https://support.microsoft.com/en-us/windows/hardware/printer/install-and-use-a-scanner-in-windows) (kontrol edildi: 2026-12-15)
- Microsoft Destek «Windows'da Yazdırma Bağlantısı ve Yazdırma Sorunlarını Giderme»: [sayfa](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-connection-and-printing-problems-in-windows) (kontrol edildi: 2026-12-15)
- Microsoft Destek «Windows'da Yazıcı Bulunamadı ve Yazıcı Tanınmadı Hatalarını Giderme»: [sayfa](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-not-found-and-printer-not-recognized-errors-in-windows) (kontrol edildi: 2026-12-15)

---
layout: post
title: "Tarama karanlık olduğunda ve okunamıyorsa denetim — ayardan belge yerleştirmesine düzeltme"
description: "Tarama yapılmış görüntü karanlık ve yazı okunamıyor olduğunda, ön izlemede denetim, renk siyah beyaz ayarı, parlaklık ayarı, belge yerleştirmesi ve cam kirliği sırayla denetlenir."
category: device
translation_key: scanner-contrast-dark
lang: tr
permalink: /tr/2026/12/15/scanner-contrast-dark/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53005.svg
---

Tarama yapılsa bile görüntü karanlık ve yazı karartılarak okunamayabilir. Bu durumda tarama kendisi değil, okuma ayarları veya belge yerleştirmesinin nedeni olduğu genellikle vardır. Önce ön izlemede görünüş denetlenir. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Tarama karanlık olduğunda ön izleme, ayar, parlaklık ayarı, yerleştirme ve kirlik sırayla denetlenir">
<defs><marker id="arr53005" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Ön izleme denetimi</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53005)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Ayar türü</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53005)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Parlaklık ayarı</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53005)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Yerleştirme ve kirlik</text>
</svg>
<figcaption>Ön izlemede karanlık kontrol ettikten sonra ayar değiştirildiğinde, neyin düzeltileceği görünür.</figcaption>
</figure>

## Ön izlemede görünüş denetlenir

Tarama uygulamasının ön izlemesinde, belgenin tamamı karanlık mı yoksa sadece uçları mı karanlık denetlenir. Ön izleme aşamasında yazı okunamıyorsa, ayar tarafındaki olasılık yüksektir. Windows standart tarama veya üretici uygulamasıyla, okumadan önce ön izleme yapılarak alan belirlenme prosedürü kılavuzda gösterilmiştir.

## Renk, siyah-beyaz ve çözünürlük türü denetlenir

Okuma türünün renk, gri tonlamalı mı siyah-beyaz mı denetlenir. Siyah-beyaz olarak ayarlanmışsa, orta tonlar karartır ve ince yazılar kaybolabilir. Yazı odaklı belgedeki okuma gri tonlamalı olarak yapılır ve yoğunluk denetlenir. Çözünürlük düşük olduğunda yazı dağılır, bu yüzden kullanım amacına göre artırıp karşılaştırılır.

Microsoft'un 'Install and use a scanner in Windows' kılavuzunda Windows'a tarayıcı ekleme ve kullanım prosedürü açıklanmıştır.

## Parlaklık ve kontrast ayarlanır

Uygulamada parlaklık veya kontrast ayarlama seçeneği varsa, ön izlemede azarları artırıp yazının okunup okunmadığı karşılaştırılır. Fazla arttırıldığında arka plan beyaz uçar, bu yüzden yazı ve arka planın her ikisinin de kaldığı bir aralık belirlenir. Ayarlama seçeneği yoksa, okuma türü değiştirilerek karşılaştırılır. Fotoğraf veya görüntü belgesi, yazı belgesinden farklı bir ayarla denenir.

## Belge yerleştirmesi ve cam kirliği denetlenir

Belge yanlış yerleştirilmişse ya da kapak açık kalmışsa uçları karanlık olabilir. Yön ve konum ayarlanır, kapak sıkı bir şekilde kapatılır ve yeniden denenir. Okuma camında parmak izi veya toz varsa, ilgili kısım karanlık çıkabilir. Güç kapatma vb. üretici talimatı kapsamında silinir ve deterjan veya nem doğrudan sıcramaz. Otomatik belge birimi (ADF) kullanılıyorsa, arkaya yüz veya yönde yerleştirme de kılavuzda denetlenir.

## Belirtilere göre ayrım yapılır

| Belirti | Şüpheli yer | Denetlenecek şey |
| --- | --- | --- |
| Tamamı karanlık | Ayar türü • parlaklık | Gri tonlamalı, ayarlama seçeneği |
| Uçları karanlık | Yerleştirme • kapak | Konum, yön, kapak kapatma |
| Kısmı gölge var | Cam kirliği | Üretici prosedürle silme |
| İnce yazılar kayboluyor | Siyah-beyaz ayarı | Gri tonlamalı olarak yeniden okunur |

## Özet

- Ön izlemede tamamı mı uçları mı karanlık denetlenir ve neden kapsamı ayrılır
- Siyah-beyaz yerine gri tonlamalı gibi okuma türü değiştirilerek karşılaştırılır
- Parlaklık ve kontrast azarları ayarlanır ve yazının okunabildiği bir aralık belirlenir
- Yerleştirme, kapak ve cam kirliği denetlenir ve üretici prosedürü kapsamında temizlenir

PC çevresindeki denetimler için uzaktan çalışma PC bakımı ve çevre cihazı seçimi makalelerine de bakabilirsiniz.

## Kaynaklar

- Microsoft Destek «Windows'da Tarayıcıyı Yükleyin ve Kullanın»: [sayfa](https://support.microsoft.com/en-us/windows/hardware/printer/install-and-use-a-scanner-in-windows) (kontrol edildi: 2026-12-15)
- Microsoft Destek «Windows'da Yazdırma Bağlantısı ve Yazdırma Sorunlarını Giderme»: [sayfa](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-connection-and-printing-problems-in-windows) (kontrol edildi: 2026-12-15)

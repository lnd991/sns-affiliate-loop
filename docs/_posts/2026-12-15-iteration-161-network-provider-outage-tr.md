---
layout: post
title: "İnternet sağlayıcısı arızası mı bu? — bölünme prosedürü"
description: "İnternetin çalışmadığı zaman, kendi cihazınızı, hat ve sağlayıcı sırasıyla bölüp, resmi iş kesintisi bilgilerini kontrol eden prosedür düzenlenir."
category: network
translation_key: iteration-161-network-provider-outage
lang: tr
permalink: /tr/2026/12/15/iteration-161-network-provider-outage/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51017.svg
---

Evde çalışırken internet bağlantısı kesildiğinde, kendi cihazınızla ilgili bir sorun mu yoksa dışarıdan bir sorun mu olduğu önce belirlenmek istenir. Sebep hat sağlayıcısı, internet servis sağlayıcısı veya kendi cihazınızla ilgili olabilir. Kontrol sırası ve resmi bilgi kaynaklarının kullanımı düzenlenir. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

## Önce «nerede çalışmıyor» bölün

Destekle iletişime geçmeden önce, sorunun kapsamı not alınır. Kapsama göre şüphe edilen yer değişir.

| Belirti | Şüphe edilen yer | Kontrol şekli |
| --- | --- | --- |
| Belirli bir cihaz çalışmıyor | Cihazın ayarları | Aynı Wi-Fi'ye başka bir cihaz bağlanıp bağlanmadığına bakılır |
| Evdeki tüm cihazlar çalışmıyor | Yönlendirici veya hat | Lambalara bakılır, kablolu bağlantı denenir |
| Belirli bir site açılmıyor | Sitenin kendi sunucusu | Diğer siteler açılıp açılmadığına bakılır |
| Yavaş veya kopma | Elektrik yoğunluğu | Kablolu bağlantı veya başka bir saat dilimiyle karşılaştırılır |

Akıllı telefonu mobil hat üzerinden kullanarak aynı siteyi açabiliyorsanız, ev hattında sorun olasılığı yüksektir.

## Kendi cihazınızdan başlayın

- Yönlendirici ve ONU (hat sonu cihazı) lambalarının durumu
- LAN kablosunun çıkıp çıkmadığı, doğru takıldığı
- Yönlendiricinin güç kablosu çıkarıp birkaç dakika bekledikten sonra tekrar takılması
- Başka bir cihaz veya kablolu bağlantıyla denenmesi

Yalnızca Wi-Fi kesiliyorsa, sinyal yoğunluğu veya cihaz tarafındaki ayarlar şüphelenilir. Ayrıntılı bilgi [Wi-Fi zaman zaman kopuyor olduğunda bölünme prosedürü](/sns-affiliate-loop/2026/12/15/iteration-147-device-wifi-drops/) ve [Wi-Fi'nin 2.4GHz ve 5GHz kullanımının kontrolü](/sns-affiliate-loop/2026/12/13/wifi-24ghz-5ghz-checklist/) ile açıklanmıştır.

## Hat sağlayıcısı ve sağlayıcı ayrı ayrı incelenir

Fiber hattının hat kısmı (Flets vb.) ve servis sağlayıcısı genellikle farklı kuruluşlardır, iş kesintisi bilgileri de ayrı ayrı yayınlanır. Doğu ve Batı Japonya için hat sağlayıcısı farklıdır, kendi bölgenize bakılır.

- Doğu Japonya bölgesi: NTT Doğu Japonya «İş kesintisi, afet ve deprem hakkında»
- Batı Japonya bölgesi: NTT Batı Japonya «İş ve kesinti bilgisi»
- Sağlayıcı: Sözleşme aldığınız kurumun iş kesintisi bilgisi (örneğin OCN)

NTT Batı Japonya sayfası, prefectür ve şehir/köy ve hizmet seçerek arama yapabilir, iş kesintisi bilgilendirme posta listesine de kaydolabilir. OCN sayfası da «OCN dışındaki iş ve kesinti bilgileri» olarak NTT Doğu/Batı Japonya ve Docomo ve Hikari TV gibi bağlantıları içerir, sağlayıcı sayfası üzerinden hat tarafındaki bilgiye erişilebilir.

## Resmi bilgiyi okurken

- İş ve kesintiyi ayırın (bakım nedeniyle kesme, kesinti anlamına gelmez)
- «İşlem devam ediyor» veya «Tamamlandı» ve bölge ve hizmetin kendi sözleşmenize uyup uymadığını görürsünüz
- Resmi bilgi yoksa kesinti olmadığı anlamına gelmez. NTT Batı Japonya sayfası da «iş kesintisi durumuna göre bilgi paylaşılmayabileceğini» belirtir. Hız yavaşlığı olduğunda da Wi-Fi sinyali veya günün yoğunluğu da etkili olur. Hat seçiminin kontrol noktaları [ev hattına başvurmadan önce kontrol edilecek 4 noktası](/sns-affiliate-loop/2026/12/09/iteration-068-home-internet-line/) ile açıklanmıştır.

## Kesinti olduğunda ve olmadığında

Kesinti bildiriliyorsa, resmi bilgi sayfasından geri dönüş süresi kontrol edilir, işi durdurulmaması için akıllı telefonun mobil hattı gibi alternatif hattı geçiş de düşünülebilir.

Bildirilmemişse, cihaz → kablolar → uçağı sırayla denetlenir, çözülmezse sağlayıcı destek hattı ile görüşülür. Sonraki kayıtları doğru ve hızlı ilerletmek için aşağıdakiler hazır tutulur:

- Meydana geldiği saat ve sürdüğü saat
- Kablolu mu kablosuz mu, hangi cihazlar etkilendi
- Yönlendirici model numarası ve görülen hata içeriği
- Resmi iş kesintisi bilgisini görüp görmediğiniz

## Özet

- Uç cihaz · yönlendirici · hat sırasıyla etki alanı belirlenir
- Hat sağlayıcısı ve sağlayıcısının resmi bilgileri ayrı ayrı kontrol edilir
- Bilgi yoksa kesinti olduğu anlamına gelmez, kayıt hazırlanarak sağlayıcıya danışılır

## Kaynaklar

- NTT Doğu Japonya «İş, Afet ve Deprem Hakkında»: [sayfa](https://www.ntt-east.co.jp/info/trouble.html) (kontrol edildi: 2026-12-15)
- NTT Batı Japonya «İş ve Kesinti Bilgisi»: [sayfa](https://outage.ntt-west.co.jp/info-report/ku010/kU010010/) (kontrol edildi: 2026-12-15)
- OCN «İş ve Kesinti Bilgisi»: [sayfa](https://support.ocn.ne.jp/maintenance/) (kontrol edildi: 2026-12-15)

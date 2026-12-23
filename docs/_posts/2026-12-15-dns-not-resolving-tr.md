---
layout: post
title: "Ad çözümlemesi yapılamadığında ayırt etme — DNS'ten başlayarak sırayla kontrol etmek"
description: "Ad çözümlemesi yapılamadığında IP adresiyle bağlanıp bağlanamama, DNS önbelleği, DNS sunucusunun ayarı, yönlendirici tarafı sırasıyla ayırt etme adımlarını düzenliyoruz."
category: network
translation_key: dns-not-resolving
lang: tr
permalink: /tr/2026/12/15/dns-not-resolving/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52012.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

«Sunucu bulunamıyor» gösterildiği hâlde Wi-Fi'in kendisi bağlı olabilir. Bu durumda kuşkulanılacak olan ad çözümlemesinden sorumlu DNS'tir. IP adresiyle bağlanıp bağlanamadığınızla ayırt ederseniz nedenin yeri görünür hâle gelir. 

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Ad çözümlemesi yapılamadığında IP ile bağlantı kontrolü, önbellek, DNS ayarı, yönlendirici sırayla kontrol edilir">
<defs><marker id="arr52012" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. IP ile bağlantı kontrolü</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Önbellek</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. DNS ayarı</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Yönlendirici tarafı</text>
</svg>
<figcaption>Adla açılamadığınızda sayıyla açılıp açılamadığı DNS'in sorunu olup olmadığını gösterir.</figcaption>
</figure>

## IP adresiyle bağlanıp bağlanamadığınızı kontrol edin

Önce adla değil IP adresinin sayılarıyla karşı tarafa erişilip erişilmediğine bakın. Windows'ta komut isteminde `ping` komutunu kullanıp varsayılan ağ geçidi ve DNS sunucusuna yanıt gelip gelmediğini kontrol edin. `ipconfig` ile güncel IP adresini ve DNS sunucusunu görmek başlangıç noktasıdır. Sayıyla bağlanıp adla açılamıyorsanız bu hat veya Wi-Fi değil, ad çözümlemesi tarafının sorunudur.

## DNS önbelleğini silin

Eski çözüm sonuçları önbellekte kaldıysa karşı tarafın adresi değiştikten hemen sonra gibi zamanlarda ad çözümlemesi başarısız olabilir. Windows'ta `ipconfig /flushdns` ile DNS istemci önbelleği silinebilir. Microsoft Learn'in `ipconfig` açıklamasında da bu seçenek yazılıdır. Sildikten sonra tarayıcıda bir kez daha yeniden açın.

## Adla sorgulamayı deneyin

`nslookup` kullanırsanız belirtilen ad için DNS sunucusunun ne döndürdüğünü kontrol edebilirsiniz. Microsoft Learn'in `nslookup` açıklamasında DNS sunucusuna soru iletilme yöntemi anlatılır. Adın çözülememesi, zaman aşımı gibi sonuçlar dönerse DNS sunucusu tarafındaki ayarın veya yanıtın sorunundan kuşkulanın. Google Public DNS'in sorun gidermesinde de DNS'e iletilen sorunun ulaşıp ulaşmadığını kontrol etme adımları yönlendirilir.

## DNS sunucusunun ayarını ve yönlendirici tarafını görün

IP adresinin alınması otomatik ayar ise DNS sunucusu da normalde yönlendiriciden gelir. PC tarafında elle DNS ayarı girdiyseniz geçici olarak otomatik ayara döndürüp deneyin. Hangi cihazda da ad çözülemiyorsa yönlendirici tarafındaki DNS ayarı veya yönlendiricinin yeniden başlatılmasıyla çözülebilir. Ayarı değiştirdikten hemen sonra bozulduysa o değişikliği geri almayı önceliklendirin.

## Belirtilere göre ayırt edin

| Belirti | Şüphelenilecek yer | Kontrol edilecek şey |
| --- | --- | --- |
| Yalnızca adla açılamıyor | DNS önbelleği ve ayarı | `ipconfig /flushdns`, otomatik ayara döndürmek |
| IP ile de erişilmiyor | Hat ve Wi-Fi | `ping` ile ağ geçidine yanıt |
| Yalnızca belirli site açılmıyor | Karşı tarafın ad çözümlemesi | `nslookup` ile çözülüp çözülmediğini kontrol etmek |
| Bütün cihazlarda açılmıyor | Yönlendirici tarafı | DNS ayarı ve yeniden başlatma |

## Özet

- Adla açılamadığınızda önce IP adresiyle erişilip erişilmediğini kontrol edin
- `ipconfig` ile güncel ayarı görün, önbelleği `/flushdns` ile silin
- `nslookup` ile DNS sunucusunun yanıtını kontrol edin
- Bütün cihazlarda oluyorsa yönlendirici tarafındaki ayarı ve yeniden başlatmayı kontrol edin

Hattın kendisinin kontrolünü [ev internet hattı seçimi](/sns-affiliate-loop/tr/2026/12/09/iteration-068-home-internet-line/)nde, evin bütünüyle ağ ortamını [evden çalışmada ev ofis ağı](/sns-affiliate-loop/tr/2026/12/09/iteration-139-home-office-network/) yazısında da görebilirsiniz.

Birlikte okunabilecekler: VPN'e bağlanılamadığında kontrol — hat, giriş bilgisi, uygulama ayarı ve şirket içi bağlantı sırayla ayırt etmek, LAN kablosunun lambası yanmadığında kontrol — fiş, port, kablo ve ayar sırayla görmek, Uzak masaüstünün gecikmesinin ayırt edilmesi — hat, karşı bilgisayar, görüntü yükü ve zaman dilimi sırayla görmek, IPv6 ile bağlanılamadığında — hat, yönlendirici ve cihazı ayırt etmek, [5GHz SSID'si görünmediğinde — cihaz ve yönlendiricinin ikisini birden kontrol etmek](/sns-affiliate-loop/tr/2026/12/15/wifi-5ghz-invisible/)

## Kaynaklar

- Microsoft Learn «ipconfig»: [sayfa](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (kontrol edildi: 2026-12-15)
- Microsoft Learn «nslookup»: [sayfa](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) (kontrol edildi: 2026-12-15)
- Google for Developers «Troubleshooting | Public DNS»: [sayfa](https://developers.google.com/speed/public-dns/docs/troubleshooting) (kontrol edildi: 2026-12-15)

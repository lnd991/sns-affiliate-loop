---
layout: post
title: "DNS ayarını gözden geçirme — evdeki ad çözümlemesini denetleme maddeleri ve geri alma yöntemi"
description: "DNS ayarını gözden geçirirken güncel değerlerin kaydı, PC, yönlendirici ve cihazın hangisinde belirtildiğinin kontrolü, öncelikli bakılacak maddeler, değişiklikten sonraki test ve geri alma yöntemini düzenliyoruz."
category: network
translation_key: dns-settings-review
lang: tr
permalink: /tr/2026/12/15/dns-settings-review/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52085.svgaffiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BITNH+2LH2R6+5XO8+5ZEMQ"
affiliate_advertiser: "即モバ"

---

Hat değişimi, yönlendiricinin yenilenmesi, iş için kullanılan cihazın eklenmesi. Bu tür fırsatların öncesinde ve sonrasında yalnızca DNS ayarı eski hâlinde kalabilir. Gözden geçirmenin amacı «hızlandıran ayar» girmek değil, şimdi nerede neyin belirtildiğini kavramak ve açıklanamayan üzerine yazmayı azaltmaktır. Değiştirmeden önce geri döndürülebilir durumun hazırlanmış olması ön koşuldur. Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="DNS ayarının gözden geçirilmesi kayıt, durum kontrolü, öncelikli maddeler, tek tek değiştirme, kontrol ve kayıt sırayla ilerler">
<defs><marker id="arr-dns-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="76" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Kayıt</text>
<path d="M144 75H168" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="168" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="236" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Durum kontrolü</text>
<path d="M304 75H328" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="328" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="396" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Öncelikli maddeler</text>
<path d="M464 75H488" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="488" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="556" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Tek tek değiştirmek</text>
<path d="M624 75H648" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="648" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="716" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Kontrol ve kayıt</text>
</svg>
<figcaption>Değiştirmeden önce kaydedin, öncelik düzeyi yüksek maddeden tek tek ilerleyin, bitince kaydı güncelleyin.</figcaption>
</figure>

## Gözden geçirmeden önce güncel ayarı not edin

Windows'ta komut isteminde `ipconfig /all` çalıştırırsanız her bağdaştırıcının DNS sunucu adresine kadar içeren ayarı listeleyebilirsiniz. Microsoft Learn'in açıklamasında da ipconfig'in TCP/IP ayar değerlerinin gösterimi ve DNS ayarının güncellenmesinde kullanılan komut olduğu yazılıdır. Yönlendiricinin yönetim ekranını ve akıllı telefonun Wi-Fi ayarını da açıp aynı biçimde güncel değeri not edin. Google Public DNS'in adımlarında da değişiklikten önce güncel sunucu adresinin yazılması önerilir. Tarih, neden, eski değerin üçlüsünü notta bırakırsanız bozulduğunda geri dönme kararı hızlanır.

## Ayar «PC, yönlendirici, cihaz»da ayrılır

DNS'in belirtilmesi tek yerde değildir. Yönlendiricinin DHCP ile bütün cihazlara dağıttığı değer, PC'ye elle girilen değer, akıllı telefonun «özel DNS»i veya tarayıcının DoH'su (HTTPS üzerinden DNS) gibi birden çok katman vardır. Cloudflare'in 1.1.1.1 yönlendirmesinde de varsayılanda ISS'nin DNS sunucusunun kullanıldığı, cihaza ve yönlendiriciye göre değişim hedefinin seçilebildiği anlatılır. PC'de elle ayar kaldıysa yönlendirici tarafındaki değerden öncelikli olabilmektedir. Önce katman katman «otomatik mi elle mi» düzenleyin, aynı DNS adresinin hem birincil hem ikincil yazılıp yazılmadığını da kontrol edin. Google da güvenilirlik için en az 2 adresin ayarlanmasını, aynı değerin belirtilmemesini yönlendirir.

## Öncelikle bakılacak maddeler

Bütününü bir seferde değiştirmeden şu sırayla kontrol edin.

- Nedeni olmayan elle ayarın kalmadığı (temelde otomatik almaya döndürüp durumu görmek)
- Önceki sağlayıcının veya eski yönlendiricinin adresinin IPv4'te veya IPv6'da kalmadığı
- İkincilin ayarsız kalıp kalmadığı veya birincille aynı değer olup olmadığı
- VPN'in, tarayıcının, cihazın ayarının DNS'i üzerine yazıp yazmadığı
- Aile üyelerinin cihazlarını da katarak aynı belirtinin görülüp görülmediği

Yönlendirici tarafının denetim maddeleri yönlendiricinin ayarını gözden geçirme yazısında, Wi-Fi tarafının ayarı Wi-Fi ayarını gözden geçirme yazısında ele alınır.

## Belirtiden bakılacak yeri belirleyin

DNS'de görev, soruyu vekâleten ileten çözümleyici (resolver) ile alan adının bilgisini tutan yetkili sunucu arasında bölünür (RFC 1034). Yalnızca bir sitenin bozuk olduğu durum ile bütün adların çözülemediği durumda kuşkulanılacak yer farklıdır.

| Belirti | Önce bakılacak yer | Kontrol edilecek şey |
| --- | --- | --- |
| Bütün cihazlarda ad çözülemiyor | Yönlendirici | Yukarı akışın DNS'i, yeniden başlatma |
| Yalnızca belirli PC | PC'nin ayarı | Elle DNS, VPN, hosts |
| Yalnızca belirli site açılmıyor | Cihaz ve tarayıcı | Önbellek, DoH, özel DNS |
| Ayar değişiminden hemen sonra bozuldu | Son değişiklik | Eski değere döndürmek |
| Yalnızca dışarıdayken açılmıyor | Cihaz | Ağ başına ayrı ayar |

## Değişiklik tek tek, kontrol ve kayda kadar

Değiştirdikten sonra `ipconfig /flushdns` ile DNS'in önbelleğini silip tarayıcıda yeniden açın. Microsoft Learn de DNS sorunlarında önbelleği silme amacını anlatır. Google'in adımlarında adla açıp açamama, IP adresiyle açıp açamama denenme yöntemi yönlendirilir. IP ile açılıp adla açılmıyorsa DNS'in ayarından kuşkulanın. Tersine ikisi de açılmıyorsa önce hat veya Wi-Fi tarafını kontrol edin. Ad çözümlemesinin ayırt edilmesi [ad çözümlemesi yapılamadığında kontrol](/sns-affiliate-loop/tr/2026/12/15/dns-not-resolving/) yazısında toplanmıştır. Bir süre kullanıp sorun çıkarsa eski hâline döndürün; en sonunda değişim tarihi, değer ve nedeni yeniden kaydedin.

## Özet

- Gözden geçirme değişiklik değil, PC, yönlendirici ve cihazın güncel değerini kaydetmekten başlar
- Elle ayar gerekçesizse otomatik almaya döndürülür, IPv4 ile IPv6'nın ikisine birden bakılır
- Birincil ve ikincil farklı adreste tutulur, üzerine yazan kaynak katman katman kontrol edilir
- Değişiklik tek tek yapılır, önbellek silme ile ad ve IP ikisiyle kontrol bir pakete bağlanır
- Sorun varsa eski değere döndürülür, değişim tarihi, değer ve neden güncellenir

## Kaynaklar

- Google for Developers «Get Started | Public DNS»: [sayfa](https://developers.google.com/speed/public-dns/docs/using) (kontrol edildi: 2026-12-15)
- Cloudflare Docs «Set up | 1.1.1.1»: [sayfa](https://developers.cloudflare.com/1.1.1.1/setup/) (kontrol edildi: 2026-12-15)
- Microsoft Learn «ipconfig»: [sayfa](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (kontrol edildi: 2026-12-15)
- RFC 1034 «Domain Names - Concepts and Facilities»: [sayfa](https://www.rfc-editor.org/rfc/rfc1034.html) (kontrol edildi: 2026-12-15)

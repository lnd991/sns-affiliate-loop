---
layout: post
title: "Mavi ekran e§Ä±ktÄ±ÄŸÄ±nda kayÄ±t tutma ÅŸekli"
description: "mavi ekran (durdurma kodu hatasÄ±) e§Ä±ktÄ±ÄŸÄ±nda, ekran bilgisi, olay ge¼nle¼ÄŸÃ¼, de¶ke¼m dosyasÄ±nÄ± bÄ±rakÄ±p sebebe doÄŸru inmeye kullanÄ±lan prosede¼r de¼zenlenir."
category: device
translation_key: iteration-151-device-bsod-record
lang: tr
permalink: /tr/2026/12/15/iteration-151-device-bsod-record/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51007.svg
---

Mavi ekran, Windows'Ä±n ge¼venli bir ÅŸekilde e§alÄ±ÅŸmaya devam edemediÄŸi ie§in iÅŸlemi durdurduÄŸu Â«hata denetimi (durdurma kodu hatasÄ±)Â» ekranÄ±dÄ±r. e§oÄŸu durumda yeniden baÅŸlatma ile normal iÅŸleme de¶ne¼le¼r, aynÄ± durdurma kodu tekrarlanÄ±yorsa, sebebe doÄŸru inmek ie§in kayÄ±t yardÄ±mcÄ± olur. burada, ekran e§Ä±ktÄ±ÄŸÄ±ndan hemen sonra bÄ±rakÄ±lmasÄ± gereken bilgi ve saklama yeri, kullanÄ±m ÅŸekli de¼zenlenir. Bu Te¼rke§e se¼re¼m, Japonca se¼re¼mdeki satÄ±ÅEortaklÄ±ÄŸÄ± baÄŸlantÄ±sÄ±nÄ± ie§ermez.

## e–nce ekran bilgisine bakÄ±n

durdurma kodu ekranÄ±nÄ±n alt kÄ±smÄ±nda, `PAGE_FAULT_IN_NONPAGED_AREA` veya `MEMORY_MANAGEMENT` gibi durdurma kodu ve e§alÄ±ÅŸÄ±rken olan mode¼l adÄ± ge¶sterilir. ekran akÄ±llÄ± telefonla fotoÄŸraf e§ekilerek yeterlidir. aynÄ± zamanda, meydana geldiÄŸi tarih-saat ve hemen e¶nceki iÅŸlem not alÄ±narak, sonraki be¶le¼nmeye kullanÄ±labilir.

- durdurma kodu (Ä°ngilizce kod adÄ± ve `0x...` bie§imindeki sayÄ±)
- ge¶sterilirse, mode¼l adÄ± (`ã€Esys` gibi)
- meydana geldiÄŸi tarih-saat ve hemen e¶ncesinde yapÄ±lan iÅŸlem (ge¼ncelleme, donanÄ±ma baÄŸlama e§Ä±karma, yazÄ±lÄ±m ye¼kleme)
- yeniden baÅŸlatmada aynÄ± belirti devam ediyor mu, tek seferlikte de¶nme¼ÅEme¼

Windows 11 24H2 se¼re¼me¼nden itibaren durdurma ekranÄ±nÄ±n siyahlaÅŸÄ±p, renk veya ge¶steriminin se¼re¼me ge¶re deÄŸiÅŸtiÄŸini Microsoft ae§Ä±klar. ge¶re¼ne¼m farklÄ± olsa da, durdurma kodu olarak aynÄ± ÅŸekilde ele alÄ±nÄ±r.

## Otomatik yeniden baÅŸlatmayÄ± durdurup de¶ke¼m tutun

durdurma sonrasÄ± PC hemen yeniden baÅŸlatÄ±rsa, ekranÄ± ge¶rmek ie§in zaman kalmaz. e¶nce Â«geliÅŸmiÅEsistem ayarlarÄ±Â» ae§Ä±lÄ±r, **sistem e¶zellikleri â†EgeliÅŸmiÅEayarlar â†EbaÅŸlatma ve kurtarma â†Eayarlar** ve ilerlenir, **hata ayÄ±klama bilgisi yazÄ±mÄ±** **otomatik bellek de¶ke¼me¼** yapÄ±lÄ±r. Microsoft prosede¼re¼ne ge¶re, ayarlamadan sonra deÄŸiÅŸiklik gee§erli olabilmesi ie§in yeniden baÅŸlatma yapÄ±lÄ±r.

de¶ke¼m dosyasÄ±nÄ±n saklama yeri, te¼re¼ne ge¶re belirlenir.

| de¶ke¼m te¼re¼ | saklama yeri |
| --- | --- |
| ke¼e§e¼k bellek de¶ke¼me¼ (256KB) | `%SystemRoot%\Minidump` |
| e§ekirdek bellek de¶ke¼me¼ | `%SystemRoot%\MEMORY.DMP` |
| tam bellek de¶ke¼me¼ | `%SystemRoot%\MEMORY.DMP` |
| otomatik bellek de¶ke¼me¼ | `%SystemRoot%\MEMORY.DMP` |

de¶ke¼m, sebep araÅŸtÄ±rmasÄ± ie§in malzeme olarak kullanÄ±lÄ±r ancak disk alanÄ± kullanÄ±r. disk boÅŸluÄŸu azsa, e¶nce [PC disk boÅŸluÄŸu temizleme makalesine de bakabilirsiniz] gibi de¼zenleme yapÄ±ldÄ±ÄŸÄ±nda rahatlÄ±k kalÄ±r.

## Olay ge¼nle¼ÄŸÃ¼ ile tarih-saat belirleyin

yeniden baÅŸlatÄ±ldÄ±ÄŸÄ±nda, olay ge¶re¼ne¼rleyicisi Â«Windows ge¼nle¼kleri â†EsistemÂ» ae§Ä±lÄ±r, durdurma gere§ekleÅŸen tarih-saat e¶be¼r tarafÄ±ndaki kritik hatalar kontrol edilir. Microsoft da sorun giderme aÅŸamasÄ±nda ilk adÄ±m olarak, olay ge¼nle¼ÄŸÃ¼ e¼zerindeki durdurma kodunun kontrol edildiÄŸini belirtir. ekranÄ± fotoÄŸraf e§ekmekten de vazen kalÄ±nmÄ±ÅŸsa, buradan durdurma kodu ipucu alÄ±nabilir olabilir.

## TekrarladÄ±ÄŸÄ± durumda be¶le¼nme sÄ±rasÄ±

kayÄ±t tamamlandÄ±ktan sonra, Microsoft'un ge¶sterdiÄŸi temel prosede¼rle be¶le¼ne¼r.

1. hemen e¶nce eklenen donanÄ±m varsa e§Ä±karÄ±p yeniden baÅŸlatÄ±n
2. baÅŸlatÄ±lamÄ±yorsa, ge¼venli modda baÅŸlatÄ±n
3. cihaz ye¶neticisinde Â«!Â» iÅŸareti olan donanÄ±mlara bakÄ±n, se¼re¼ce¼leri ge¼ncelleyin
4. disk boÅŸluÄŸunu saÄŸlayÄ±n (Microsoft 10-15% e¶nermektedir)
5. Windows Update'i uygulayÄ±n
6. iyileÅŸmezse, sistem geri ye¼kleme gibi kurtarma see§enekleri kullanÄ±n

Microsoft'un analizine ge¶re, durdurma hatasÄ± sebebi yaklaÅŸÄ±k %70 e¼e§e¼nce¼ taraf se¼re¼ce¼se¼, yaklaÅŸÄ±k %10 donanÄ±m, yaklaÅŸÄ±k %5 Microsoft kodu, kalan yaklaÅŸÄ±k %15 bellek bozulmasÄ±yla e§e¶ze¼lemez olan olarak ge¶sterilmiÅŸtir. yani, kayÄ±ttan kesinlikle sebep belirlendiÄŸi anlamÄ±na gelmez. ge¼ncelleme kontrole¼ [evden e§alÄ±ÅŸma PC bakÄ±mÄ± makalesine de bakÄ±labilir].

## KayÄ±t not ÅŸablonu

aÅŸaÄŸÄ±daki e¶ÄŸeleri nota eklemek, arama veya destekle ge¶re¼ÅŸmeyi kolaylaÅŸtÄ±rÄ±r.

- meydana geldiÄŸi tarih-saat ve o an kullanÄ±lan yazÄ±lÄ±m
- durdurma kodu ve mode¼l adÄ± (ekran fotoÄŸrafÄ± varsa ekleyin)
- hemen e¶nceki iÅŸlem (ge¼ncelleme, e§evre birimi baÄŸlama e§Ä±karma, ayar deÄŸiÅŸikliÄŸi)
- de¶ke¼m dosyasÄ±nÄ±n adÄ± ve saklama yeri
- denenmiÅEiÅŸlem ve ardÄ±ndan belirti

ge¼e§ kapanÄ±ÅŸÄ± veya yeniden baÅŸlatmanÄ±n alÄ±ÅŸÄ±lmadÄ±k ÅŸekilde olmasÄ± durumunda, ge¼e§ ve kablolama denetimi paralel olarak yapÄ±lÄ±r. [evden e§alÄ±ÅŸma ge¼e§ ve kablolama makalesine de denetim maddeleri toplanmÄ±ÅŸtÄ±r]. ayrÄ±ca, iÅEverilerini korumak ie§in, belirti yavaÅŸladÄ±ÄŸÄ±nda [yedekleme makalesine] bakÄ±larak yedeklenmek ge¼venlidir.

## e–zet

- durdurma kodu ekranÄ±, tarih-saat ve hemen e¶nceki iÅŸlemle birlikte fotoÄŸraf e§ekilip not alÄ±nÄ±r
- otomatik yeniden baÅŸlatma durdurulur, `MEMORY.DMP` veya `Minidump` de¶ke¼me¼ tutulur
- olay ge¼nle¼ÄŸÃ¼ ve kayÄ±t notu birden tutulup, se¼re¼ce¼ Â· donanÄ±m Â· disk boÅŸluÄŸu sÄ±rasÄ±yla be¶le¼ne¼r

## Kaynaklar

- Microsoft Destek Â«Windows'ta beklenmedik yeniden baÅŸlatma ve durdurma kodu hatalarÄ±nÄ±n giderilmesiÂ»: [sayfa](https://support.microsoft.com/windows/resolving-blue-screen-errors-in-windows-60b01860-58f2-be66-7516-5c45a66ae3c6) (kontrol edildi: 2026-12-15)
- Microsoft Learn Â«Durdurma kodu hatasÄ± veya hata denetimi sorun giderme - Windows ClientÂ»: [sayfa](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/stop-code-error-troubleshooting) (kontrol edildi: 2026-12-15)
- Microsoft Learn Â«Hata Denetimi Kodu ReferansÄ± - Windows se¼re¼ce¼leriÂ»: [sayfa](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/bug-check-code-reference2) (kontrol edildi: 2026-12-15)


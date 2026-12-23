---
layout: post
title: "Daftar periksa penanganan noise mikrofon — memisahkan \"dengung\", \"desis\", dan \"pecah\" di kantor rumah"
description: "Langkah saat noise masuk ke mikrofon dalam panggilan atau rekaman kerja dari rumah: membedakan dengung, desis, suara ketikan, gema, dan clipping, lalu memeriksa berurutan kabel, gain, phantom power, sample rate, daya USB, penempatan, pemrosesan perangkat lunak, dan ruangan."
category: device
translation_key: microphone-noise-reduction-checklist
lang: id
permalink: /id/2026/12/12/microphone-noise-reduction-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-864.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E3%2583%259E%25E3%2582%25A4%25E3%2582%25AF%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

Noise mikrofon lebih sering berasal dari kabel, catu daya, pengaturan, penempatan, dan ruangan daripada dari bodi mikrofon itu sendiri. Sebelum membeli yang baru, tentukan jenis noise-nya dan hilangkan satu per satu.

### 1. Tentukan jenis noise

Di «Noise Identifier» dari Shure, Anda bisa mendengarkan langsung contoh dengung, clipping, dan lainnya.

| Terdengar sebagai | Penyebab umum | Yang diperiksa |
| --- | --- | --- |
| Dengung (rendah, terus-menerus) | Daya, pembumian, adaptor pengisi daya | Daya dan USB |
| Desis/buzz (terputus-putus) | Ponsel yang sedang diisi, daya USB | Perangkat di sekitar |
| Desis (tinggi, terus-menerus) | Gain berlebihan, sensitivitas mikrofon, kabel | Gain |
| Bunyi ketukan | Keyboard, getaran meja | Penempatan |
| Gema/terdengar teredam | Pantulan dinding atau jendela | Jarak dan peredaman suara |
| Berderak/pecah | Input berlebihan (clipping) | Gain |

Dengung yang berasal dari daya: di Jepang, listrik komersialnya 50 Hz di Jepang Timur dan 60 Hz di Jepang Barat, jadi dengung rendah pertama-tama dicurigai berasal dari sistem daya (batasnya di sekitar Sungai Fujikawa dan Itoigawa).

### 2. Ganti kabel dan terminal

Ganti kabel XLR dengan yang lain, dan untuk USB ganti kabel serta portnya lalu lepaskan hub. Saat mencabut atau memasang terminal, pegang bagian konektornya. Debu dan kelembapan pada anyaman juga bisa menjadi penyebab noise, jadi mikrofon kondenser terutama perlu diperhatikan cara penyimpanannya.

### 3. Gain dan phantom power

Focusrite menyarankan puncak rekaman sekitar -12 dBFS, bukan tepat di bawah 0 dBFS. Kalau terlalu tinggi, noise latar juga ikut membesar; kalau terlalu rendah, suara tenggelam. Gain input yang tidak dipakai diatur minimum. Mikrofon kondenser memerlukan phantom power (+48V): nyalakan setelah tersambung, dan cabut setelah dimatikan. Mikrofon dinamis biasanya tidak memerlukannya, tetapi periksa di buku petunjuk.

### 4. Sample rate dan daya USB

Samakan sample rate OS, aplikasi, dan antarmuka. Dengan 48 kHz, frekuensi hingga 24 kHz bisa direkam, dan 44,1 kHz atau 48 kHz sudah cukup untuk keperluan suara. Untuk daya USB, dengung kadang hilang jika kabel pengisi daya laptop dilepas. Langkah seperti mencoba port lain, menjauhkan ponsel yang sedang diisi, atau mengganti adaptor daya USB bisa efektif.

### 5. Jarak, sudut, dan fiksasi

RØDE menjelaskan cara menempatkan mikrofon 5–10 cm dari mulut dan menurunkan gain sebesar itu. Mikrofon directional diarahkan ke mulut. Pola cardioid lebih tahan terhadap suara sekitar dibanding omni, dan mendekatkan mikrofon menimbulkan efek proksimitas yang menambah bass. Karena getaran meja juga tertangkap, gunakan lengan dan shock mount, lalu pasang di permukaan yang berbeda dari keyboard. Untuk bodi mikrofon, lihat juga [pemeriksaan sebelum memakai mikrofon untuk kerja dari rumah](/sns-affiliate-loop/id/2026/12/12/microphone-selection-checklist/); untuk lengan, lihat juga [pemeriksaan sebelum memilih lengan mikrofon](/sns-affiliate-loop/id/2026/12/12/microphone-arm-selection-checklist/).

### 6. Pemrosesan perangkat lunak paling akhir

Noise gate menghilangkan noise latar saat hening, tetapi juga memotong napas dan akhir kata. Noise suppression bisa membuat suara selain vokal terdengar teredam. «Audio enhancement» di Windows 11 juga, jika perlu, dinonaktifkan per perangkat lalu dibandingkan. Kurangi sumbernya lebih dulu, baru pasang satu saja dan bandingkan sebelum-sesudah lewat rekaman.

### 7. Dasar-dasar ruangan

Tirai tebal, rak buku, dan karpet mengurangi pantulan nada tinggi. Menurut Shure, panel peredam suara sulit menyerap nada rendah kalau tebalnya kurang dari 100 mm, dan nada rendah cenderung menumpuk di sudut, jadi berhati-hatilah jangan menempel terlalu banyak. Peredaman suara adalah tindakan untuk gema di dalam ruangan, sedangkan penyekatan suara adalah tindakan untuk kebocoran suara ke luar; tujuannya berbeda.

### 8. Uji A/B

1. Kunci jarak dan sudut, lalu baca teks yang sama.
2. Rekam 15 detik dalam keadaan hening, suara normal, dan suara lebih keras.
3. Ubah hanya satu hal setiap kali.
4. Bandingkan noise latar dan pecahnya dengan headphone, lalu coba juga di aplikasi rapat.
5. Catat kondisi dan hasilnya.

### Ringkasan

- Tentukan dulu jenis noise, baru perbaiki.
- Periksa berurutan kabel dan port, gain, lalu phantom power.
- Samakan sample rate, dan pisahkan pengaruh daya USB dari pengisi daya.
- Dekatkan mikrofon ke mulut dan jauhkan dari getaran meja.
- Pemrosesan perangkat lunak paling akhir. Pahami batas peredaman suara ruangan sebelum memakainya.

## Referensi

- Shure, «Noise Identifier»: [Halaman](https://www.shure.com/ja-JP/support/tools/noise-identifier) (diperiksa: 2026-12-12)
- Shure, «What's That Noise? And How to Fix It!»: [Halaman](https://www.shure.com/en-US/insights/whats-that-noise-and-how-to-fix-it) (diperiksa: 2026-12-12)
- Shure, «What is Phantom Power & Why Do I Need It?»: [Halaman](https://www.shure.com/en-US/insights/what-is-phantom-power-why-do-i-need-it) (diperiksa: 2026-12-12)
- Shure, «Microphone Directionality and Polar Pattern Basics»: [Halaman](https://www.shure.com/en-EU/insights/microphone-directionality-polar-pattern-basics) (diperiksa: 2026-12-12)
- Shure, «Sounding Out Home Studio Acoustics»: [Halaman](https://www.shure.com/en-US/insights/sounding-out-home-studio-acoustics) (diperiksa: 2026-12-12)
- RØDE, «Pemecahan masalah noise mikrofon USB»: [Halaman](https://help.rode.com/hc/ja/articles/9121263541647-USB%E3%83%9E%E3%82%A4%E3%82%AF%E3%81%AE%E3%83%8E%E3%82%A4%E3%82%BA%E3%83%88%E3%83%A9%E3%83%96%E3%83%AB%E3%82%B7%E3%83%A5%E3%83%BC%E3%83%86%E3%82%A3%E3%83%B3%E3%82%B0) (diperiksa: 2026-12-12)
- RØDE, «Why Does My Microphone Pick Up Background Noise and Keyboard Clicks?»: [Halaman](https://help.rode.com/hc/en-us/articles/7927789799823-Why-Does-My-Microphone-Pick-Up-Background-Noise-and-Keyboard-Clicks) (diperiksa: 2026-12-12)
- RØDE, «XLR Microphone Troubleshooting»: [Halaman](https://help.rode.com/hc/en-us/articles/6964228078095-XLR-Microphone-Troubleshooting) (diperiksa: 2026-12-12)
- RØDE, «What is Noise Isolation and How to Use It with RØDE Microphones?»: [Halaman](https://help.rode.com/hc/en-us/articles/8918573470607-What-is-Noise-Isolation-and-How-to-Use-It-with-R%C3%98DE-Microphones) (diperiksa: 2026-12-12)
- RØDE, «Memahami noise suppression dan vocal isolation di Windows 11»: [Halaman](https://help.rode.com/hc/ja/articles/14263964951311-Windows-11%E3%81%AB%E3%81%8A%E3%81%91%E3%82%8B%E3%83%8E%E3%82%A4%E3%82%BA%E6%8A%91%E5%88%B6%E3%81%A8%E3%83%9C%E3%83%BC%E3%82%AB%E3%83%AB%E3%82%A2%E3%82%A4%E3%82%BD%E3%83%AC%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AE%E7%90%86%E8%A7%A3) (diperiksa: 2026-12-12)
- Focusrite, «How high should I set the gain control on my interface?»: [Halaman](https://support.focusrite.com/hc/en-gb/articles/208958089-How-high-should-I-set-the-gain-control-on-my-interface) (diperiksa: 2026-12-12)
- Focusrite, «Penjelasan sample rate, bit depth, dan buffer size»: [Halaman](https://support.focusrite.com/hc/ja-jp/articles/115004120965-%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E3%83%AC%E3%83%BC%E3%83%88-%E3%83%93%E3%83%83%E3%83%88%E6%B7%B1%E5%BA%A6-%E3%83%90%E3%83%83%E3%83%95%E3%82%A1%E3%82%B5%E3%82%A4%E3%82%BA%E3%81%AE%E8%A7%A3%E8%AA%AC) (diperiksa: 2026-12-12)
- Chubu Electric Power, «Wilayah dan frekuensi»: [Halaman](https://www.chuden.co.jp/energy/ene_about/electric/chishiki/mame_area/) (diperiksa: 2026-12-12)
- Audio-Technica, «Apakah Anda tahu "cara menangani mikrofon yang benar"?»: [Halaman](https://www.audio-technica.co.jp/always-listening/articles/microphone-care/) (diperiksa: 2026-12-12)
- Audio-Technica, «Cara mengatasi noise saat memakai mixer audio [AT-UMX3]»: [Halaman](https://support.audio-technica.co.jp/answer/69dd94606b008984220c36a6/) (diperiksa: 2026-12-12)

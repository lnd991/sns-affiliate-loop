---
layout: post
title: "Pemeriksaan sebelum mengukur dan membaca latensi (nilai ping) jaringan rumah"
description: "Sebelum mengukur latensi saluran rumah, kami merangkum enam hal yang perlu dipastikan: tujuan ping, perbandingan kabel dan nirkabel, waktu pengukuran, jitter, pemisahan penyebab, dan pencatatan."
category: network
translation_key: home-network-latency-checklist
lang: id
permalink: /id/2026/12/12/home-network-latency-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-978.svg
affiliate: true
affiliate_link: "https://af.moshimo.com/af/c/click?a_id=5987843&p_id=54&pc_id=54&pl_id=616&url=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Artikel ini berisi iklan afiliasi (tautan produk).

Masalah seperti suara yang terputus dalam rapat web atau respons yang terasa terlambat satu ketukan tidak dapat dijelaskan hanya oleh kecepatan unduh dan unggah. Yang dilihat di sini adalah latensi (nilai ping) dan variasinya (jitter). Nilai ping adalah waktu perjalanan pulang-pergi data kecil yang dinyatakan dalam milidetik (ms); semakin kecil, semakin cepat responsnya. Untuk langkah mengukur kecepatan, lihat [Daftar periksa sebelum mengukur kecepatan jaringan rumah](/sns-affiliate-loop/id/2026/12/12/home-network-speed-test-checklist/); untuk memisahkan masalah, lihat Daftar periksa sebelum memisahkan masalah saat jaringan rumah bermasalah; dan jika Wi-Fi dicurigai, baca juga Pemeriksaan interferensi gelombang Wi-Fi.

Yang perlu diputuskan sebelum mengukur adalah «apa yang diukur agar penyebabnya diketahui». Nilai ping yang dilihat sekali tidak dapat membedakan apakah penyebabnya Wi-Fi, saluran, atau server. Jika tujuan dan kondisinya disamakan, angka menjadi bahan pertimbangan.

## Hal yang diperiksa sebelum memulai

Sebelum mengukur, tulis keenam item berikut di catatan atau tabel.

| Item pemeriksaan | Yang perlu dipastikan |
| --- | --- |
| Tujuan | Terhadap apa ping dijalankan. Apakah tiga tahap, yaitu router, server eksternal yang stabil, dan layanan yang dipakai, sudah ditentukan dan dicatat |
| Perbandingan kabel dan nirkabel | Apakah perangkat dengan kabel LAN serta perangkat Wi-Fi beserta pita frekuensinya sudah ditentukan, sehingga tujuan yang sama dapat diukur |
| Waktu pengukuran | Apakah waktu pengukuran seperti siang hari kerja, jam sibuk malam, atau hari libur sudah ditentukan agar dapat dibandingkan dalam kondisi yang sama |
| Jitter | Apakah sudah diputuskan untuk melihat bukan hanya nilai rata-rata tetapi juga selisih maksimum dan minimum serta kehilangan paket |
| Pemisahan penyebab | Apakah urutan kecurigaan sudah ditentukan: perangkat, router, ONU (perangkat penghenti saluran serat optik), saluran, atau server tujuan |
| Pencatatan | Apakah tabel untuk menyimpan tanggal dan waktu, tujuan, kabel atau nirkabel, rata-rata, maksimum, minimum, dan tingkat kehilangan sudah disiapkan |

## Pemeriksaan setelah pengukuran

Saat mengukur, perbanyak jumlah percobaan. Di Windows gunakan `ping -n 20 example.com`, di macOS atau Linux gunakan `ping -c 20 example.com`. Pertama jalankan `ping 192.168.1.1` ke gateway bawaan, lalu ke server eksternal; dari situ terlihat dari mana latensi mulai bertambah. Untuk menelusuri jalur, di Windows gunakan `tracert example.com`, di macOS atau Linux gunakan `traceroute example.com`.

Dasar pembacaan adalah mencurigai tempat munculnya selisih. Jika ping ke gateway lambat atau ada kehilangan paket, curigai jalur antara perangkat dan router (Wi-Fi atau kabel). Jika gateway cepat tetapi server eksternal lambat, kandidatnya ada di luar router (ONU, saluran, penyedia, server). Jika kabel memperbaiki keadaan, curigai sisi Wi-Fi; jika hanya memburuk pada waktu tertentu, curigai saluran atau pemakaian bersamaan.

Meskipun nilai rata-rata rendah, jitter atau kehilangan paket yang besar membuat suara rapat terputus. Lihat bukan hanya rata-rata tetapi juga nilai terburuk dan tingkat kehilangan. Latensi yang diperlukan berbeda menurut keperluan dan aplikasi, jadi paling pasti mengukurnya pada situasi pemakaian Anda sendiri. Saat mengubah pengaturan, ubah satu hal saja pada satu waktu dan ukur ulang dalam kondisi yang sama.

## Ringkasan

- Tentukan tujuan dalam tiga tahap (router, server eksternal, layanan yang dipakai) dan samakan kondisi sebelum mengukur
- Lihat bukan hanya rata-rata tetapi juga selisih maksimum dan minimum (jitter) serta kehilangan paket
- Curigai tempat munculnya selisih, ubah pengaturan satu per satu, bandingkan sebelum dan sesudah dalam kondisi yang sama, dan simpan catatan

## Referensi

- Badan Urusan Konsumen Jepang, «Undang-Undang tentang Hadiah dan Representasi serta ketentuan terkait»: [Halaman](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (diperiksa: 2026-12-12)
- Kementerian Kesehatan, Tenaga Kerja, dan Kesejahteraan Jepang, «Panduan pelaksanaan kerja jarak jauh yang tepat»: [Halaman](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (diperiksa: 2026-12-12)

---
layout: post
title: "Pengaturan penyortiran email kerja — dari desain folder hingga urutan aturan"
description: "Saat mengatur email kerja dengan folder atau label, tentukan dulu desain klasifikasinya, buat aturan berdasarkan domain pengirim dan subjek, lalu uji urutan serta cakupannya. Artikel ini juga merangkum batas antara email yang boleh diotomatiskan dan email yang harus dibaca manusia."
category: business
translation_key: email-filter-rules
lang: id
permalink: /id/2026/12/12/email-filter-rules/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-844.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%93%E3%82%B8%E3%83%8D%E3%82%B9%E3%83%A1%E3%83%BC%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Artikel ini berisi iklan afiliasi (tautan produk).

Ketika pertanyaan pelanggan, tagihan, pengiriman, dan notifikasi berkumpul di kotak masuk yang sama, email yang harus dibaca akan tenggelam. Mari kita susun urutannya: tentukan klasifikasi lebih dulu, buat aturan yang sempit, lalu uji.

## Tentukan desain folder lebih dulu

Gmail memakai "label", Outlook memakai "folder". Label Gmail berbeda dari folder (Bantuan Gmail). Pertama-tama tentukan empat jalur besar.

- Klien: per nama perusahaan
- Proyek: pekerjaan yang sedang berjalan
- Administrasi: faktur, kontrak, pajak, bank
- Kuitansi dan notifikasi: yang cukup dibaca saja

Nama proyek dibuat seragam, misalnya "2026_12_nama klien_produksi", dengan memasukkan tahun-bulan dan pihak lawan. Jangan membagi terlalu detail sejak awal; jaga tetap 10–15 folder.

## Buat kondisi dari domain pengirim dan subjek

Kondisi yang paling mudah ditangani adalah kombinasi "dari siapa" dan "kata di subjek". Jika domain klien adalah example.co.jp, gabungkan from:(@example.co.jp) dengan subject:(faktur OR penawaran). Subjek berbahasa Jepang memiliki banyak variasi penulisan untuk "faktur", "tagihan", "penawaran harga", "pengiriman", jadi daftarkan kemungkinan ungkapan yang terpikir dengan OR.

Di Gmail, uji kondisi di kotak pencarian, lihat hasilnya, lalu tekan "Buat filter". Operator pencarian seperti from:, subject:, has:attachment, filename:pdf dapat digunakan. Di Outlook, buat aturan baru lewat "Pengaturan" → "Email" → "Aturan", jadikan "Pengirim" atau "Subjek" sebagai kondisi dan "Pindahkan ke folder" sebagai tindakan.

## Hindari penyortiran berlebihan

Jika menyortir hanya berdasarkan pengirim, buletin, notifikasi otomatis, faktur, dan balasan dari perusahaan yang sama akan masuk ke tempat yang sama. Persempit sasaran pemindahan, dan biarkan email berikut tetap di kotak masuk.

- Proyek yang sedang berjalan yang memerlukan balasan atau keputusan
- Hal yang berkaitan dengan perubahan kontrak, nominal, atau tenggat
- Kontak dari pihak baru
- Notifikasi pembayaran, bank, pajak, prosedur hukum
- Komunikasi yang memuat data pribadi atau lampiran

Penilaian spam atau penghapusan tidak dilakukan dengan aturan; serahkan pada fitur layanan dan pemblokiran pengirim. Aturan penerusan juga sebaiknya tidak dibuat tanpa tujuan yang jelas karena dapat menyebabkan kebocoran informasi atau salah kirim. Bantuan Gmail pun memperingatkan bahwa filter penerusan hanya berlaku untuk email yang baru masuk. Jika perlu, periksa tujuan dan izin, lalu kirim dengan cara yang aman. Untuk pemeriksaan sebelum mengirim, lihat juga [Pemeriksaan pencegahan salah kirim email](/sns-affiliate-loop/id/2026/12/12/email-misdelivery-prevention-checklist/).

## Gunakan terpisah: sudah dibaca, belum dibaca, arsip

Tindakan penyortiran bukan hanya "pindahkan".

- Kuitansi dan notifikasi: pindahkan ke label atau folder, lalu tandai sudah dibaca
- Faktur dan yang menunggu balasan: pindahkan tetapi biarkan belum dibaca, tetap ada sampai diproses
- Buletin yang hanya dibaca: keluarkan dari kotak masuk dan arsipkan, lihat lewat label hanya saat perlu

Di filter Gmail, status sudah/belum dibaca dan arsip juga dapat dipilih sebagai tindakan; di Outlook, gabungkan "Pindahkan ke folder" dengan "Tandai sebagai sudah dibaca". Email yang bisa terlewat biarkan tetap belum dibaca.

## Periksa urutan dan pengujian

Aturan Outlook diterapkan dari atas daftar; jika "Hentikan memproses aturan lainnya" aktif, hanya aturan pertama yang cocok yang dijalankan (Bantuan Microsoft). Letakkan kondisi yang spesifik di atas dan yang luas di bawah.

Setelah mengatur, periksa dengan urutan berikut.

1. Kirim email uji dengan subjek dan pengirim yang berbeda ke diri sendiri
2. Sebelum menerapkan ke email yang sudah ada, lihat hasil pencarian apakah sasarannya terlalu banyak
3. Selama satu minggu, setiap hari periksa tujuan pemindahan dan status belum dibaca; jika ada salah sortir, persempit kondisi atau hentikan aturan

## Jika folder terlalu banyak, gantikan dengan pencarian

Ada situasi di mana pencarian lebih cepat daripada mencari "di mana email ini dimasukkan".

- from:client.co.jp subject:faktur
- has:attachment filename:pdf newer_than:30d
- label:kuitansi after:2026/01/01

Untuk pencarian berbahasa Jepang, perhatikan variasi penulisan nama perusahaan (ada tidaknya "Kabushiki Kaisha", lebar penuh atau setengah), dan uji dengan penulisan aktual yang diterima. Simpan pencarian yang sering dipakai dalam catatan. Sebulan sekali, tinjau jumlah di tiap folder dan aturan yang bekerja terlalu sering. Tambah folder kuitansi dan faktur hanya pada musim pelaporan pajak dan penagihan, lalu kembalikan setelah tenang.

## Ringkasan

- Tentukan dulu empat jalur klasifikasi dan seragamkan nama
- Gabungkan domain pengirim dan subjek dengan OR
- Email penting cukup dipindahkan dan dibiarkan belum dibaca
- Mulai dari kondisi sempit, dan uji selama seminggu

Bacaan terkait: Kiat pencarian email dan pembagian folder — menggunakan label dan kondisi pencarian secara tepat

## Referensi

- Bantuan Gmail «Membuat aturan filter email»: [Halaman](https://support.google.com/mail/answer/6579?hl=ja) (diperiksa: 2026-12-12)
- Bantuan Gmail «Membuat dan mengelola label di Gmail»: [Halaman](https://support.google.com/mail/answer/118708?hl=ja) (diperiksa: 2026-12-12)
- Bantuan Gmail «Mempersempit pencarian di Gmail»: [Halaman](https://support.google.com/mail/answer/7190?hl=ja) (diperiksa: 2026-12-12)
- Dukungan Microsoft «Manage email messages by using rules in Outlook»: [Halaman](https://support.microsoft.com/en-us/office/manage-email-messages-by-using-rules-c24f5dea-9465-4df4-ad17-a50704d66c59) (diperiksa: 2026-12-12)

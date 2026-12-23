---
layout: post
title: "Mengubah pemetaan tombol agar lebih mudah bekerja — prosedur remap yang dicoba satu per satu"
description: "Saat mengubah tombol yang sulit ditekan atau tidak dipakai menjadi peran lain, kami rangkum berurutan: mencatat pemetaan asli, memilih alat, memeriksa benturan dengan pintasan, perhatian pada layout Jepang, dan persiapan untuk mengembalikannya."
category: device
translation_key: keyboard-remap-checklist
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-899.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B01HGGWZMG/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
lang: id
permalink: /id/2026/12/12/keyboard-remap-checklist/
---

Salah tekan tombol yang sama, jari kelingking cepat lelah, tombol yang tidak dipakai malah mengganggu. Saat itu terjadi, "remap" alias mengubah pemetaan tombol berguna. Namun jika diubah sekaligus banyak, penyebabnya jadi tidak jelas; ubah satu per satu lalu coba.

## 1. Persempit tombol yang bermasalah menjadi satu

Tulis dalam satu baris situasi nyata yang mengganggu, seperti "ingin menekan Caps Lock tapi malah menekan Shift" atau "tombol konversi terlalu jauh". Jika ada nyeri, tinjau bukan hanya perubahan tombol, tetapi juga posisi keyboard dan waktu istirahat.

## 2. Catat pemetaan asli

Simpan nama dan peran tombol sebelum diubah dalam catatan atau tangkapan layar. Jika pengaturannya per aplikasi, tulis juga aplikasinya.

## 3. Periksa apakah pengaturan OS sudah cukup

Di macOS, «Pengaturan Sistem» → «Keyboard» → «Pintasan Keyboard» → «Tombol Modifier» memungkinkan mengubah perilaku Control atau Option, dan contoh mengubah Caps Lock menjadi Control ada di bantuan resmi. Bisa dikembalikan dengan «Kembalikan ke Default».

Di Windows, banyak tombol yang tidak bisa diubah hanya dengan pengaturan OS, jadi gunakan alat yang dijelaskan berikut.

## 4. Pilih alat

- Pengaturan OS: ubah hanya dalam cakupan yang didukung, seperti tombol modifier. Tidak perlu perangkat lunak tambahan
- Keyboard Manager di Microsoft PowerToys: di Windows dapat memetakan ulang tombol, pintasan, dan teks. Bisa juga ditentukan per aplikasi
- Firmware keyboard itu sendiri: jika modelnya mendukung, bisa diatur tanpa bergantung pada PC yang terhubung. Periksa model yang didukung dan cara pengaturannya di panduan produsen

Keyboard Manager PowerToys hanya aktif selama PowerToys berjalan. Jika ditutup, pemetaan ulang tidak berlaku, sehingga ini juga menjadi cara untuk mengembalikannya.

## 5. Global atau per aplikasi

Tombol yang sama bisa berbeda makna menurut aplikasi. PowerToys dapat memetakan ulang per aplikasi dengan menentukan nama proses. Cobalah dulu secara global, lalu pisahkan ketika ada aplikasi yang bermasalah agar pengaturannya tidak bertambah banyak.

## 6. Periksa benturan dengan pintasan

Buat daftar kombinasi yang sering dipakai sebelum dan sesudah perubahan. Misalnya salin, tempel, urungkan, simpan, ganti jendela, ganti bahasa input, dan hidup/matikan IME. Di Windows, Ctrl+Space untuk IME bahasa Mandarin, Windows+garis miring untuk konversi ulang, Windows+Space untuk ganti bahasa input. Jika tombol modifier dipindah, kombinasi tersebut bisa jadi sulit ditekan.

Selain itu, kombinasi yang dicadangkan OS seperti Windows+L dan Ctrl+Alt+Del serta tombol Fn tidak dapat dipetakan ulang. Di game, pemetaan ulang kadang tidak berfungsi, dan dokumentasi resminya pun tidak menyarankan penggunaannya. Untuk merapikan operasi yang sering dipakai, [cara menghafal pintasan keyboard](/sns-affiliate-loop/id/2026/12/12/keyboard-shortcut-learning/) juga bisa menjadi referensi.

## 7. Pada layout Jepang, periksa dulu tombol IME

Layout Jepang memiliki tombol yang tidak ada di layout Inggris, seperti han-kaku/zen-kaku, mu-henkan, henkan, katakana-hiragana, dan eisu. Hidup/matikan IME dan konversi bergantung pada tombol tersebut serta pengaturan IME, sehingga jika diubah ke peran lain, input bahasa Jepang bisa tidak berfungsi.

Periksa dulu pemetaan saat ini di pengaturan Microsoft IME, dan jika ingin diubah, mulailah dari tombol yang tidak terkait IME. Bahkan pada layout Inggris, operasi IME Jepang tidak selalu memakai tombol yang sama. Pola umum "Caps Lock jadi Ctrl" pun tidak langsung berlaku pada layout Jepang, karena ada model di mana Caps Lock berada di posisi tombol eisu. Cocokkan ukiran sebenarnya dengan nama tombol yang dikenali OS. Jika ingin meninjau sebelum mengganti layout, ada poin pemeriksaan di [pemeriksaan sebelum memilih layout keyboard](/sns-affiliate-loop/id/2026/12/12/keyboard-layout-selection-checklist/).

## 8. Urutan mencoba dan cara mengembalikan

Di aplikasi yang aman seperti Notepad, ketik bahasa Jepang dengan IME hidup dan mati, periksa pintasan yang sering dipakai, pengaturan setelah restart, dan hasil setelah dipakai seminggu.

Siapkan cara mengembalikan per alat: macOS «Kembalikan ke Default», PowerToys dengan menghapus atau menonaktifkan pengaturan, firmware dengan menyimpan file pengaturan sebelum menulis. Karena Keyboard Manager tidak berfungsi di layar login, jika mengubah tombol yang dipakai untuk kata sandi, pastikan dulu tersedia keyboard lain atau keyboard di layar.

## Referensi

- Microsoft Learn, «Memetakan ulang tombol dan pintasan PowerToys Keyboard Manager»: [Halaman](https://learn.microsoft.com/ja-jp/windows/powertoys/keyboard-manager) (diperiksa: 2026-12-12)
- Apple, «Mengubah perilaku tombol modifier di Mac»: [Halaman](https://support.apple.com/ja-jp/guide/mac-help/mchlp1011/mac) (diperiksa: 2026-12-12)
- Microsoft, «Pintasan keyboard Windows»: [Halaman](https://support.microsoft.com/ja-jp/windows/keyboard-shortcuts-in-windows-dcc61a57-8ff0-cffe-9796-cb9706c75eec) (diperiksa: 2026-12-12)

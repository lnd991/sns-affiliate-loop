---
layout: post
title: "Hal yang perlu dicek saat mengimpor flashcard buatan AI ke aplikasi"
description: "Hal yang perlu dipastikan berurutan sebelum mengimpor kartu keluaran AI ke aplikasi: format ekspor, pemisah, pengodean karakter, tag dan nama dek, duplikasi, serta tinjauan setelah impor."
category: learn
translation_key: learning-ai-flashcard-import-checklist
lang: id
permalink: /id/2026/12/12/learning-ai-flashcard-import-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9029.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E3%2582%25AB%25E3%2583%25BC%25E3%2583%2589%25E3%2582%25B1%25E3%2583%25BC%25E3%2582%25B9%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

Jika meminta AI membuat flashcard, daftar pertanyaan dan jawaban kembali sebagai teks percakapan atau tabel Markdown. Jika langsung ditempel ke aplikasi, judul dan teks penjelasan pun menjadi satu kartu, atau kolom bergeser di tengah jawaban. Jika Anda memahami catatan umum di [Hal yang perlu dicek sebelum memulai impor flashcard](/sns-affiliate-loop/id/2026/12/12/learning-flashcard-import-checklist/), dan cara impor serta ekspor di [Cara memilih aplikasi flashcard](/sns-affiliate-loop/id/2026/12/12/learning-flashcard-app-checklist/), maka hal yang perlu diputuskan bisa dipersempit.

## Tentukan format ekspor

Pertama, periksa format yang bisa dibaca tujuan impor (CSV, tab-separated, JSON, Markdown, dan sebagainya), dan jika ada beberapa pilihan, pilih yang paling sederhana. Kolom sering cukup empat: depan, belakang, tag, nama dek, dengan baris pertama sebagai nama kolom. Bentuk yang ditentukan langsung ditulis dalam instruksi ke AI. Jika ditentukan seperti «baris pertama front,back,tags,deck, pemisah koma, jawaban yang mengandung koma atau baris baru diapit tanda kutip», jumlah yang harus diperbaiki nanti berkurang. Buang dulu pembuka, daftar bernomor, blok kode, dan ringkasan yang tercampur di balasan AI sebelum diimpor, lalu pastikan awal dan akhirnya benar-benar kartu.

## Seragamkan pemisah

Seragamkan pemisah pada salah satu: koma, tab, atau titik koma. Tanda baca Jepang 「、」 bukan pemisah, dan koma setengah lebar di dalam jawaban akan memecah kolom di situ. Untuk koma atau baris baru di dalam jawaban, lindungi dengan mengapit kolom memakai tanda kutip ganda atau mengubah ke pemisah tab. Saat mengekspor dari tabel Markdown, hapus baris pemisah yang hanya berisi tanda hubung dan garis vertikal, lepaskan garis vertikalnya, lalu pindahkan setiap sel ke kolom. Buka di perangkat lunak spreadsheet dan pastikan jumlah kolom setiap baris sama.

## Pastikan tidak ada teks rusak

Seragamkan pengodean karakter ke UTF-8. Jika disimpan dengan perangkat lunak spreadsheet, bisa menjadi Shift_JIS (CP932) dan muncul teks rusak seperti 「縺」 (mojibake). Angka lingkaran (①), wave dash (〜), emoji, kanji lama, dan karakter khusus mesin mudah rusak, jadi buka beberapa baris di awal・tengah・akhir dan periksa dengan mata. Jika BOM UTF-8 ditambahkan, kadang ada karakter tak terlihat sebelum nama kolom di baris pertama; jika aplikasi tidak menyukainya, simpan ulang tanpa BOM.

## Beri tag dan nama dek

Tag adalah penanda untuk menyaring nanti. Beri hanya sedikit kata yang maknanya pasti: nama materi, bab, tanggal pembuatan, «AI», «perlu dicek», dan jangan mencampur lebar penuh・setengah atau huruf besar・kecil sehingga penulisannya goyah. Pemisah beberapa tag (spasi atau titik koma) disesuaikan dengan spesifikasi aplikasi. Dek dibuat satu per mata pelajaran atau materi; jika dipecah terlalu detail per bab, usaha melompatinya saat ulangan bertambah. Periksa daftar sebelum impor agar tidak membuat nama dek yang hanya berbeda huruf besar-kecil dari nama yang sudah ada.

## Jangan mengimpor duplikasi

Sebelum impor, urutkan dan lihat apakah ada pertanyaan yang sama di dalam file. Jika dibandingkan dengan mengabaikan bukan hanya kecocokan persis, tetapi juga spasi sebelum-sesudah, lebar penuh dan setengah, serta ada tidaknya tanda baca, duplikasi yang hanya berbeda penulisan juga bisa ditemukan. Jika menambahkan ke dek yang sudah ada, ekspor dulu dek itu dan cocokkan pertanyaannya. Penanganan duplikasi berbeda per aplikasi; impor teks Anki secara bawaan menganggap kartu dengan kolom pertama sama sebagai «perbarui», sehingga bisa menimpa jawaban yang sudah ada. Periksa apakah di layar impor bisa dipilih «abaikan» atau «tambahkan sebagai kartu lain», ambil cadangan, lalu masukkan sedikit ke dek percobaan.

## Tinjauan ulang

Segera setelah impor, hitung apakah jumlah baris sama dengan jumlah kartu, buka beberapa kartu dari awal・tengah・akhir, lalu periksa hubungan depan-belakang, baris baru, tag, dan nama dek. Pastikan juga dengan mencari pertanyaan yang sama bahwa duplikasi tidak bertambah. Terakhir, jalankan ulangan sekitar lima kartu, dan pastikan pertanyaannya unik serta jawabannya sesuai dengan materi asli. Saat memperbaiki, memperbaiki file asli lalu mengimpor ulang lebih mencegah kesalahan yang sama daripada memperbaiki satu per satu di aplikasi. Jika isi perbaikan dan alasannya ditinggalkan satu baris, Anda tidak perlu membuat kartu yang sama lagi.

## Ringkasan

- Pilih format yang bisa dibaca tujuan impor, tentukan nama kolom・pemisah・tanda kutip sebelum meminta AI mengeluarkan
- Buang pembuka dan blok kode; lindungi koma・baris baru・garis vertikal dengan tanda kutip atau tab agar jumlah kolom sama
- Simpan sebagai UTF-8, dan periksa angka lingkaran・wave dash・emoji di awal dan akhir
- Seragamkan penulisan tag dan nama dek, lalu cocokkan dengan daftar yang ada agar tidak terlalu banyak menambah
- Normalisasi dan bandingkan duplikasi sebelum impor, ambil cadangan, masukkan sedikit ke dek percobaan
- Setelah impor, tinjau jumlah・duplikasi・tag, lalu perbaiki file asli dan impor ulang

## Referensi

- Anki Manual「Text Files」: [Halaman](https://docs.ankiweb.net/importing/text-files.html) (diperiksa: 2026-12-13)
- RFC 4180「Common Format and MIME Type for Comma-Separated Values (CSV) Files」: [Halaman](https://www.rfc-editor.org/rfc/rfc4180) (diperiksa: 2026-12-13)
- Unicode「FAQ - UTF-8, UTF-16, UTF-32 & BOM」: [Halaman](https://www.unicode.org/faq/utf_bom.html) (diperiksa: 2026-12-13)

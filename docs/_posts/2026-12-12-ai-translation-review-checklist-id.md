---
layout: post
title: "Daftar periksa sebelum memakai terjemahan AI"
description: "Langkah-langkah sebelum menyerahkan teks asli ke terjemahan AI: cara menyerahkan teks asli, penetapan istilah dan gaya bahasa, pencocokan nama diri dan angka, terjemahan balik, ungkapan kultural, dan pemeriksaan akhir oleh manusia."
category: ai
translation_key: ai-translation-review-checklist
lang: id
permalink: /id/2026/12/12/ai-translation-review-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1307.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20review&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Artikel ini berisi iklan afiliasi (tautan produk).

Terjemahan AI bisa membuat draf materi atau email dalam waktu singkat, tetapi di sisi lain masih meninggalkan makna yang hilang, istilah yang tidak konsisten, dan ungkapan yang tidak wajar. Untuk dokumen yang dikirim ke mitra usaha atau tulisan yang dipublikasikan, menetapkan urutan pemeriksaan sebelum pemakaian akan mengurangi kelalaian. Untuk pemilihan alat, [cara memilih alat penulisan artikel AI](/sns-affiliate-loop/2026/12/13/ai-writing-tool-selection-checklist/) juga bisa menjadi rujukan; untuk penanganan informasi rahasia, [daftar periksa penggunaan AI chat secara aman](/sns-affiliate-loop/2026/12/13/ai-chat-work-safety-checklist/) juga bisa menjadi rujukan.

## 1. Tentukan tujuan dan pembaca

- Apakah draf untuk internal, dokumen untuk pelanggan, atau artikel yang dipublikasikan
- Apakah pembaca orang yang ahli di bidangnya, atau pembaca pertama
- Di mana bagian yang tidak boleh salah, seperti jumlah uang, tanggal, syarat kontrak, atau instruksi terkait keselamatan

Tentukan dulu «untuk draf atau untuk barang jadi».

## 2. Serahkan teks asli apa adanya

- Serahkan tanpa merusak struktur heading, paragraf, tabel, dan poin-poin
- Lampirkan konteks sekitarnya atau penjelasan makna istilah
- Pisahkan instruksi dan teks asli dengan jelas, seperti «Berikut ini teks aslinya»
- Untuk dokumen panjang, bagi per bagian, tetapi lampirkan daftar istilah yang sama setiap kali
- Jangan memperbaiki salah ketik di teks asli tanpa izin. Perbaikan yang mengubah makna dikonfirmasi kepada pembuatnya

Informasi rahasia atau informasi pribadi jangan ditempel apa adanya; ganti dulu, atau pakai alat yang kontraknya tidak memakai data untuk pelatihan.

## 3. Tentukan istilah dan gaya bahasa

- Tentukan istilah yang diterjemahkan dan yang tidak (nama produk, kode, URL)
- Seragamkan istilah yang sama dengan terjemahan yang sama (contoh: workspace menjadi «workspace»)
- Tentukan gaya bahasa (resmi atau santai, tingkat kesopanan, kata ganti orang pertama)
- Tentukan format keluaran dan penulisan (pertahankan Markdown, 13 Desember 2026, 1.000 yen)

API DeepL dapat mematok ungkapan dengan daftar istilah, aturan gaya, dan memori terjemahan, dan Google Cloud Translation juga dapat menentukan terjemahan nama produk atau kata ambigu dengan daftar istilah.

Contoh permintaan:

> Tolong terjemahkan bahasa Jepang berikut ke bahasa Inggris. Pembacanya mitra usaha dari luar negeri, dengan gaya dokumen bisnis yang sopan. Seragamkan «見積書» menjadi quotation dan «納品» menjadi delivery, dan jangan ubah jumlah uang, tanggal, atau nomor model. Jangan terjemahkan URL dan nama produk, dan beri tanda «[perlu dicek]» pada hal yang tidak jelas.

## 4. Cocokkan nama diri dan angka

Jangan hanya membaca hasil terjemahan, tetapi cocokkan satu per satu dengan teks asli berdampingan.

| Item yang diperiksa | Yang dilihat |
| --- | --- |
| Nama orang, perusahaan, produk | Apakah penulisannya tidak berubah, apakah sesuai dengan penulisan resmi |
| Nomor model, kode, URL | Apakah tidak diterjemahkan, atau simbolnya tidak hilang |
| Jumlah uang, persentase | Apakah digit, desimal, simbol mata uang, lebar penuh dan setengah tidak berubah |
| Tanggal, periode | Apakah urutan tahun-bulan-hari, sebelum-sesudah tenggat, dan hari dalam seminggu tidak bergeser |
| Negasi, syarat | Apakah «tidak ...» atau «dalam hal ...» tidak terbalik |

Untuk angka, cari nilai yang sama di teks asli dan hasil terjemahan; untuk nama orang atau produk, periksa penulisannya di situs resmi.

## 5. Periksa dengan terjemahan balik

Terjemahan balik adalah cara mengembalikan hasil terjemahan ke bahasa asal sekali lagi, lalu melihat apakah maknanya sesuai dengan teks asli.

- Lakukan hanya pada paragraf penting seperti kontrak, jumlah uang, dan prosedur
- Lihat apakah subjek, negasi, syarat, kala, dan kuantitas tidak berubah
- Tidak perlu menjadi kalimat yang persis sama dengan teks asli. Cari pergeseran makna
- Jangan dipakai untuk menilai gaya bahasa atau kewajaran

Bagian yang bergeser dikembalikan ke teks asli untuk diterjemahkan ulang, atau dikonfirmasi kepada manusia.

## 6. Perhatikan ungkapan kultural

- Untuk peribahasa atau idiom, jelaskan maknanya atau ganti dengan ungkapan yang mendekati
- Untuk sapaan musiman, acara, atau ungkapan religius, periksa apakah cocok dengan budaya pembaca
- Untuk gelar atau cara menyapa, sesuaikan dengan kebiasaan setempat, termasuk urutan nama
- Untuk perumpamaan, lelucon, atau teks iklan, utamakan maksudnya daripada menerjemahkan secara harfiah
- Periksa apakah asosiasi warna, angka, atau hewan tidak menjadi makna lain

Jika ragu, minta AI menjelaskan «bagaimana ungkapan ini akan dipahami pembaca setempat», lalu manusia yang memutuskan.

## 7. Lakukan pemeriksaan akhir oleh manusia

- Orang yang bisa membaca teks asli dan hasil terjemahan memeriksa kesalahan makna, yang hilang, dan tambahan yang berlebihan
- Lihat apakah istilah dan gaya bahasa konsisten, dan apakah ungkapannya aman untuk dipublikasikan atau dikirim
- Kembalikan istilah yang sudah ditetapkan ke daftar istilah, dan catat siapa memperbaiki di mana

ISO 17100:2015 adalah standar yang menetapkan persyaratan mutu layanan terjemahan, dan keluaran mentah terjemahan mesin tidak termasuk cakupannya. Perlakukan hasil terjemahan AI sebagai draf, dan gunakan setelah melalui pemeriksaan manusia adalah hal yang mendasar.

## Ringkasan

- Tentukan tujuan dan pembaca, lalu pakai dengan asumsi ada pemeriksaan akhir oleh manusia
- Serahkan teks asli dengan mempertahankan struktur dan konteks, dan tentukan istilah, gaya bahasa, serta penulisan
- Cocokkan nama diri dan angka berdampingan dengan teks asli
- Gunakan terjemahan balik untuk memeriksa pergeseran makna, bukan untuk menilai gaya bahasa
- Untuk ungkapan kultural, periksa sampai bagaimana hal itu dipahami pembaca setempat

Artikel terkait: [Pemeriksaan sebelum membuat catatan rapat dengan AI](/sns-affiliate-loop/id/2026/12/12/ai-meeting-notes-checklist/)

## Referensi

- ISO «ISO 17100:2015 Translation services — Requirements for translation services»: [Halaman](https://www.iso.org/standard/59149.html) (diperiksa: 2026-12-13)
- DeepL «API Documentation»: [Halaman](https://developers.deepl.com/docs) (diperiksa: 2026-12-13)
- Google Cloud «Creating and using glossaries (Advanced)»: [Halaman](https://cloud.google.com/translate/docs/advanced/glossary) (diperiksa: 2026-12-13)

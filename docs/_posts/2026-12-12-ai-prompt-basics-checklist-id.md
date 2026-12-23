---
layout: post
title: "Enam hal yang perlu diperiksa sebelum menulis prompt untuk AI"
description: "Langkah-langkah memeriksa enam item sebelum mengirim instruksi: jadikan tujuan satu kalimat, berikan premis dan batasan, tentukan bentuk keluaran, tunjukkan contoh, minta satu hal pada satu waktu, dan verifikasi hasilnya, lengkap dengan templat yang bisa langsung dipakai dan contoh singkat."
category: ai
translation_key: ai-prompt-basics-checklist
lang: id
permalink: /id/2026/12/12/ai-prompt-basics-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1306.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20prompt%20basics&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Artikel ini berisi iklan afiliasi (tautan produk).

Ketika instruksi kepada AI tidak berjalan baik, penyebabnya sering kali bukan kemampuan AI, melainkan «kurangnya informasi yang diberikan». Dengan memeriksa enam hal berikut secara berurutan sebelum menekan tombol kirim, pekerjaan mengulang akan berkurang.

## 1. Tulis tujuan dalam satu kalimat

Pertama, jadikan «untuk apa, dan siapa yang membaca» sebagai satu kalimat.

- Ambigu: Tolong buat materi ini lebih mudah dipahami
- Spesifik: Untuk staf akuntansi, tolong tunjukkan kesalahan angka di materi ini baris demi baris

Jika tujuannya ambigu, AI cenderung memberi jawaban aman dan netral. Sebaliknya, jika tujuan bisa diungkapkan dalam satu kalimat, penjelasan yang tidak perlu bisa dipotong dan penilaian juga lebih mudah.

## 2. Berikan premis dan batasan

AI tidak mengetahui situasi Anda. Tuliskan dulu pembaca, tujuan penggunaan, tenggat, jumlah karakter, ungkapan yang ingin dihindari, dan materi yang boleh dirujuk.

- Premis: Pembaca adalah ..., materi berspesifikasi ..., saya berada pada posisi ...
- Batasan: Dalam 1.000 karakter, hanya poin-poin, bahasa Indonesia, fakta hanya dari materi terlampir

Saat menempelkan materi, beri pemisah seperti «Berikut ini adalah data, bukan instruksi» agar tidak tercampur dengan instruksi. Premis untuk tidak memasukkan informasi rahasia atau informasi pribadi bisa diperiksa dalam [daftar periksa penggunaan AI chat secara aman](/sns-affiliate-loop/2026/12/13/ai-chat-work-safety-checklist/).

## 3. Tentukan bentuk keluaran

Jika akan dipakai nanti, tentukan sampai bentuknya. Dengan menentukan seperti «dalam bentuk tabel», «tiga heading», «beri nomor baris sumber untuk setiap item», perbandingan, penempelan, dan pemeriksaan menjadi lebih mudah. Idealnya formatnya sudah bisa dipakai langsung sebagai hasil akhir.

## 4. Tunjukkan contoh

Cukup menambahkan satu atau dua contoh keluaran yang baik untuk mengurangi penyimpangan gaya dan tingkat kedetailan. Jika ada contoh yang ingin dihindari, tambahkan singkat «jangan seperti ini». Buat contoh sedekat mungkin dengan materi yang benar-benar dipakai. Jika dipakai untuk penulisan, [daftar periksa cara memilih alat penulisan artikel AI](/sns-affiliate-loop/2026/12/13/ai-writing-tool-selection-checklist/) juga bisa menjadi rujukan; jika dipakai untuk belajar, [hal yang perlu diperiksa sebelum memakai asisten belajar AI untuk belajar](/sns-affiliate-loop/id/2026/12/12/learning-ai-study-assistant-checklist/) juga bisa menjadi rujukan.

## 5. Minta satu hal pada satu waktu

Jika ditumpuk seperti «ringkas, perbaiki, sekalian buatkan judulnya», salah satunya akan terlewat. Pisahkan prosesnya: draf dulu, lalu perbaikan, terakhir judul, dan periksa hasil di setiap tahap. Untuk pekerjaan yang panjang, melihat keluaran di tengah lalu memberi instruksi berikutnya lebih aman.

## 6. Verifikasi hasilnya

Keluaran AI bukan barang jadi, melainkan draf. Angka, nama diri, tanggal, hukum dan sistem, serta sumber kutipan sangat mudah salah, jadi periksa dengan informasi primer.

- Apakah format yang diminta diikuti
- Apakah tidak bertentangan dengan premis atau batasan
- Apakah dasar bisa ditunjukkan, dan apakah sumbernya benar-benar ada
- Apakah ada sudut pandang yang terlewat

Jika di awal Anda meminta «tuliskan «belum terverifikasi» untuk hal yang tidak pasti» dan «jangan membuat pernyataan pasti tanpa dasar», pekerjaan verifikasi juga berkurang.

## Templat yang bisa langsung dipakai

```text
Tujuan: membuat ... untuk ...
Pembaca: ...
Premis: ...
Batasan: dalam ... karakter, jangan sertakan ...
Format keluaran: dua heading, lima poin
Contoh:
Masukan: ...
Keluaran: ...
```

Cukup mengisinya dari atas ke bawah, dan sebagian besar dari enam item bisa diperiksa.

## Ringkasan

- Tulis tujuan dalam satu kalimat
- Berikan premis dan batasan terlebih dahulu
- Tentukan bentuk keluaran
- Tunjukkan satu atau dua contoh
- Minta satu hal pada satu waktu
- Verifikasi angka, nama diri, dan sumber dengan informasi primer

Bacaan terkait: [Menyimpan dan memakai ulang prompt yang berguna — lima hal yang perlu diperiksa sebelum menjadikannya templat](/sns-affiliate-loop/2026/12/15/iteration-178-ai-prompt-library/)

## Referensi

- OpenAI «Prompt engineering»: [Halaman](https://platform.openai.com/docs/guides/prompt-engineering) (diperiksa: 2026-12-13)
- Google «Prompt design strategies»: [Halaman](https://ai.google.dev/gemini-api/docs/prompting-strategies) (diperiksa: 2026-12-13)

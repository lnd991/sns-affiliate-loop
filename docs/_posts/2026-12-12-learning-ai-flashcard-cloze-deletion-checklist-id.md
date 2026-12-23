---
layout: post
title: "Hal yang perlu dicek saat membuat kartu isian (cloze) dengan AI"
description: "Prosedur pemeriksaan saat meminta AI membuat kartu isian (cloze): kapan isian cocok, jumlah rumpang per kartu, konteks yang dipertahankan, keunikan jawaban, pencocokan dengan kalimat sebelum-sesudah, dan tinjauan setelah dipakai."
category: learn
translation_key: learning-ai-flashcard-cloze-deletion-checklist
lang: id
permalink: /id/2026/12/12/learning-ai-flashcard-cloze-deletion-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50113-learning-ai-flashcard-cloze-deletion-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E5%8D%98%E8%AA%9E%E3%82%AB%E3%83%BC%E3%83%89&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

AI langsung mengerjakan tugas mengubah sebagian kalimat yang Anda berikan menjadi kartu isian. Namun, jika cara membuat rumpangnya salah, jawaban justru bisa terlalu mudah ditebak dari konteks, atau sebaliknya petunjuknya kurang sehingga tidak bisa dijawab. Sebelum mulai membuat, kuasai dasar-dasarnya di [Hal yang perlu dicek sebelum mulai membuat kartu isian](/sns-affiliate-loop/id/2026/12/12/learning-flashcard-cloze-checklist/), dan bacalah bersama [Hal yang perlu dicek sebelum membuat flashcard dengan AI](/sns-affiliate-loop/id/2026/12/12/learning-ai-flashcard-generation-checklist/) serta [Hal yang perlu dicek sebelum memakai asisten belajar AI untuk belajar](/sns-affiliate-loop/id/2026/12/12/learning-ai-study-assistant-checklist/), maka batas antara bagian yang diserahkan ke AI dan bagian yang Anda periksa sendiri menjadi jelas.

## Tentukan kapan isian dipakai

Isian (cloze deletion) adalah format yang menyembunyikan sebagian kalimat dan meminta Anda mengingat kata dari konteks sebelum-sesudahnya. Cocok untuk saat ingin menghafal istilah beserta penggunaannya dalam kalimat, menghafal kata kunci definisi, atau menghafal urutan prosedur serta pasangan angka dan item. Sebaliknya, tidak cocok untuk menghafal seluruh penjelasan konsep secara utuh, memasukkan daftar panjang apa adanya, atau jawaban yang berupa kalimat panjang. Untuk itu, pisahkan ke kartu bolak-balik. Jika perannya dibagi: "makna untuk kartu bolak-balik, penggunaan dalam kalimat untuk isian", Anda tidak perlu membuat isi yang sama dua kali. Selain itu, kalimat yang maknanya belum dipahami sulit dihafal meski dibuat isian, jadi pahami dulu baru jadikan kartu.

## Jangan menjejalkan terlalu banyak rumpang dalam satu kartu

{% raw %}Pada catatan isian Anki, jika nomornya dipisah seperti `{{c1::…}}` dan `{{c2::…}}`, setiap nomor menjadi kartu terpisah; jika digabung pada nomor yang sama, satu kartu berisi beberapa rumpang. Usahakan satu rumpang per kartu, paling banyak dua. Jika tiga tempat atau lebih disembunyikan, tidak jelas harus menjawab dari mana, dan satu kesalahan merusak rumpang lainnya. Jika beberapa rumpang disembunyikan dengan nomor yang sama, pastikan jawaban salah satunya tidak bisa ditebak dari rumpang lainnya. Penting juga membuat rumpang per kata, bukan menyembunyikan seluruh kalimat.{% endraw %}

## Pertahankan konteks

{% raw %}Sisakan petunjuk yang mempersempit jawaban tepat sebelum dan sesudah rumpang. Jika subjek dan objek ikut dihapus, kalimatnya menjadi bisa diisi apa saja secara gramatikal dan tidak bisa dijawab. Sebaliknya, jika penjelasan terlalu banyak tersisa, Anda bisa mengisinya tanpa berpikir. Jika kalimatnya panjang, perpendek dengan menyisakan hanya bagian yang ingin dihafal. Petunjuk seperti `{{c1::Canberra::city}}` di Anki dipakai sebagai bantuan saat benar-benar tidak bisa ingat; jangan menulis jawabannya sejak awal.{% endraw %}

## Pastikan jawaban unik

Ucapkan dengan suara keras untuk memastikan tidak ada kata lain yang bisa masuk ke rumpang yang sama. Jika ada beberapa kata yang mungkin, tambahkan kata keterangan atau tulis ulang kalimatnya untuk mempersempit jawaban. Nama diri, angka, okurigana, dan lebar penuh-setengah mudah berubah penulisannya, jadi tentukan satu penulisan jawaban dan tulis bentuk yang sama di sisi belakang. Penilaiannya empat tingkat: "lagi, sulit, benar, mudah", sehingga variasi penulisan berujung pada "lagi" atau "sulit". Menulis ulang kalimat agar jawabannya satu lebih mudah nanti daripada menambahkan jawaban alternatif di sisi belakang.

## Cocokkan dengan kalimat sebelum dan sesudah

Selalu cocokkan kalimat buatan AI dengan kalimat aslinya. Kembalikan rumpang ke kata asal, baca ulang, dan pastikan maknanya tidak berubah. Bandingkan angka dan nama diri satu huruf demi satu huruf dengan teks asli, dan periksa juga apakah bertentangan dengan paragraf sebelum-sesudahnya. Periksa juga apakah jawabannya tertulis langsung di kalimat sebelumnya, atau sebaliknya apakah tidak bisa dijawab tanpa konteks sebelum-sesudah. Saat menyerahkan ke AI, serahkan kalimat asli tanpa diringkas dan perintahkan "buat hanya dari kalimat ini, jangan menambahkan informasi yang tidak tertulis", agar tidak mudah diganti dengan kalimat lain hasil rangkuman.

## Tinjau ulang setelah dipakai

Setelah dipakai beberapa hari, catat apakah kartu bisa dijawab hanya dengan melihat rumpang, atau macet karena konteksnya kurang. Untuk kartu yang terlalu mudah, ubah kata yang disembunyikan atau perpendek kalimatnya; untuk kartu yang terlalu sulit, kurangi satu rumpang atau tambahkan petunjuk. Jika merasa jawabannya lebih dari satu, tulis ulang kalimatnya, bukan menambahkan jawaban alternatif di sisi belakang. Tidak langsung menghafal kalimat buatan AI dan membacanya ulang sekali dengan kata-kata sendiri juga bagian dari tinjauan ulang.

## Ringkasan

- Pisahkan makna ke kartu bolak-balik, dan penggunaan dalam kalimat ke kartu isian
- Rumpang 1–2 tempat per kartu. Jika beberapa disembunyikan dengan nomor sama, pastikan jawabannya tidak saling bisa ditebak
- Pertahankan konteks sebelum-sesudah, dan pastikan jawaban unik termasuk penulisannya
- Kembalikan rumpang lalu cocokkan dengan kalimat asli; perbaiki kalimat dan rumpang berdasarkan kesulitan setelah dipakai

## Referensi

- Anki Manual「Cloze Deletion」: [Halaman](https://docs.ankiweb.net/editing.html) (diperiksa: 2026-12-13)
- SuperMemo「Effective learning: Twenty rules of formulating knowledge」: [Halaman](https://www.supermemo.com/en/blog/twenty-rules-of-formulating-knowledge) (diperiksa: 2026-12-13)

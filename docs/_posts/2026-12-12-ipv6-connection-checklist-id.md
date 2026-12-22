---
layout: post
title: "Daftar periksa untuk memastikan koneksi IPv6"
description: "Saat memakai IPv6 (IPoE) pada jalur optik, periksa setelan router, metode penyedia, pengukuran kecepatan, perbedaan dengan IPv4, dan urutan penelusuran masalah."
category: network
translation_key: ipv6-connection-checklist
lang: id
permalink: /id/2026/12/12/ipv6-connection-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-743.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ipv%206%20connection&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Artikel ini berisi iklan afiliasi (tautan produk).

Mendengar "mendukung IPv6" tidak berarti komunikasi benar-benar berjalan lewat IPv6. Periksa tampilan router dan hasil pengukuran secara terpisah.

## Informasi yang perlu diperiksa

| Item | Tempat melihat |
| --- | --- |
| Metode penyedia yang dikontrak | IPoE (IPv6) atau PPPoE (IPv4) |
| Metode koneksi router | Setelan koneksi internet di halaman admin |
| Perolehan alamat | Apakah alamat IPv6 dan prefiks ditampilkan |
| Hasil pengukuran | Penilaian IPv6 di situs pengukuran kecepatan atau halaman uji |
| Perangkat sasaran | Per perangkat yang digunakan: PC, ponsel pintar, konsol game, dan sebagainya |

## Langkah
1. Lewat panduan penyedia, pastikan jalur Anda mendukung IPoE (IPv6).
2. Buka halaman admin router, dan periksa apakah metode koneksinya IPoE atau PPPoE.
3. Jika perlu, periksa setelan yang ditentukan penyedia (DHCPv6-PD, passthrough IPv6, dan sebagainya).
4. Buka peramban di PC, lalu lihat ada atau tidaknya koneksi di halaman uji IPv6.
5. Ukur lewat LAN kabel terlebih dahulu, lalu ukur juga lewat Wi-Fi.
6. Ubah tanggal, jam, rentang waktu, kabel/nirkabel, dan perangkat, lalu catat hasilnya.

## Perbedaan IPv4 dan IPv6
- IPv6 adalah mekanisme yang dibuat untuk menutupi kekurangan alamat IPv4.
- Apakah didukung atau tidak juga bergantung pada sisi situs atau layanan.
- Meskipun tersambung lewat IPv6, kecepatan belum tentu naik. Pengaruh kepadatan, perangkat, dan Wi-Fi juga besar.
- Dasar keamanan (kata sandi router, pembaruan, enkripsi Wi-Fi) tidak berubah.

## Saat tidak tersambung
- Periksa restart router dan pembaruan firmware.
- Periksa nilai setelan dan perangkat yang disarankan penyedia.
- Periksa apakah telepon optik atau perangkat pihak lain berada di tengah jalur.
- Kembalikan sementara ke IPv4 (PPPoE) untuk memisahkan penyebabnya.
- Jika mengubah setelan, catat nilai aslinya lebih dulu agar bisa dikembalikan.

## Ringkasan

Untuk IPv6, periksa secara terpisah "kontrak", "setelan router", dan "pengukuran perangkat". Jangan menilai kecepatan dari satu hasil; ubah kabel, rentang waktu, dan perangkat, lalu catat.

## Referensi

- NTT East Japan, "FLET'S Hikari NEXT": [Halaman](https://flets.com/flets-hikari/next/) (diperiksa: 2026-12-12)
- NTT East Japan, "Pengukuran kecepatan internet": [Halaman](https://web113.ntt-east.co.jp/selfcheck/internet/speed.html) (diperiksa: 2026-12-12)

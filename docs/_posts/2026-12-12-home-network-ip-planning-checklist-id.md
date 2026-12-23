---
layout: post
title: "Pemeriksaan sebelum merancang alamat IP jaringan rumah"
description: "Sebelum menetapkan alamat IP di jaringan rumah, kami merangkum langkah memeriksa perangkat yang akan ditetapkan, rentang DHCP, cara menghindari duplikasi, cara menyimpan catatan, dampak saat perubahan, dan cara mengembalikan."
category: network
translation_key: home-network-ip-planning-checklist
lang: id
permalink: /id/2026/12/12/home-network-ip-planning-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-793.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Artikel ini berisi iklan afiliasi (tautan produk).

Saat bekerja dari rumah dan jumlah PC, NAS, printer, serta peralatan rumah pintar bertambah, alamat IP dapat berubah setiap kali perangkat di-restart, sehingga folder berbagi atau printer tidak lagi terlihat. Menetapkan alamat memang membuatnya lebih stabil, tetapi jika rentang dan pencatatannya belum ditentukan sejak awal, hal itu justru menjadi penyebab duplikasi atau masalah «tidak bisa terhubung» di kemudian hari. Sebelum mulai, [Pemeriksaan sebelum menyusun diagram jaringan rumah](/sns-affiliate-loop/id/2026/12/12/home-network-diagram-checklist/) membantu mendata perangkat, untuk pintu masuk layar pengaturan sebaiknya baca juga Daftar periksa memeriksa pengaturan awal di layar administrasi router, dan jika Anda akan menetapkan alamat NAS, baca juga [Pemeriksaan sebelum memilih NAS](/sns-affiliate-loop/id/2026/12/12/nas-selection-checklist/), agar hal-hal yang perlu diputuskan menjadi lebih tertata.

Ada dua cara utama menetapkan alamat: menetapkan alamat IP langsung di perangkat, atau memakai reservasi DHCP di router untuk memberikan alamat yang sama pada alamat MAC. Cara kedua menyatukan pengaturan di router dan lebih mudah diperbaiki saat perangkat diganti, sehingga sebaiknya pertimbangkan dahulu apakah reservasi sudah cukup.

## Hal yang diperiksa sebelum memulai

| Item pemeriksaan | Yang perlu dipastikan |
| --- | --- |
| Perangkat yang ditetapkan | Apakah semua perangkat yang merepotkan jika alamatnya berubah, seperti NAS, printer, PC kerja, dan kamera keamanan, sudah didata. Apakah prioritasnya sudah ditentukan |
| Rentang DHCP | Apakah alamat awal dan akhir yang dipakai router untuk penetapan otomatis sudah diperiksa di layar administrasi, dan blok di luar rentang itu sudah disiapkan untuk penetapan tetap |
| Cara menghindari duplikasi | Apakah alamat yang ingin dipakai sudah dipastikan tidak sedang digunakan, lewat daftar perangkat terhubung di layar administrasi, `ping`, atau `arp -a` |
| Cara menyimpan catatan | Apakah nama perangkat, alamat MAC, status tetap atau otomatis, alamat IP, dan tanggal pengaturan sudah dirangkum dalam satu lembar dan dicadangkan |
| Dampak saat perubahan | Apakah perangkat keluarga, televisi, peralatan rumah pintar, VPN kerja, dan hal lain yang merepotkan jika terputus sudah didata |
| Cara mengembalikan | Apakah tangkapan layar sebelum perubahan, kata sandi administrasi, cara mengatur ulang, dan cara menghubungi keluarga sudah disiapkan |

## Pemeriksaan setelah pengaturan

Alamat yang dipakai sebaiknya tidak bertabrakan dengan alamat router itu sendiri. Rentang seperti `192.168.x.x` yang umum dipakai di rumah ditentukan oleh jumlah perangkat dan ada tidaknya repeater antar-ruangan. Nilai awal berbeda-beda antar model, jadi jangan memutuskan berdasarkan dugaan; lihat nilai di layar administrasi.

Rentang DHCP sebaiknya dipisahkan dari blok penetapan tetap; misalnya jika penetapan otomatis memakai `100`–`200`, penetapan tetap memakai `2`–`99`. Jika batas keduanya saling menempel, tabrakan mudah terjadi saat rentang diperluas. Selain itu, perangkat yang tidak menjawab `ping` sekali bukan berarti alamatnya kosong. Perangkat yang mati tidak menjawab, jadi periksa lewat catatan maupun daftar.

Dalam catatan, simpan bukan hanya nama perangkat tetapi juga alamat MAC. Nama perangkat bisa diubah, tetapi alamat MAC pada dasarnya tidak berubah, dan alamat itu juga diperlukan saat mengatur reservasi DHCP. Satu lembar di aplikasi spreadsheet atau catatan sudah cukup, tetapi letakkan di tempat yang sama dengan diagram jaringan dan simpan salinannya di cloud atau tempat lain.

Lakukan perubahan satu lokasi demi satu lokasi pada waktu keluarga tidak sedang bekerja atau menonton. Perubahan alamat sisi LAN router akan sekaligus memutus perangkat tetap dan printer yang bergantung padanya, sehingga perlu sangat berhati-hati. Jika layar pengaturan punya fungsi ekspor, simpan hasilnya; jika tidak, ambil tangkapan layar setiap halaman sebelum perubahan. Tombol atur ulang dapat membuat Anda harus mengulang dari pengaturan koneksi penyedia, jadi pastikan lebih dahulu informasi untuk koneksi ada di tangan.

Setelah perubahan, buka `ipconfig` (Windows) atau layar pengaturan jaringan (macOS) di PC dan pastikan alamatnya sesuai yang dimaksud. Selanjutnya uji internet, printer, folder berbagi NAS, dan VPN kerja secara berurutan, lalu perbarui catatan di akhir.

## Ringkasan

- Tentukan lebih dulu perangkat yang ditetapkan dan rentang DHCP, lalu pisahkan blok penetapan tetap dari penetapan otomatis
- Periksa pemakaian yang ada sebelum memakai suatu alamat, dan simpan nama perangkat, alamat MAC, serta tanggal pengaturan dalam satu catatan
- Lakukan perubahan satu lokasi demi satu lokasi, siapkan cakupan dampak dan cara mengembalikan sebelum mengatur, lalu perbarui catatan setelah selesai

## Referensi

- Badan Urusan Konsumen Jepang, «Undang-Undang tentang Hadiah dan Representasi serta ketentuan terkait»: [Halaman](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (diperiksa: 2026-12-12)
- Kementerian Kesehatan, Tenaga Kerja, dan Kesejahteraan Jepang, «Panduan pelaksanaan kerja jarak jauh yang tepat»: [Halaman](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (diperiksa: 2026-12-12)

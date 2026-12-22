---
layout: post
title: "Daftar periksa sebelum mengatur port forwarding"
description: "Sebelum mengatur port forwarding di router agar perangkat rumah bisa dipakai dari luar, kami merangkum poin yang perlu diperiksa: tujuan, port yang diperlukan, IP tetap, risiko membuka akses, prosedur pengaturan, dan cara mengembalikannya."
category: network
translation_key: port-forwarding-basics-checklist
lang: id
permalink: /id/2026/12/12/port-forwarding-basics-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-748.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Saat ingin memakai NAS rumah, desktop jarak jauh, VPN, atau konsol game dari luar rumah untuk kerja jarak jauh, port forwarding di router dipertimbangkan. Port forwarding adalah pengaturan yang meneruskan komunikasi yang datang dari sisi internet ke port tertentu di satu perangkat yang ditentukan. Pertama, baca [pemeriksaan pengaturan keamanan jaringan rumah](/sns-affiliate-loop/id/2026/12/12/home-network-security-checklist/) dan pemeriksaan pengaturan layar admin router, lalu bandingkan dengan DMZ yang cakupan publikasinya luas untuk memutuskan apakah cara ini membuka hanya cakupan yang diperlukan.

Artikel ini memisahkan hal yang diputuskan sebelum pengaturan dan hal yang dipastikan setelah pengaturan. Nama menu berbeda per model, jadi bacalah sesuai tampilan manual.

## Item yang diperiksa sebelum mengatur

| Item yang diperiksa | Yang perlu dipastikan |
| --- | --- |
| Tujuan | Sudah dituliskan apa yang ingin dipakai dari luar, dan apakah tidak bisa diganti dengan penyimpanan cloud, VPN, atau layanan relay pabrikan |
| Port yang diperlukan | Sudah dicatat protokol (TCP/UDP) dan nomor port di manual, nomor port luar dan dalam, serta alamat IP perangkat yang dipakai |
| IP tetap | Alamat IP sisi LAN perangkat tujuan sudah dipatok dengan reservasi DHCP atau pengaturan manual, dan pemetaan nama perangkat/MAC address sudah dicatat |
| Risiko membuka akses | Dengan asumsi siapa pun bisa mencoba menyambung, apakah kata sandi admin perangkat, firmware, layanan yang tidak perlu, dan pengaturan berbagi sudah diperiksa |
| Prosedur pengaturan | Apakah lokasi layar port forwarding (virtual server) di layar admin, port luar dan dalam, serta cara menentukan protokol sudah dipahami |
| Cara mengembalikan | Apakah pengaturan sebelum perubahan sudah diekspor dan disimpan, dan prosedur menonaktifkan atau menghapus aturan baru sudah disiapkan |

Untuk tujuan, tuliskan apa yang ingin dipakai dari luar, dan periksa apakah tidak bisa diganti dengan penyimpanan cloud, VPN, atau layanan relay pabrikan. Jika dibuka secara kabur, port yang tidak dipakai akan tersisa.

Untuk port yang diperlukan, catat protokol (TCP/UDP) dan nomor di manual. Nomor luar dan dalam bisa berbeda, jadi periksa keduanya.

IP tetap diperlukan karena jika IP tujuan berubah, komunikasi bisa sampai ke perangkat lain atau penerusan berhenti. Patok dengan reservasi DHCP atau pengaturan manual, dan catat pemetaan nama perangkat/MAC address.

Risiko membuka akses muncul sejak dibuka. Karena siapa pun bisa mencoba menyambung, perkuat kata sandi admin, perbarui firmware, dan hentikan layanan atau pengaturan berbagi yang tidak perlu. Jika UPnP aktif, aplikasi bisa membuka port otomatis, jadi tinjau juga pengaturan sehari-hari.

Untuk prosedur pengaturan, cari item seperti "port forwarding" atau "virtual server" di layar admin. Umumnya ditentukan port luar, IP dalam, port dalam, dan protokol; banyak model tidak bisa menetapkan port luar yang sama ke beberapa perangkat, jadi periksa duplikasi.

Untuk cara mengembalikan, ekspor pengaturan sebelum perubahan, dan catat aturan yang ditambahkan per layar. Jika tidak dipakai lagi, nonaktifkan atau hapus untuk kembali semula.

## Pemeriksaan setelah pengaturan

1. Tinjau port luar, IP dalam, port dalam, dan protokol aturan.
2. Coba apakah layanan tujuan bisa dihubungi dari luar rumah (misalnya lewat jaringan seluler).
3. Jika tidak bisa tersambung, periksa berurutan: firewall perangkat, layanan yang berjalan, dan IP yang dipatok.
4. Lihat apakah ada akses tak terduga di layar admin dan log perangkat.
5. Setelah selesai, nonaktifkan, dan pastikan tidak bisa tersambung dari luar.

Jika tiba-tiba tidak bisa tersambung, masuk ke layar admin lewat kabel dan kembalikan ke pengaturan sebelumnya. Jika perubahan dilakukan satu per satu, penyebab lebih mudah dipilah.

Sebagai artikel terkait, Anda juga bisa memeriksa daftar periksa sebelum mengatur port triggering dan [daftar periksa sebelum memakai tethering smartphone](/sns-affiliate-loop/id/2026/12/12/mobile-tethering-checklist/).

## Ringkasan

- Tuliskan tujuan dan port yang diperlukan, dan pertimbangkan lebih dulu apakah bisa diganti cloud atau VPN
- Patok IP tujuan, rapikan kata sandi dan pembaruan, lalu buka hanya port seminimal mungkin
- Catat pengaturan, nonaktifkan setelah selesai, dan pastikan sampai tidak bisa tersambung dari luar

## Referensi

- Badan Urusan Konsumen Jepang, «Undang-Undang tentang Hadiah dan Representasi serta ketentuan terkait»: [Halaman](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (diperiksa: 2026-12-12)
- Kementerian Kesehatan, Tenaga Kerja, dan Kesejahteraan Jepang, «Panduan pelaksanaan kerja jarak jauh yang tepat»: [Halaman](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (diperiksa: 2026-12-12)

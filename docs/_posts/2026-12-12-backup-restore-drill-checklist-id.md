---
layout: post
title: "Daftar periksa latihan pemulihan cadangan"
description: "Untuk melindungi data PC dan cloud, periksa sasaran cadangan, tempat penyimpanan, frekuensi, generasi, uji pemulihan, kunci, catatan, dan perbaikan saat gagal."
category: device
translation_key: backup-restore-drill-checklist
lang: id
permalink: /id/2026/12/12/backup-restore-drill-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-452.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B08N4TY6RV/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Ada pengaturan cadangan dan bisa kembali ke data yang diperlukan adalah dua hal yang berbeda. Dalam latihan pemulihan, pulihkan ke tempat lain tanpa merusak data saat ini, buka filenya, lalu periksa isi dan izinnya. Artikel ini berisi iklan afiliasi (tautan produk).

## Sasaran dan target

| Item | Yang perlu diperiksa |
| --- | --- |
| Data penting | Lokasi pekerjaan, tagihan, kontrak, kualifikasi, keuangan rumah tangga, foto, materi klien, proyek yang sedang berjalan, informasi pemulihan kata sandi |
| Data yang dikecualikan | Nyatakan dengan jelas apa yang tidak dicadangkan, yang disimpan di sistem lain, dan yang tidak bisa diambil |
| Periode yang akan hilang | Sampai titik kapan pemulihan diperlukan. Segera setelah perubahan, sehari lalu, seminggu lalu, atau versi final |
| Waktu henti yang diperbolehkan | Waktu yang bisa ditoleransi sampai data kembali dan pekerjaan dilanjutkan. Pisahkan angka antara hasil nyata yang sudah diperiksa dan tuntutan |
| Frekuensi penyimpanan | Otomatis atau manual, harian atau mingguan, saat perubahan, sebelum pengiriman, dan sebagainya. Baik versi terbaru maupun generasi lama |
| Masa retensi | Berapa generasi, berapa hari, berapa bulan disimpan. Periode sampai menyadari penghapusan yang keliru atau cadangan yang rusak |
| Tempat penyimpanan | Di dalam PC, eksternal, NAS, cloud, layanan lain. Apakah tidak hilang bersamaan karena satu gangguan |

Dalam «aturan 321» untuk data penting yang diperkenalkan IPA, kita memastikan memiliki tiga salinan data, mencadangkan ke dua jenis media yang berbeda, dan menyimpan salah satunya di luar lokasi. Ini dibaca sebagai satu data operasional ditambah dua cadangan. Sesuaikan dengan kebutuhan organisasi dan risiko yang bisa diterima.

## Pemeriksaan status cadangan

1. Periksa waktu keberhasilan terakhir, log kegagalan, folder sasaran, aplikasi sasaran, pengaturan pengecualian, kapasitas, dan status eksekusi otomatis.
2. Bedakan apakah cadangan «sudah dijalankan» atau «bisa dipulihkan». Jangan berhenti hanya karena lognya sukses.
3. Periksa apakah versi terbaru dan generasi yang sedikit lebih lama sama-sama bisa dibaca. Lihat apakah bisa menangani penghapusan yang keliru atau kerusakan file.
4. Jika terenkripsi, periksa tempat penyimpanan dan cara memperoleh kunci pemulihan, kata sandi, dan kode pemulihan. Hindari keadaan kunci hanya diletakkan di media yang sama-sama hilang.
5. Periksa pengaturan berbagi, autentikasi, kapasitas, penyelesaian sinkronisasi, penyimpanan offline, dan pelepasan berkala untuk cloud, NAS, dan eksternal.
6. Periksa apakah penanganan informasi pribadi, informasi pekerjaan, kontrak, masa retensi, dan pembuangan aman sesuai dengan peraturan organisasi.

## Prosedur latihan pemulihan

1. Pilih file penting untuk latihan. Jika memungkinkan, sertakan file yang baru diubah, format yang rumit, file besar, dan file yang memerlukan izin.
2. Tanpa memindahkan aslinya sebelum latihan, jadikan tujuan pemulihan folder kosong lain, drive lain, PC lain, atau akun lain. Jangan menimpa aslinya.
3. Pulihkan file dari cadangan, lalu buka file yang dipulihkan. Periksa apakah pengeditan, penyimpanan, menjalankan aplikasi yang diperlukan, tautan, lampiran, dan izin bisa digunakan.
4. Bandingkan apakah isi, tanggal pembaruan, ukuran, lampiran, gambar, tabel, komentar, dan versi yang diperlukan dari file yang dipilih tidak ada yang hilang. Jika memungkinkan, gunakan checksum atau alat pembanding. Laporkan hanya cakupan yang isinya sudah dibandingkan.
5. Catat ke titik kapan pemulihan dilakukan. Jika bukan versi terbaru, periksa cakupan perubahan yang hilang.
6. Catat sasaran yang gagal, kesalahan, dugaan penyebab, tindakan, dan tanggal latihan berikutnya. Jika tidak bisa diperiksa, jangan jadikan PASS.
7. Hapus data pemulihan dan data uji yang dibuat selama latihan secara aman dengan cara organisasi, tanpa mencampurnya dengan aslinya.

## Kondisi yang menghindarkan kegagalan

- Cadangan ada, tetapi belum pernah dibuka atau diperiksa isinya.
- Cadangan dan aslinya berada di disk yang sama, akun yang sama, dan cakupan ransomware yang sama.
- Hanya versi terbaru yang dipulihkan, tanpa generasi lama untuk penghapusan yang keliru atau file yang rusak.
- Kata sandi utama pengelola kata sandi, autentikasi, dan informasi pemulihan terlewat dari sasaran cadangan.
- Mencampuradukkan «tong sampah» atau penghapusan sinkronisasi di cloud dengan cadangan yang tidak berubah, layanan lain, atau di luar lokasi.
- Menimpa produksi saat latihan, atau mencampur data latihan ke produksi.
- Prosedur pemulihan hanya ada di ingatan orang tertentu.

## Ringkasan

Daripada keberadaan cadangan, yang perlu ditinggalkan adalah bukti bahwa data yang diperlukan bisa dikembalikan ke titik yang ditentukan, ke tempat yang ditentukan, dengan prosedur yang sudah diverifikasi. Catat hasil latihan dan hal yang akan diperbaiki berikutnya, lalu ulangi secara berkala.

## Referensi

- Badan Independen Administratif Lembaga Promosi Teknologi Informasi «Langkah keamanan informasi sehari-hari» cadangan berkala dan aturan 321: [Halaman](https://www.ipa.go.jp/security/anshin/measures/everyday.html) (diperiksa: 2026-12-12)
- Pusat Koordinasi JPCERT «FAQ yang perlu dibaca setelah terkena serangan ransomware intrusif» pemulihan dari kerusakan: [Halaman](https://www.jpcert.or.jp/magazine/security/ransom-faq.html) (diperiksa: 2026-12-12)

---
layout: post
title: "Langkah memeriksa pengaturan DNS saat situs tidak terbuka atau lambat"
description: "Situs tertentu tidak terbuka, tidak tersambung setelah mengganti Wi-Fi, atau hanya tampilan pertama yang lambat. Saat itu terjadi, curigai DNS: catat nilai saat ini, bandingkan dengan nslookup, hapus cache, lalu coba ubah DNS sementara dan kembalikan."
category: network
translation_key: dns-settings-checklist
lang: id
permalink: /id/2026/12/12/dns-settings-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-926.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Artikel ini berisi iklan afiliasi (tautan produk).

Saat situs web tidak terbuka atau lambat, langsung mengubah DNS bukan langkah yang bijak. DNS adalah mekanisme yang mengubah nama domain menjadi alamat IP. Tentukan dulu apakah penyebabnya DNS, jalur internet, atau situsnya.

## Gejala yang membuat DNS patut dicurigai

- Hanya satu situs yang tidak terbuka: kemungkinan gangguan di situs itu atau cache. Jika situs lain terbuka, curigai sisi situs.
- Semua tidak terbuka: DNS perangkat, router, atau jalur internet.
- Hanya tepat setelah mengganti Wi-Fi: pengaturan DNS per jaringan atau pengaruh VPN.
- Hanya tampilan pertama yang lambat: kemungkinan resolusi nama atau cache.
- Isinya berat: curigai juga jalur internet atau server. Cara mengukurnya ada di [daftar periksa sebelum tes kecepatan jaringan rumah](/sns-affiliate-loop/id/2026/12/12/home-network-speed-test-checklist/).

## Memeriksa pengaturan DNS saat ini

Di Windows, jalankan `ipconfig /all` di Command Prompt dan lihat "Server DNS". Anda juga bisa memeriksanya di aplikasi Pengaturan > "Jaringan & internet" > adaptor > "Penetapan server DNS", atau mendaftarnya dengan `Get-DnsClientServerAddress` di PowerShell.

Di macOS: "Pengaturan Sistem" > "Jaringan" > layanan > "Detail" > "DNS".

Catat nilainya bersama tangkapan layar. Pengaturan manual, VPN, atau "DNS aman" di browser yang masih aktif bisa menimpanya.

## Router atau OS, mana yang diprioritaskan

DNS yang ditetapkan manual di perangkat biasanya diprioritaskan di atas DNS yang dibagikan router. Pengaturan router memengaruhi semua perangkat, dan VPN atau DoH (DNS over HTTPS) di browser kadang menimpanya lagi. Ubah satu tempat setiap kali dan catat hasilnya. Untuk sisi router, lihat juga daftar periksa sebelum mengubah pengaturan DNS router.

## Membandingkan dengan nslookup

`nslookup example.com` menanyakan DNS saat ini, dan `nslookup example.com 8.8.8.8` membandingkannya dengan DNS lain.

- Keduanya sama: DNS belum tentu penyebabnya.
- Hanya yang sekarang gagal: masalah pada DNS saat ini atau jalurnya.
- Keduanya gagal: kemungkinan domain atau jalur internet.
- Selalu lambat: resolusi nama yang lambat.

Simpan juga pesan galat (timed out, Nonexistent domain, dan sebagainya).

## Mengubah sementara ke DNS publik

Untuk memisahkan masalah, ada cara mencoba 8.8.8.8 atau 1.1.1.1. Catat nilai asli dan coba di satu perangkat saja. Jika situs terbuka, kemungkinan besar penyebabnya DNS, tetapi sebelum terus memakainya, periksa kebijakan privasi penyedia serta dampaknya pada sistem perusahaan, email, dan VPN, lalu kembalikan setelah selesai.

## Menghapus cache DNS

Di Windows, hapus dengan `ipconfig /flushdns` dan periksa dengan `ipconfig /displaydns`. Di macOS, sambungkan ulang jaringan setelah mengubah pengaturan atau mulai ulang, lalu periksa.

## Yang perlu diperiksa sebelum mengubah

- Apa yang ingin Anda perbaiki
- Nilai sebelum diubah dan cara mengembalikannya
- Cakupan perangkat yang terdampak
- Pengaturan yang disarankan penyedia
- Dampak pada sistem perusahaan, email, dan VPN

Jika diubah hanya karena "sepertinya akan lebih cepat" tanpa tujuan, penyebab masalah justru sulit dilacak.

## Catatan keamanan

DoH mengenkripsi kueri melalui HTTPS dan mencegah penyadapan. Namun, jika browser memakai DoH-nya sendiri, pengaturan DNS OS tampak tidak berfungsi. DNS publik menerima nama yang Anda tanyakan, jadi baca penjelasan penyedia tentang penanganan catatan. Sebaiknya juga tidak sembarangan memasang alat "percepat DNS".

## Mungkin gangguan di situs atau penyedia

Jika hanya satu situs, lihat informasi gangguan situs tersebut dan coba dengan jalur lain seperti tethering. Jika semua tidak terbuka, lihat informasi gangguan penyedia dan mulai ulang router sekali saja. Daripada mengulang reset, catat hasil pemisahan masalah lalu hubungi mereka.

## Ringkasan

- Pisahkan apakah penyebabnya DNS dari gejalanya
- Catat nilai saat ini sebelum mengubah
- Bandingkan dengan DNS lain lewat nslookup
- Kembalikan perubahan sementara
- Waspadai penimpaan oleh DoH atau VPN

## Referensi

- JPNIC "Apa itu DNS": [Halaman](https://www.nic.ad.jp/ja/basics/beginners/dns.html) (diperiksa: 2026-12-12)
- Apple "Mengubah pengaturan \"DNS\" di Mac": [Halaman](https://support.apple.com/ja-jp/guide/mac-help/mh14127/mac) (diperiksa: 2026-12-12)
- Microsoft "ipconfig": [Halaman](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/ipconfig) (diperiksa: 2026-12-12)
- Microsoft "nslookup": [Halaman](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/nslookup) (diperiksa: 2026-12-12)
- Microsoft "Get-DnsClientServerAddress": [Halaman](https://learn.microsoft.com/ja-jp/powershell/module/dnsclient/get-dnsclientserveraddress) (diperiksa: 2026-12-12)
- Microsoft "Melindungi klien DNS melalui HTTPS (DoH) di Windows Server 2022": [Halaman](https://learn.microsoft.com/ja-jp/windows-server/networking/dns/doh-client-support) (diperiksa: 2026-12-12)

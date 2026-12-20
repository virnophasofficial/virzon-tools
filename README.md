# VIRZON TOOLS

**Smart Tools. All-in-One.**

- **Produk:** VIRZON TOOLS
- **Versi:** 0.5.2
- **Founder / Developer:** Malgath Cargeiros
- **Framework:** Python + Flet 1.1.3
- **Target:** Android
- **Website:** https://virnophas.netlify.app/
- **Identitas visual:** Dark Navy Premium

VIRZON TOOLS adalah toolkit utilitas Android dengan pemrosesan teks dan developer tools yang berjalan secara lokal di perangkat.

## Fitur aktif

### Dashboard dan navigasi
- Home dengan akses cepat ke VIRZON TEXT STUDIO.
- Pencarian tools berdasarkan nama dan deskripsi.
- Kategori tools, daftar seluruh utilitas, Favorites, History, dan Settings.
- Kartu kategori ditampilkan vertikal agar lebih stabil pada layar Android sempit.
- Favorites dan History masih bersifat sesi aplikasi; belum disimpan permanen.

### Text Tools
1. **VIRZON TEXT STUDIO** — format otomatis seluruh teks dan format manual pada frasa tertentu atau rentang indeks. Mendukung Normal, Bold, Italic, Bold Italic, Monospace, dan Strikethrough. Menghasilkan Unicode styled text dan markup WhatsApp/Telegram.
2. **Text Analyzer** — jumlah karakter, karakter tanpa spasi, kata, baris, dan paragraf.
3. **Word Counter** — hitung kata dan karakter.
4. **Text Cleaner** — rapikan spasi dan baris kosong.
5. **Case Converter** — UPPERCASE, lowercase, Title Case, Sentence case, dan inversi.
6. **Text Comparator** — perbandingan teks berbasis baris.
7. **Duplicate Line Remover** — hapus baris berulang dengan opsi sensitivitas huruf.
8. **Line Sorter** — urutkan baris A–Z atau Z–A, opsional menghapus duplikat.
9. **Text Reverser** — balik seluruh teks atau setiap baris.
10. **Link & Email Extractor** — ekstrak URL dan email dari teks.
11. **Slug Generator** — buat slug ramah URL dari judul/teks.

### Developer Tools
1. **Hash Generator** — MD5, SHA-1, SHA-256, SHA-512.
2. **Hash Verification** — bandingkan hash hasil dengan hash pembanding.
3. **Base64 Encoder / Decoder** — konversi teks dan Base64 dengan validasi decode.
4. **JSON Formatter** — format, compact, dan validasi JSON.
5. **UUID Generator** — UUID versi 4, hingga 20 sekaligus.
6. **URL Encoder / Decoder** — encode/decode karakter URL.
7. **HTML Encoder / Decoder** — encode/decode entitas HTML.
8. **Regex Tester** — uji pola regex dan tampilkan hasil beserta indeks.
9. **Timestamp Converter** — konversi Unix timestamp detik/milidetik dan tanggal ISO 8601 UTC.
10. **Color Converter** — konversi HEX dan RGB.

### Modul yang belum aktif
File Tools, Device Tools, Security Tools, dan Project Tools belum diklaim sebagai fitur aktif. Modul tersebut akan ditambahkan setelah implementasi dan pengujian selesai.

## VIRZON TEXT STUDIO — cara kerja format manual

- **Format otomatis:** pilih gaya dan terapkan ke seluruh teks.
- **Format manual berdasarkan frasa:** isi kata/kalimat yang ingin diformat, pilih gaya, lalu tekan tombol format. Pencarian saat ini menerapkan format pada kemunculan pertama frasa yang cocok.
- **Format manual berdasarkan indeks:** isi indeks mulai dan akhir (indeks akhir tidak termasuk) untuk kontrol presisi.
- **Format campuran:** terapkan gaya ke beberapa bagian teks secara terpisah. Untuk satu bagian yang sekaligus tebal dan miring, pilih **Bold Italic**.
- **Reset:** hapus seluruh format dan kembali ke teks normal.

Contoh penggunaan: judul pengumuman dapat dibuat Bold, label “Masa Libur” Bold, tanggal tertentu Bold Italic, dan paragraf isi tetap Normal.

### Perbedaan output
- **Unicode styled text** mengubah huruf menjadi karakter Unicode bergaya. Hasilnya terlihat langsung saat ditempel, tetapi dukungan glyph bergantung font/perangkat dan sebagian karakter (termasuk emoji) tidak memiliki varian gaya.
- **Markup WhatsApp/Telegram** menggunakan penanda seperti `*bold*`, `_italic_`, `~strikethrough~`, dan `` `monospace` ``. Hasil tampil terformat setelah diproses oleh aplikasi tujuan yang mendukung sintaks tersebut.
- Markup dan Unicode bukan rich-text universal; selalu periksa preview dan hasil setelah ditempel.

## Changelog

### v0.5.2 — 20 Desember 2026
- Memperbaiki susunan kategori pada halaman Tools agar menggunakan kartu vertikal full-width yang lebih sesuai untuk layar Android sempit.
- Menambahkan akses cepat VIRZON TEXT STUDIO di Home.
- Menambahkan empat Text Tools: Line Sorter, Text Reverser, Link & Email Extractor, dan Slug Generator.
- Menambahkan empat Developer Tools: HTML Encoder/Decoder, Regex Tester, Timestamp Converter, dan Color Converter.
- Menambahkan pemformatan manual berdasarkan frasa yang dicari, selain kontrol indeks karakter.
- Memperbarui daftar fitur, petunjuk penggunaan, dan dokumentasi versi.

### v0.5.1 — 20 Desember 2026
- Memperkenalkan VIRZON TEXT STUDIO dengan format otomatis dan manual berbasis rentang indeks.
- Mendukung Bold, Italic, Bold Italic, Monospace, dan Strikethrough.
- Menyediakan output Unicode dan markup WhatsApp/Telegram.
- Menyelaraskan metadata proyek dan README ke v0.5.1.

### v0.5.0
- Rancangan dan pengembangan awal VIRZON TEXT STUDIO.

### v0.4.2
- Dashboard, kategori, Favorites, History, pencarian, dan Settings.
- Enam Text Tools dan enam Developer Tools pada basis awal.

### v0.4.0
- Ekspansi Text Tools dan Developer Tools.

### v0.3.x
- Fondasi aplikasi dan integrasi identitas visual Virzon.

## Build APK melalui GitHub Actions

1. Unggah isi proyek ke repository GitHub.
2. Buka tab **Actions**.
3. Jalankan workflow **Build Virzon Tools APK** atau tunggu workflow berjalan setelah push ke branch `main`.
4. Setelah workflow sukses, unduh artifact APK dari hasil workflow.

Build menggunakan Flet 1.1.3 dan GitHub Actions. Workflow memakai Flet Build Action untuk menyiapkan toolchain build.

## Catatan kualitas dan batasan

- Pemeriksaan sintaks Python dapat dilakukan sebelum build, tetapi bukan pengganti pengujian APK pada perangkat Android.
- Favorites dan History belum persisten setelah aplikasi ditutup.
- Pemrosesan teks dilakukan secara lokal. Aplikasi tidak mempublikasikan konten ke akun media sosial.
- Fitur file/device/security/project belum aktif dan tidak boleh dianggap tersedia sampai implementasi dan pengujian selesai.
- Sebelum rilis stabil, lakukan build APK dan uji seluruh tombol, navigasi, input, output, serta clipboard pada perangkat Android.

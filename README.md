# VIRZON TOOLS

**Smart Tools. All-in-One.**

- **Product:** VIRZON TOOLS
- **Version:** 0.5.1
- **Founder / Developer:** Malgath Cargeiros
- **Framework:** Python + Flet 1.1.3
- **Official website:** https://virnophas.netlify.app/
- **Visual identity:** Dark Navy Premium

VIRZON TOOLS is an Android utility toolkit. Text processing and developer utilities run locally on the device.

## Fitur tersedia

### Dashboard dan navigasi
- Dashboard kategori tools
- Pencarian tools
- Favorites (selama sesi aplikasi)
- History (selama sesi aplikasi)
- Settings dan informasi versi

### Text Tools
- **VIRZON TEXT STUDIO:** format otomatis untuk seluruh teks dan format manual pada rentang teks tertentu; mendukung Bold, Italic, Bold Italic, Monospace, dan Strikethrough. Menampilkan keluaran Unicode dan markup WhatsApp/Telegram.
- Text Analyzer
- Word Counter
- Text Cleaner
- Case Converter
- Text Comparator
- Duplicate Line Remover

### Developer Tools
- Hash Generator (MD5, SHA-1, SHA-256, SHA-512)
- Hash Verification
- Base64 Encoder / Decoder
- JSON Formatter
- UUID Generator
- URL Encoder / Decoder

## Changelog

### v0.5.1 — 20 Desember 2026
- Menambahkan VIRZON TEXT STUDIO ke daftar tools dan navigasi kategori.
- Menyediakan format otomatis untuk seluruh teks.
- Menyediakan format manual berdasarkan indeks awal dan akhir agar beberapa bagian teks dapat memakai gaya berbeda dalam satu hasil.
- Mendukung Bold, Italic, Bold Italic, Monospace, Strikethrough, serta reset format.
- Menampilkan dua keluaran: Unicode styled text dan markup WhatsApp/Telegram.
- Menyelaraskan versi aplikasi, metadata proyek, dan dokumentasi ke v0.5.1.
- Menyederhanakan workflow Android dengan menghapus setup Flutter manual; Flet Build Action menangani toolchain build.
- Mempertahankan 12 utilitas Text dan Developer yang sudah ada.

### v0.5.0 — dokumentasi fitur sebelumnya
- Rancangan VIRZON TEXT STUDIO untuk kebutuhan teks sosial media.
- Daftar format Unicode dan markup, template konten, serta pemisah thread pernah direncanakan/didokumentasikan pada paket sebelumnya. Implementasi pada v0.5.1 dipusatkan pada editor dan format otomatis/manual yang tersedia di aplikasi.

### v0.4.2 — Dashboard dan kategori
- Dashboard dengan kategori tools.
- Favorites, History, pencarian, dan Settings.
- Enam Text Tools dan enam Developer Tools.

### v0.4.0 — Text Tools dan Developer Tools
- Penambahan utilitas pengolahan teks dan utilitas developer.

### v0.3.x — Fondasi dan branding
- Fondasi aplikasi Android VIRZON TOOLS.
- Integrasi identitas visual dan tema Dark Navy Premium.

> Catatan: changelog versi lama dirangkum dari catatan pengembangan yang tersedia. Detail perubahan minor dari setiap commit lama tidak seluruhnya tercatat di paket sumber ini.

## Cara menggunakan VIRZON TEXT STUDIO

1. Buka **Tools → Text Tools → VIRZON TEXT STUDIO**.
2. Masukkan atau tempel teks.
3. Untuk format otomatis, pilih gaya lalu tekan **Terapkan ke seluruh teks**.
4. Untuk format manual, isi indeks mulai dan indeks akhir (indeks akhir tidak termasuk), pilih gaya, lalu tekan **Terapkan ke bagian terpilih**.
5. Lihat hasil Unicode dan markup.

Indeks dimulai dari 0. Contoh: teks `Halo Virzon Tools`, indeks `5` sampai `11` memilih `Virzon`.

## Catatan format

- **Unicode styled text** memakai karakter Unicode Mathematical Alphanumeric Symbols atau tanda gabungan. Tampilan dapat berbeda antarfont/perangkat; sebagian karakter, angka, dan simbol mungkin tidak memiliki varian khusus.
- **Markup** seperti `*bold*`, `_italic_`, `~strikethrough~`, dan `` `monospace` `` adalah teks bertanda. Aplikasi tujuan harus mendukung sintaks terkait agar format dirender.
- Penggunaan format manual berbasis indeks, bukan seleksi sentuh langsung pada editor.
- Fitur ini tidak mengirim atau mempublikasikan konten ke akun media sosial.
- Favorites dan History saat ini tersimpan selama sesi aplikasi dan akan kosong setelah aplikasi ditutup.

## Build Android APK melalui GitHub Actions

1. Unggah isi proyek ke repository GitHub.
2. Buka tab **Actions**.
3. Pilih workflow **Build Virzon Tools APK**.
4. Tekan **Run workflow** atau lakukan push ke branch `main`.
5. Setelah workflow berhasil, unduh APK dari bagian **Artifacts**.

## Persyaratan teknis

- Python 3.14
- Flet 1.1.3
- Android build dijalankan melalui `flet-dev/flet-build-action@v1`.

## Batasan dan rencana

Kategori File Tools, Device Tools, Security Tools, dan Project Tools masih berupa halaman informasi/placeholder pada versi ini. Kategori tersebut tidak dihitung sebagai fitur aktif. Fitur berikutnya akan ditambahkan tanpa menghapus tools yang sudah tersedia.

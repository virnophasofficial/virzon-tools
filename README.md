# VIRZON TOOLS

**Smart Tools. All-in-One.**

- Product: Virzon Tools
- Version: 0.4.0
- Founder / Developer: Malgath Cargeiros
- Framework: Python + Flet 1.1.3
- Official website: https://virnophas.netlify.app/

# VIRZON TOOLS v0.5.0

**Smart Tools. All-in-One.**

## Update v0.5.0 — VIRZON TEXT STUDIO
- Advanced social text editor.
- Unicode Bold, Italic, Bold Italic, Monospace, Small Caps, dan Strikethrough.
- Markup untuk WhatsApp/Telegram dan Telegram Markdown.
- Template caption untuk Instagram, Facebook, TikTok, X, WhatsApp, dan Telegram.
- Template Story, Announcement, dan Promotional Post.
- Thread splitter dengan batas karakter yang dapat dipilih.
- Preview hasil, salin hasil, dan simpan draft selama sesi aplikasi.
- Tetap mempertahankan 12 tools Text dan Developer sebelumnya.
- Semua pemrosesan teks berlangsung lokal di perangkat.

## Upload ke GitHub
1. Ekstrak ZIP.
2. Ganti `src/main.py`.
3. Ganti `pyproject.toml`.
4. Ganti `README.md` bila diperlukan.
5. Pertahankan folder `src/assets` yang sudah ada, terutama `virzon-symbol.png`.
6. Jangan mengganti `.github/workflows/build-apk.yml` jika workflow sebelumnya sudah berhasil.
7. Commit perubahan dan jalankan GitHub Actions.

## Catatan teknis
- Draft disimpan di memori selama aplikasi berjalan; belum permanen setelah aplikasi ditutup.
- Unicode styled text memakai karakter Unicode Mathematical Alphanumeric Symbols. Tidak semua karakter/emoji memiliki varian dan tampilan dapat berbeda antarfont/perangkat.
- Markup WhatsApp/Telegram adalah teks bertanda (misalnya `*bold*`), bukan rich text editor yang otomatis merender format di aplikasi tujuan.
- Thread splitter menghitung karakter Python dari teks dan mempertahankan token panjang (misalnya URL) agar tidak dipotong di tengah. Batas karakter X dapat berubah sewaktu-waktu; sesuaikan batas sebelum publikasi.
- Fitur copy menggunakan clipboard Flet.
- Fitur ini tidak mengirim atau mempublikasikan konten ke akun sosial media.

## Versi
`0.5.0`

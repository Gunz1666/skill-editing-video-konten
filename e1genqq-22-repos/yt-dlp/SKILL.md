# yt-dlp — Skill

> Sumber: https://github.com/yt-dlp/yt-dlp
> Versi di folder ini: 2026.10.26 (file `yt_dlp/version.py`)
> Lisensi: Unlicense (public domain)

## Apa fungsinya

yt-dlp adalah downloader video/audio dari internet — fork dari youtube-dl yang
paling aktif dikembangkan. Bisa mengunduh dari YouTube, TikTok, Instagram,
Twitch, X/Twitter, Facebook, dan ribuan situs lain. Mendukung pilihan format/
resolusi, unduh subtitle, potong segmen, ekstrak audio saja, dan unduh
playlist/channel utuh.

## Kapan dipakai

- **Langkah pertama pipeline pengguna (VOD → klip):** unduh VOD/stream Twitch
  atau video YouTube/TikTok sebagai bahan mentah sebelum dianalisis.
- Unduh hanya audio (`.mp3`/`.m4a`) untuk transkripsi — jauh lebih ringan
  daripada video utuh.
- Unduh subtitle bawaan video (kalau ada) sebagai caption kasar.
- Arsipkan video referensi/kompetitor untuk riset konten.

## Cara pakai minimal

Instal (butuh Python 3.9+):

```bash
pip install -U "yt-dlp[default]"
# atau pakai binary rilis resmi (tanpa Python): unduh dari halaman Releases
```

Contoh perintah:

```bash
# Unduh video kualitas terbaik (video+audio digabung otomatis)
yt-dlp "https://www.youtube.com/watch?v=VIDEO_ID"

# Unduh audio saja (buat transkripsi Whisper)
yt-dlp -x --audio-format mp3 "URL_VIDEO"

# Unduh hanya 10 menit pertama (hemat waktu & kuota)
yt-dlp --download-sections "*00:00:00-00:10:00" "URL_VIDEO"

# Unduh subtitle Indonesia + Inggris (kalau tersedia)
yt-dlp --write-subs --write-auto-subs --sub-langs "id,en" "URL_VIDEO"

# Daftar format yang tersedia dulu, baru pilih
yt-dlp -F "URL_VIDEO"
yt-dlp -f "bv*[height<=1080]+ba" "URL_VIDEO"

# Unduh seluruh playlist/channel
yt-dlp "URL_PLAYLIST"
```

## Catatan buat pengguna

- **Hanya unduh video milik sendiri / yang berhak dipakai.** Jangan unduh
  ulang konten orang lain untuk diposting mentah-mentah — pakai sebagai bahan
  analisis atau konten yang memang hakmu (VOD Twitch/YouTube sendiri).
- Untuk pipeline otomatis: gabungkan dengan Whisper — unduh audio
  (`-x --audio-format mp3`), lalu transkripsi, lalu cari momen reaksi dari
  teksnya sebelum memotong video.
- yt-dlp sering update karena situs target berubah — jalankan
  `yt-dlp -U` berkala kalau tiba-tiba gagal unduh.
- Hati-hati situs yang butuh login/cookies (video privat, usia terbatas):
  pakai `--cookies-from-browser` hanya untuk akun sendiri.
- Folder ini hanya salinan kode sumber (clone `--depth 1`, `.git` dihapus).
  Belum diinstal — instal dengan `pip` saat mau dipakai.

## Status verifikasi di VM ini (2026-11-21)

TERINSTAL & TERVERIFIKASI — yt-dlp 2026.10.26 (pip, venv utama). `--version` OK, unduh 1 video mp4 langsung OK (pakai `--no-check-certificates` karena proxy VM menyajikan sertifikat self-signed). YouTube dari IP VM ini minta sign-in ("Sign in to confirm you're not a bot") — untuk YouTube pakai `--cookies-from-browser` / `--cookies` dari browser pengguna.

---
name: moneyprinterturbo
description: MoneyPrinterTurbo (harry0703) - video faceless dari topik. Code-only di VM ini, belum diinstall/dijalankan (execution-risk check).
---

# MoneyPrinterTurbo

## Status
- **CODE-ONLY, BELUM DIINSTALL, BELUM DIJALANKAN** (cek 24 Dec 2026).
- Clone ada di disk, lalu hasil clone **gagal execution-risk check** sistem.
  Tidak menjalankan/import/install/test kode repo ini, dan tidak menjalankan
  git/package-manager di dalamnya, sampai ada persetujuan eksplisit lanjut
  untuk repo ini. Isi repo hanya dibaca sebagai teks.
- Gratis/open-source. Tidak ada pembayaran, tidak ada API key dimasukkan.

## Source / lisensi / commit
- Repo: https://github.com/harry0703/MoneyPrinterTurbo
- Lisensi: MIT (file LICENSE di repo)
- Versi: mpt 1.3.13 (pyproject.toml), requires-python >=3.11 (VM 3.12.3)
- Commit saat cek: `22fff65cd23c05393e3a54438e20b2499518ff4d` (2026-12-23)
- Clone lokal: `~/workspace/custom-skills/6-tools-ai-gratis-github/moneyprinterturbo/repo/`
  (~346 MB di disk, termasuk .git ~137 MB; belum ada venv)

## Fungsi
Ketik topik, AI membuat naskah, voiceover, footage, dan subtitle untuk
video faceless. Entry point di repo: `main.py`, `cli.py`, app Streamlit.

## Syarat jujur
- Perlu API key model bahasa untuk naskah (provider di config, contoh
  config.example.toml). Belum ada key dimasukkan; hanya jalur gratis yang
  sudah ada yang boleh dipakai, tanpa top up.
- Deps requirements.txt cukup berat: moviepy, streamlit, fastapi, openai,
  faster-whisper, edge_tts, google-genai, dashscope, azure speech, redis,
  dll. Install venv diperkirakan ratusan MB sampai >1 GB, belum dilakukan.
- Footage dan TTS tergantung provider yang dikonfigurasi; cek syarat
  gratisnya saat pakai, jangan janji Rp0 sebelum terverifikasi.

## Verifikasi
- Belum ada bukti run/import/--help, karena execution-risk check di atas.
- Yang terverifikasi: repo terclone, LICENSE MIT terbaca, pyproject
  name/version/requires-python terbaca, requirements.txt terbaca sebagai teks.

## Langkah lanjut (perlu izin eksplisit pengguna)
1. Izinkan lanjut install/jalankan repo ini meski kena flag.
2. Buat venv di folder tool, install deps terukur ukuran/waktunya.
3. Verifikasi `cli.py --help` / import, catat outputnya di sini.
4. Tes generate hanya dengan provider gratis terverifikasi, tanpa key berbayar.

## Install 24 Dec 2026 (izin eksplisit pengguna "Instal Smua")
- Status: **INSTALLED + VERIFIED**. venv `venv/` 1,3 GB, total folder 1,6 GB.
- `venv/bin/python repo/cli.py --help` jalan (video-subject, video-source, voice-name, dll).
- Terinstall: moviepy 2.2.1, streamlit 1.66.1, faster-whisper 1.1.0, edge-tts 7.3.1, dll sesuai requirements.txt.
- Generate sungguhan perlu provider naskah/footage; tidak ada API key dimasukkan, jangan pakai jalur berbayar tanpa perintah.

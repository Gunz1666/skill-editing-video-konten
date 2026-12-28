# obs-studio — OBS Studio

> **Status di VM ini (21 Nov 2026): DOKUMENTASI SAJA.** Repo belum ter-clone karena pemeriksaan risiko eksekusi sistem menghentikan clone grup ini; README juga tidak bisa diambil (raw.githubusercontent.com 404, API GitHub kena rate limit). Dokumen ini ditulis dari deskripsi postingan @e1genqq + pengetahuan umum tentang OBS Studio. Jangan jadikan ini satu-satunya sumber sebelum memakai — cek obsproject.com / repo resmi saat mau instal.

- **Repo:** https://github.com/obsproject/obs-studio
- **Sumber postingan:** @e1genqq, "GTA 6 clips studio in 22 repos" (20 Nov 2026) — "Record gameplay and reactions"
- **Lisensi:** GPL-2.0
- **Peran di pipeline:** langkah paling awal — **rekam** gameplay + reaksi (kamera/mic) sebelum diedit.

## Apa itu

OBS Studio adalah aplikasi perekam layar + live streaming gratis dan open source (Windows, macOS, Linux). Standar industri untuk kreator game: merekam gameplay dan facecam sekaligus, tiap sumber di track terpisah kalau perlu.

## Kapan dipakai

- Rekam gameplay GTA 6 (atau game apa pun) + reaksi wajah + suara mic untuk bahan Reels/TikTok/Shorts.
- Rekam VOD panjang yang nanti dipotong otomatis oleh pipeline (Whisper → highlight → crop vertikal).
- Streaming langsung ke YouTube/Twitch kalau perlu.

## Cara pakai minimal

1. Instal dari https://obsproject.com (unduh installer sesuai OS; di Linux: `sudo apt install obs-studio` atau Flatpak).
2. Buat **Scene** → tambah **Source**: `Game Capture` (gameplay), `Video Capture Device` (webcam), `Audio Input Capture` (mic), `Audio Output Capture` (suara game).
3. Pengaturan → Output → Recording: format `mp4`, encoder `x264` / NVENC / AMF, kualitas `High`.
4. Tekan **Start Recording**. File hasil rekaman jadi bahan mentah pipeline editing otomatis.
5. (Opsional, untuk pipeline otomatis) OBS bisa dikendalikan dari script via **obs-websocket** (plugin bawaan sejak OBS 28): start/stop recording dari Python/Node — berguna kalau rekaman mau dijadwalkan.

## Catatan buat pengguna

- OBS tidak bisa dijalankan di VM ini (tidak ada desktop/GUI). Rekamannya tetap dilakukan di PC/HP, lalu file videonya yang diproses di sini.
- Untuk konten GTA/Reels: rekam gameplay dan facecam sebagai dua file terpisah (atau dua track) — jauh lebih gampang di-crop vertikal dan di-punch-in daripada satu frame gabungan.
- Rekam dalam 1080p60, bitrate cukup (12–20 Mbps) supaya hasil upscale/crop vertikal tidak pecah.
- Kalau mau otomatis penuh: OBS → file mp4 → pipeline di VM (Whisper + highlight + crop + caption) adalah alur yang dimaksud postingan @e1genqq.

## Status verifikasi di VM ini (2026-11-21)

DOKUMENTASI SAJA (repo TIDAK ter-clone — terblokir pemeriksaan risiko eksekusi). Aplikasi desktop rekam/streaming (Windows/macOS/Linux); tidak ada GUI di VM, jadi tidak dijalankan. SKILL.md ditulis dari README yang di-fetch via raw.githubusercontent (sempat 404 di HEAD/master + GitHub API rate-limit untuk IP bersama) + deskripsi postingan — labeli jujur sebagai ringkasan, bukan hasil baca repo penuh.

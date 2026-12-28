---
name: free-stick-man-video-skill
description: Framework produksi video stickman 2D programatik untuk agen AI — harness Python 6 tahap (naskah, audio, panggung SVG, gerak, render Playwright+FFmpeg, QC) plus bundel banyak skill video. Pakai bila ingin pipeline stickman kode murni yang bisa diotomatiskan.
---

# Free Stick Man Video Skill (i-amraj)

- Sumber: https://github.com/i-amraj/free_stick_man_video_skill
- Lisensi: README menyatakan MIT, TETAPI tidak ada file LICENSE di repo — perlakukan sebagai lisensi belum jelas; dokumen ini ringkasan, bukan salinan.
- Stars: tidak terverifikasi (GitHub API rate-limit saat audit); commit terakhir diperiksa: e866050, 2026-11-10
- Verdict: **DIAMBIL DENGAN CATATAN** (ide harness bagus; lisensi + zip perlu hati-hati)

## Isi
- `harness.py` + `harness/` 6 tahap: breakdown naskah → audio → komposer panggung (SVG prosedural, rig FK sendi, ±35 prop SVG) → mesin gerak (HTML/JS) → renderer virtual (Playwright screenshot → FFmpeg) → verifikasi QC.
- `skills/` berisi ±22 skill video (character-animation, faceless-shorts, remotion-video, hyperframes, dll.) dan duplikatnya di `.agents/skills/`.
- Ada `files.zip` dan `growkaz_agent_bundle.zip` di repo — TIDAK dibuka/dijalankan saat audit.

## Kebutuhan di VM
Python 3, FFmpeg, Playwright + Chromium (renderer). Audio tahap 2 memakai FFmpeg; sumber suara/TTS periksa di HARNESS.md sebelum jalan.

## Cara pakai di VM
Baca `HARNESS.md`, lalu uji `python harness.py --test` di sandbox /tmp dulu. Jangan ekstrak zip bundel tanpa memeriksa isinya satu per satu.

## Catatan keamanan (diperiksa 18 Des 2026)
- Script harness yang diperiksa: hanya subprocess FFmpeg lokal, tanpa jaringan, tanpa API key, tanpa curl|sh/eval.
- Risiko utama: dua file .zip tak terverifikasi dan tidak ada file LICENSE. Jangan install dari zip; pakai source yang terbaca saja.
- Belum dites render (butuh Playwright/Chromium); belum ada bukti output dari VM.

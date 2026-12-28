---
name: stickman-video-director
description: Skill agen untuk mengubah naskah/topik jadi video stickman 2D/whiteboard MP4 (20 gaya, voiceover, caption, SFX). Dua mesin: Model Engine (prompt untuk model video) dan Code Engine (render lokal FFmpeg, gaya B3/B7/B9 nol API). Pakai untuk video faceless YouTube/Shorts/TikTok gaya stickman.
---

# Stickman Video Director (doorlessai)

- Sumber: https://github.com/doorlessai/stickman-video-director
- Lisensi: MIT (file LICENSE ada)
- Stars: ±12.344 (crawl pencarian 18 Des 2026); commit terakhir diperiksa: 8830d6d, 2026-12-17
- Verdict: **DIAMBIL — pilihan utama dari daftar ini**

## Isi
Satu skill agen `skills/directing-stickman-videos/` (SKILL.md + references per gaya + scripts Python/Node + tests). 20 gaya: A1–A10 Model Engine, B1–B10 Code Engine. Alur: naskah → storyboard disetujui → preview → render final dengan voiceover, caption, musik/SFX. Rasio 16:9 atau 9:16.

## Kebutuhan di VM
- Code Engine: Python 3 + Pillow + FFmpeg untuk gaya kode murni (B3 Retro TV, B7 Pixel Theater, B9 Whiteboard disebut nol panggilan API gambar). Runtime Autopilot Node ≥20 dengan `@napi-rs/canvas` + `sharp` (package.json di folder skill).
- Model Engine (gaya A): butuh model gambar/video eksternal (mis. Google Flow) — bagian ini TIDAK otomatis gratis; kredit model ditanggung pengguna. Jangan jalankan mode A tanpa persetujuan biaya.
- Voiceover: jalur lokal/gratis tersedia menurut dokumentasi; periksa opsi TTS sebelum memakai layanan berbayar.

## Cara pakai di VM
1. Clone dangkal repo, baca `skills/directing-stickman-videos/SKILL.md` dan reference gaya yang dipilih.
2. Pilih gaya Code Engine nol-API dulu (B3/B7/B9), buat storyboard, minta persetujuan sebelum render penuh.
3. Render lokal dengan script gaya terkait + FFmpeg; verifikasi MP4 (durasi, frame contoh) sebelum kirim.

## Catatan keamanan (diperiksa 18 Des 2026)
- Tidak ada binary .exe/.dll/.so di tree; tidak ada curl|sh, eval/exec berbahaya, webhook, atau panen kredensial di script Python yang diperiksa.
- Ada guard internal yang menolak scene buatan produksi yang mencoba subprocess/os.system (b6_production.py + test-nya) — sinyal bagus.
- Repo besar (2.831 file, banyak aset audio/gambar). Clone parsial/dangkal saja; jangan unduh semua aset tanpa perlu.
- Tes headless di /tmp: `tests/b7_pixel_primitives_test.py` — 28 tes lulus (Python+Pillow saja).

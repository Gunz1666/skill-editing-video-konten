---
name: stickman-skill-krishna
description: Skill Claude /stickman — topik jadi film stickman MP4 2D/3D dari kode (kamera sinematik, SFX) dengan voiceover gratis Kokoro lokal, tanpa API key. Pakai untuk cerita stickman bernarasi tanpa biaya TTS.
---

# Stickman Skill (krishnagoswami52)

- Sumber: https://github.com/krishnagoswami52/stickman-skill (fork dari michxlai/stickman-skill + voiceover gratis)
- Lisensi: MIT (file LICENSE ada)
- Stars: ±108 (bacaan 14 Des 2026); commit terakhir diperiksa: d3f9321, 2026-11-10
- Verdict: **DIAMBIL** — jalur voiceover gratis paling jelas

## Isi
`skills/stickman/` berisi SKILL.md, engine 2D/3D (template film_2d.js/film_3d.js, three.js), scripts Python (build, audit frame, storyboard, tts), SFX .ogg, dan `stickman.zip` untuk upload ke aplikasi Claude. Alur: ide cerita → storyboard disetujui → render MP4 + vo.mp3. ElevenLabs hanya opsional.

## Kebutuhan di VM
Python 3, Node/npm (three@0.169.0), Playwright + Chromium (render frame), FFmpeg, Pillow. TTS: kokoro-onnx + bobot Kokoro-82M diunduh dari rilis resmi thewh1teagle/kokoro-onnx. 54 suara (Inggris/Hindi; cek dukungan Bahasa Indonesia sebelum janji hasil).

## Cara pakai di VM
Clone dangkal, baca `skills/stickman/SKILL.md` + `references/free-voice.md`. Jalankan doctor/build di sandbox /tmp dulu; setujui storyboard sebelum render penuh.

## Catatan keamanan (diperiksa 18 Des 2026)
- Script melakukan auto-install: pip install paket, `playwright install chromium`, `npm i three` — jalankan hanya di venv/sandbox, jangan ke Python sistem.
- Unduhan model hanya dari rilis GitHub kokoro-onnx yang tercatat di tts.py; tidak ada panen kredensial, webhook, atau curl|sh.
- Belum dites render penuh di VM (Playwright/Chromium + unduhan model belum dijalankan).

---
name: stickman-studio
description: Studio desktop offline (Windows, PySide6) untuk membuat reel/Shorts stickman explainer dari teks — animasi prosedural, TTS lokal Kokoro/Piper, tanpa API key. Di VM Linux hanya relevan sebagai referensi engine Python-nya, bukan GUI-nya.
---

# Stickman Studio (atharv01h)

- Sumber: https://github.com/atharv01h/Stickman-Studio
- Lisensi: MIT (file LICENSE ada)
- Stars: 52 (GitHub API, 18 Des 2026); commit terakhir diperiksa: b08562f, 2026-12-15
- Verdict: **DIAMBIL SEBAGAI REFERENSI** — jangan install GUI-nya di VM

## Isi
Aplikasi Windows: mode Moving Stickman dan Cinematic Illustrated Reels, koreografi prosedural, latar/objek vektor prosedural, TTS offline Kokoro-82M (ONNX) + Piper, caption kinetik, render Python+FFmpeg 9:16/16:9/1:1. Ada mode batch headless di main.py, tetapi target utamanya Windows (.bat/.ps1, installer .exe di Releases — jangan unduh/jalankan .exe).

## Kebutuhan
Python 3.11+, PySide6 (GUI Qt berat), Pillow, numpy, onnxruntime, kokoro-onnx, piper-tts, soundfile, FFmpeg. Bobot model diunduh dari Hugging Face (Kokoro, MiniLM).

## Cara pakai di VM
Jangan install GUI. Bila perlu, pelajari modul `src/animation/`, `src/engine/`, `src/video/` sebagai referensi kinematika/TTS lokal, lalu tulis renderer headless sendiri. Setiap unduhan model harus dari URL resmi yang tercatat dan diverifikasi checksum bila tersedia.

## Catatan keamanan (diperiksa 18 Des 2026)
- Tidak ada API berbayar/kredensial; unduhan model ke huggingface.co (Kokoro, Xenova MiniLM) dan cek update ke api.github.com.
- `src/utils/prereq_manager.py` mengunduh prasyarat dengan mirror/paralel — periksa URL mirror sebelum menjalankan apa pun dari installer; script .ps1/.bat tidak dijalankan.
- Belum dites di VM (GUI Windows + dependensi berat).

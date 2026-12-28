---
name: stickmen-white-shadow
description: Generator video stickman Python ringan — prompt jadi SceneSpec JSON (planner Ollama lokal opsional), rig sendi prosedural, render frame Pillow 720p, encode MP4. Pakai sebagai engine headless sederhana yang terbukti jalan di VM.
---

# Stickmen (white-shadow-hash)

- Sumber: https://github.com/white-shadow-hash/Stickmen
- Lisensi: TIDAK ADA file LICENSE dan README tidak menyatakan lisensi — ringkasan saja, jangan salin/redistribusi kode tanpa izin penulis.
- Stars: tidak terverifikasi (GitHub API rate-limit saat audit); commit terakhir diperiksa: 35956bf, 2026-10-26 (commit awal)
- Verdict: **DIAMBIL SEBAGAI REFERENSI/ENGINE UJI** — lisensi belum jelas

## Isi
Backend FastAPI + frontend statis. Inti yang berguna headless: `backend/app/models/scene.py` (SceneSpec Pydantic), `backend/app/animation/` (rig 10 sendi trigonometri; aksi idle/walk/run/wave/point/talk/jump/sit; ekspresi; latar plain/classroom/office/home/outdoor), renderer MP4 OpenCV. Planner AI memakai Ollama lokal (localhost:11434, model llama3.2) — opsional, scene bisa ditulis manual sebagai JSON.

## Kebutuhan di VM
Python 3, Pillow, numpy, pydantic; OpenCV hanya untuk encoder bawaan (bisa diganti FFmpeg). FastAPI/uvicorn hanya bila mau web UI. Catatan: requirements.txt tidak mencantumkan `requests` padahal ollama_provider memakainya.

## Cara pakai di VM
Tulis SceneSpec manual, render frame dengan SceneRenderer, encode dengan FFmpeg (pipe PNG). Jangan expose API routes ke publik: parameter ollama_url dari pengguna bisa diarahkan ke alamat internal (SSRF) bila server dibuka.

## Catatan keamanan + tes (18 Des 2026)
- Kode bersih: jaringan hanya ke Ollama localhost; tidak ada API key, eval, curl|sh, atau binary.
- TES LULUS di /tmp: venv (pydantic+pillow+numpy), scene demo 3 detik dirender 72 frame 1280x720@24fps, di-encode FFmpeg jadi MP4 50.012 byte; frame contoh terverifikasi visual (stickman berjalan di latar kelas). Glif emoji di label tampil sebagai kotak (font), perbaiki font bila dipakai produksi.

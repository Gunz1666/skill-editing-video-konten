# shotcut — Shotcut

> **Status di VM ini (21 Nov 2026): DOKUMENTASI SAJA.** Repo belum ter-clone karena pemeriksaan risiko eksekusi sistem menghentikan clone grup ini. Dokumen ini ditulis dari README resmi repo (diambil sebagai teks biasa, 21 Nov 2026). Shotcut adalah aplikasi desktop — tidak bisa dijalankan di VM tanpa desktop.

- **Repo:** https://github.com/mltframework/shotcut
- **Situs:** https://www.shotcut.org (unduhan: https://www.shotcut.org/download/)
- **Sumber postingan:** @e1genqq, "GTA 6 clips studio in 22 repos" (20 Nov 2026) — "Mix tracks and apply video filters"
- **Lisensi:** GPLv3
- **Peran di pipeline:** **edit manual + filter** — campur track dan terapkan filter video di editor gratis lintas platform.

## Apa itu

Video editor gratis, open source, lintas platform (Windows, macOS, Linux). Dibangun di atas MLT (multimedia authoring framework), Qt 6, FFmpeg, frei0r (plugin video), FFTW, dan SDL. Dibuat oleh Dan Dennedy (penulis utama MLT).

## Kapan dipakai

- Edit manual multi-track: campur beberapa track video/audio, terapkan filter (color grading, blur, sharpen, dll.).
- Alternatif ringan untuk Kdenlive kalau mau editor yang lebih sederhana.
- Buka proyek MLT (`.mlt`) yang dihasilkan tool lain berbasis MLT.

## Cara pakai minimal

1. Unduh binary jadi dari https://www.shotcut.org/download/ (tidak perlu build dari source untuk pemakaian biasa).
2. Buka Shotcut → drag klip ke timeline → potong, susun track, tambah filter dari panel Filters.
3. Export (File → Export Video) ke MP4 H.264.

Build dari source (hanya untuk beta tester/kontributor):

```bash
cmake -DCMAKE_INSTALL_PREFIX=/usr/local/ /path/to/shotcut
cmake --build .
cmake --install .
```

## Catatan buat pengguna

- Tidak bisa dijalankan di VM ini (butuh desktop + Qt). Dipakainya di PC/laptop.
- Karena berbasis MLT + FFmpeg, filter dan workflow-nya mirip Kdenlive; pilih salah satu saja untuk edit manual (Kdenlive lebih kaya fitur, Shotcut lebih ringan).
- Untuk alur otomatis di VM ini, Shotcut tidak berperan — tugasnya digantikan ffmpeg/editly. Shotcut berguna saat kamu mau poles manual di laptop.

## Status verifikasi di VM ini (2026-11-21)

DOKUMENTASI SAJA (repo TIDAK ter-clone — terblokir pemeriksaan risiko eksekusi). Editor video desktop GPLv3 (MLT + Qt 6 + FFmpeg + frei0r). Tidak ada GUI di VM, jadi tidak dijalankan. Binary siap pakai ada di shotcut.org/download.

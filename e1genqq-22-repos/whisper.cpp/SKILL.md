# whisper.cpp — Skill

> Sumber: https://github.com/ggml-org/whisper.cpp
> Versi di folder ini: 1.9.6 (file `CMakeLists.txt`)
> Lisensi: MIT

## Apa fungsinya

whisper.cpp adalah port model Whisper (OpenAI) ke C/C++ — transkripsi
audio ke teks yang sama akuratnya, tapi jauh lebih ringan dan cepat di CPU
tanpa butuh PyTorch atau GPU. Cocok untuk jalan di laptop/VM biasa, bahkan
bisa di HP. Mendukung banyak model (`tiny` sampai `large-v3`), output SRT/
VTT/JSON, dan ada binding untuk berbagai bahasa pemrograman.

## Kapan dipakai

- **Transkripsi cepat di CPU** saat pipeline jalan di VM/laptop tanpa GPU —
  pengganti Whisper Python yang berat.
- Transkripsi lokal/privat tanpa mengirim audio ke server mana pun.
- Dipakai sebagai engine di dalam aplikasi/script lain (CLI, server, atau
  di-embed ke tool editing otomatis).
- Kalau Whisper Python terlalu lambat atau gagal instal (masalah PyTorch),
  ini jalan keluarnya.

## Cara pakai minimal

Build dulu (butuh CMake + compiler C++):

```bash
cmake -B build
cmake --build build -j --config Release
```

Unduh model (contoh `base`, Bahasa Indonesia didukung):

```bash
./models/download-ggml-model.sh base
# atau: ./models/download-ggml-model.sh base.en  (Inggris saja, lebih kecil)
```

Contoh perintah:

```bash
# Transkrip + subtitle SRT
./build/bin/whisper-cli -m models/ggml-base.bin -f audio.wav --output-srt

# Keluaran JSON (enak diparse script pencari momen)
./build/bin/whisper-cli -m models/ggml-base.bin -f audio.wav --output-json

# Bahasa Indonesia eksplisit + pakai semua thread CPU
./build/bin/whisper-cli -m models/ggml-base.bin -f audio.wav -l id -t 8

# Terjemahkan ke Inggris
./build/bin/whisper-cli -m models/ggml-base.bin -f audio.wav --translate
```

Catatan: input harus file audio WAV 16 kHz mono (konversi dulu dengan
`ffmpeg -i input.mp4 -ar 16000 -ac 1 audio.wav`).

## Catatan buat pengguna

- **Pilih ini kalau mau pipeline jalan lokal tanpa GPU.** Untuk VOD panjang,
  model `base`/`small` di CPU biasanya cukup; `large` tetap berat.
- Model GGML diunduh terpisah (script di folder `models/`), tidak termasuk
  di clone ini — jangan kaget folder model masih kosong.
- Hasilnya setara Whisper Python, tapi timestamp tetap per segmen. Untuk
  timestamp per kata yang presisi (caption karaoke-style), kombinasikan
  dengan `stable-ts` (versi Python) atau cari tool word-level lain.
- Folder ini hanya salinan kode sumber (clone `--depth 1`, `.git` dihapus).
  Belum di-build/diinstal — build dengan CMake saat mau dipakai.

## Status verifikasi di VM ini (2026-11-21)

TERINSTAL & TERVERIFIKASI — build OK via cmake 3.28.3 (BUILD_EXIT=0); binary `whisper-cli` di whisper.cpp/build/bin/ (juga whisper-server, whisper-bench, whisper-quantize). Model ggml-tiny.bin (77,7 MB) terunduh. Transkripsi `ucapan.wav` selesai ~10 detik. CATATAN: binary `main` sudah deprecated (exit 1 + peringatan) — pakai `whisper-cli`.

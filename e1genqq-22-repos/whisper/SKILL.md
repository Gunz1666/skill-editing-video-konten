# Whisper (OpenAI) — Skill

> Sumber: https://github.com/openai/whisper
> Versi di folder ini: 20250625 (file `whisper/version.py`)
> Lisensi: MIT

## Apa fungsinya

Whisper adalah model speech recognition (ASR) open-source dari OpenAI. Dari
file audio/video ia menghasilkan transkrip teks, lengkap dengan timestamp
per segmen, deteksi bahasa, dan bisa menerjemahkan ucapan bahasa lain ke
Inggris. Akurasinya tinggi, termasuk untuk Bahasa Indonesia. Model tersedia
dalam ukuran `tiny` (39M, ~10x lebih cepat dari `large`), `base` (74M),
`small`, `medium`, sampai `large` — makin besar makin akurat tapi makin berat.

## Kapan dipakai

- **Langkah transkripsi pipeline pengguna:** ubah audio VOD/klip jadi teks
  bertimestamp, supaya momen reaksi/ucapan menarik bisa dicari dari teks,
  bukan dengan menonton ulang berjam-jam.
- Membuat caption/subtitle otomatis untuk Reels/TikTok/Shorts.
- Mencari kata kunci di dalam VOD panjang ("di menit berapa dia bilang X?").
- Menerjemahkan ucapan non-Inggris ke teks Inggris.

## Cara pakai minimal

Instal (butuh Python 3.8–3.11, PyTorch, dan `ffmpeg` di PATH):

```bash
pip install -U openai-whisper
```

Contoh perintah (CLI):

```bash
# Transkrip Bahasa Indonesia, model base (cepat, cukup akurat)
whisper audio.mp3 --language Indonesian --model base

# Hasil lebih akurat, model small/medium (lebih lambat)
whisper audio.mp3 --language Indonesian --model small

# Keluaran subtitle SRT + VTT + JSON sekaligus
whisper audio.mp3 --language Indonesian --model base --output_format srt --output_format vtt --output_format json

# Terjemahkan ucapan ke teks Inggris
whisper audio.mp3 --language Indonesian --model base --task translate

# Deteksi bahasa otomatis (tanpa --language)
whisper audio.mp3 --model base
```

Contoh pakai dari Python:

```python
import whisper

model = whisper.load_model("base")
result = model.transcribe("audio.mp3", language="id")
print(result["text"])
for seg in result["segments"]:
    print(f"{seg['start']:.1f}s - {seg['end']:.1f}s: {seg['text']}")
```

## Catatan buat pengguna

- **Butuh GPU untuk kecepatan wajar** pada video panjang; di CPU, model
  `tiny`/`base` masih bisa dipakai tapi lambat. Kalau mau transkripsi
  cepat di CPU/lokal tanpa GPU, lihat `whisper.cpp` (versi C++ yang jauh
  lebih ringan) di folder sebelah.
- Model diunduh otomatis saat pertama dipakai (dari ~75 MB untuk `tiny`
  sampai ~3 GB untuk `large`) — bukan di folder ini, jadi jangan heran kalau
  unduhan pertama agak lama.
- Timestamp Whisper per segmen (bukan per kata). Kalau butuh timestamp
  per kata yang stabil untuk caption yang nempel di ucapan, lanjutkan ke
  `stable-ts`.
- Untuk Bahasa Indonesia sehari-hari (campur Inggris/slang), `base` sering
  cukup; naik ke `small` kalau banyak istilah game/nama yang salah tulis.
- Folder ini hanya salinan kode sumber (clone `--depth 1`, `.git` dihapus).
  Belum diinstal — instal dengan `pip` saat mau dipakai.

## Status verifikasi di VM ini (2026-11-21)

TERINSTAL & TERVERIFIKASI — openai-whisper 20250625 (pip, venv utama). Model tiny (72,1 MB) terunduh, transkripsi `test-media/ucapan.wav` (ucapan Bahasa Indonesia via espeak-ng) selesai ~10 detik, output txt/srt/vtt/tsv/json. Akurasi tiny + suara robot: ada salah eja ("Anala Pestran kripsi"), pakai model base/small + suara asli untuk hasil lebih baik.
